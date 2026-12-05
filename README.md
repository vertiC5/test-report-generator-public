### Installation & Setup

To Run:
Execute `app.py`

To Build:
Take `app.py` as the script origin. Include the following files / folders:
```
default\
parts\
pptx templates\
se.csv
fov_data.csv
logo.ico
```

### Environment Setup (step by step)
Run these in PowerShell from the repo folder.

#### 1. Get Python 3.12
Use Python 3.12. Python 3.15 won't work because some packages (such as `cffi`) have no ready-made builds for it and would need a C++ compiler.

Install it with the Python install manager:
```powershell
py install 3.12
```

#### 2. Create the virtual environment
```powershell
py -V:3.12 -m venv .venv
```
Confirm the version:
```powershell
.\.venv\Scripts\python.exe --version   # should print Python 3.12.x
```

#### 3. Activate it and install the requirements
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Check that it installed into the venv and not into a global Python:
```powershell
python -c "import pptx; print(pptx.__file__)"
# should print a path inside ...\.venv\Lib\site-packages\pptx\
```

#### 4. Patch python-pptx
The app needs a modified `PicturePlaceholder` class. Its code is in [pptx Module Patch](#pptx-module-patch) below.

**Manual way:**
1. Open `.venv\Lib\site-packages\pptx\shapes\placeholder.py`.
2. Find `class PicturePlaceholder(_BaseSlidePlaceholder):`.
3. Delete that class: everything up to the line `class PlaceholderGraphicFrame(GraphicFrame):`, but not that line itself.
4. Paste in the `PicturePlaceholder` code from the **pptx Module Patch** section.
5. Leave the imports and the other classes as they are.

**Automatic way:** save this as `apply_pptx_patch.py` in the repo root. It copies the code out of this README, so the two always match.
````python
import re, pptx, pathlib

readme = pathlib.Path("README.md").read_text(encoding="utf-8")
new = re.search(r"```python\n(class PicturePlaceholder.*?)```", readme, re.S).group(1)

p = pathlib.Path(pptx.__file__).parent / "shapes" / "placeholder.py"
src = p.read_text(encoding="utf-8")
start = src.index("class PicturePlaceholder(")
end = src.index("class PlaceholderGraphicFrame(")
p.write_text(src[:start] + new.rstrip() + "\n\n\n" + src[end:], encoding="utf-8")
print("Patched", p)
````
Run it with the venv active:
```powershell
python apply_pptx_patch.py
```

#### 5. Check the patch
```powershell
python -c "import inspect; from pptx.shapes.placeholder import PicturePlaceholder as P; print(inspect.signature(P.insert_picture))"
```
It should print:
```
(self, image_file, crop=True, vcenter=False, hcenter=False)
```

#### 6. Run the app
```powershell
python app.py
```

#### If something goes wrong
- **`Activate.ps1 cannot be loaded`:** run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.
- **`TypeError: insert_picture() got an unexpected keyword argument 'crop'`:** the patch is missing. Redo step 4.
- **Reinstalling or upgrading python-pptx, or recreating `.venv`, removes the patch.** Redo steps 4–5 after any of these.
- **The automatic script fails if a future python-pptx version renames these classes.** That only happens if `requirements.txt` stops pinning `python-pptx==1.0.2`.

### pptx Module Patch
Before running / building, a `pptx` module needs to be modified (see step 4 above).
Replace the `PicturePlaceholder` class in `pptx.shapes.placeholder.py` with the following code:
```python
class PicturePlaceholder(_BaseSlidePlaceholder):
    """
    Placeholder shape that can only accept a picture.
    """
    def insert_picture(self, image_file, crop=True, vcenter=False, hcenter=False):
        """
        Return a |PlaceholderPicture| object depicting the image in
        *image_file*, which may be either a path (string) or a file-like
        object. The image is cropped to fill the entire space of the
        placeholder. A |PlaceholderPicture| object has all the properties and
        methods of a |Picture| shape except that the value of its
        :attr:`~._BaseSlidePlaceholder.shape_type` property is
        `MSO_SHAPE_TYPE.PLACEHOLDER` instead of `MSO_SHAPE_TYPE.PICTURE`.
        """
        pic = self._new_placeholder_pic(image_file, crop, vcenter, hcenter)
        self._replace_placeholder_with(pic)
        return PlaceholderPicture(pic, self._parent)

    def _new_placeholder_pic(self, image_file, crop=True, vcenter=False, hcenter=False):
        """
        Return a new `p:pic` element depicting the image in *image_file*,
        suitable for use as a placeholder. In particular this means not
        having an `a:xfrm` element, allowing its extents to be inherited from
        its layout placeholder.
        """
        rId, desc, image_size = self._get_or_add_image(image_file)
        shape_id, name = self.shape_id, self.name
        if crop:
            pic = CT_Picture.new_ph_pic(shape_id, name, desc, rId)
            pic.crop_to_fit(image_size, (self.width, self.height))
        else:
            ph_w, ph_h = self.width, self.height
            aspectPh = ph_w / ph_h

            img_w, img_h = image_size
            aspectImg = img_w / img_h

            left = self.left
            top = self.top

            if aspectPh > aspectImg:
                w = int(ph_h * aspectImg)
                h = ph_h  # keep the height

                if hcenter:
                    left = left + (ph_w - w) / 2

            else:
                w = ph_w  # keep the width
                h = int(ph_w / aspectImg)

                if vcenter:
                    top = top + (ph_h - h) / 2

            pic = CT_Picture.new_pic(shape_id, name, desc, rId, left, top, w, h)
        return pic

    def _get_or_add_image(self, image_file):
        """
        Return an (rId, description, image_size) 3-tuple identifying the
        related image part containing *image_file* and describing the image.
        """
        image_part, rId = self.part.get_or_add_image_part(image_file)
        desc, image_size = image_part.desc, image_part._px_size
        return rId, desc, image_size
```

### Typical User Workflow

1. Fill in all six tabs in the application.
2. Click **Generate** — choose an output folder. A fully formatted `.pptx` is created.
3. Manually edit the `.pptx` as needed.
4. Click the **Upload to Database** toolbar button to submit the completed report
   to the SharePoint database.

### Folder Structure
```commandline
Test Report Generator/
│
├── app.py                   Main window, all dialogs, top-level application logic
├── calculate_fov.py         FOV interpolation from fov_data.csv
├── customXML_data.py        Metadata embedding & extraction (custom XML in .pptx)
├── data_classes.py          All @dataclass definitions (ReportData and its fields)
├── data_load.py             Loads a ReportData object from a .json file
├── drop_label.py            Custom drag-and-drop QLabel widget
├── exe.py                   resource_path() — resolves paths in .py and .exe mode
├── image_page.py            Single Results-tab image entry widget (ImagePage)
├── parts_func.py            Parts catalogue utility functions
├── parts_selection.py       Parts selection dialog + CSV loader
├── pptx_func.py             All PowerPoint generation and manipulation functions
├── se.py                    Reads se.csv for SE dropdown and contact info
│
├── se.csv                   Sales engineer contact details
├── fov_data.csv             FOV lookup table indexed by model and distance
├── logo.ico                 Application window icon
│
├── parts/
│   ├── default_parts.csv            Default parts per generation & model type
│   ├── iv4_compact_parts.csv        Full catalogue — IV4 Compact
│   ├── iv4_integrated_parts.csv     Full catalogue — IV4 Integrated
│   ├── iv3_compact_parts.csv        Full catalogue — IV3 Compact
│   ├── iv3_integrated_parts.csv     Full catalogue — IV3 Integrated
│   └── iv2_compact_parts.csv        Full catalogue — IV2 Compact
│
├── pptx templates/
│   ├── iv4_compact_vertical.pptx
│   ├── iv4_compact_horizontal.pptx
│   └── ...                          One template per gen × type × orientation
│
├── default/                         Factory-default backup of all data/template files.
│                                    Settings → "Restore to Default" copies these back.
│
├── extracted_images/                Temporary folder for images extracted from a loaded
│                                    .pptx. Automatically cleaned on application exit.
│
└── ui_py/
    ├── ui.py                        Auto-generated from Qt Designer (main window)
    ├── image_panel_ui.py            Auto-generated UI for ImagePage widget
    └── parts_dialog_ui.py           Auto-generated UI for parts selection dialog
```

### Architecture & Data Flow Overview
```commandline
┌─────────────────────────────────────────────────────────┐
│                   USER FILLS GUI TABS                   │
│  Basic Info │ Application │ IV Model & Parts │          │
│  Mounting   │ Results     │ Summary          │          │
└────────────────────────┬────────────────────────────────┘
                         │ click Generate
                         ▼
              collect_data()
              ├─ validate_data()          mandatory field check
              ├─ check_duplicate_title()  unique titles check
              └─ builds ReportData dataclass
                         │
                         ▼
              submit_data(data)
              │
              ├─ 1. replace_text_in_pptx()
              │       Token replacement on the selected .pptx template.
              │       All "se_name", "calc_h", "app_title" etc. tokens
              │       are replaced. Output saved to a temp file.
              │
              ├─ 2. Load temp .pptx into python-pptx Presentation object
              │
              ├─ 3. Shape & image modifications
              │       ├─ delete_shapes_by_index()
              │       │     Deletes the covering shapes on the catalogue
              │       │     slide to reveal the selected parts.
              │       ├─ add_tool_description_layouts()
              │       │     Inserts a pre-made tool introduction slide
              │       │     for each tool selected (e.g. "AI OCR").
              │       ├─ add_mounting_image()
              │       │     Places the mounting photo into the slide.
              │       ├─ add_testing_images()
              │       │     Inserts one "Testing Results" slide per
              │       │     entry, with image, title and description.
              │       └─ remove_extra_slides()
              │             Removes the FOV / Mounting slides if no
              │             distance or image was provided.
              │
              ├─ 4. Save completed presentation to temp file
              │
              └─ 5. inject_custom_xml(data, temp_path, output_path)
                      All ReportData is JSON-serialised and written as
                      a hidden custom XML part inside the .pptx.
                      File is moved to the user-chosen output folder.


When the user is satisfied with the report and clicks "Upload to Database":

              DatabaseCommitDialog._on_commit()
              ├─ Validates that Keyence metadata exists in the .pptx
              ├─ Performs duplicate check (file must not already exist)
              ├─ Writes .json metadata file to the database folder
              ├─ Extracts result images from .pptx → saves to database folder
              └─ Copies .pptx into the database folder
                         │
                         ▼ (OneDrive/SharePoint sync)
              Power Automate Flow (cloud)
              └─ Detects new .pptx → reads .json → populates SharePoint list
```