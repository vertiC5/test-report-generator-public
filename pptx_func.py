import os, tempfile

from datetime import datetime
from pptx.oxml.ns import qn
from pptx.enum.shapes import PP_PLACEHOLDER_TYPE
from python_pptx_text_replacer import TextReplacer
import calculate_fov
import parts_func
from data_classes import ReportData
from exe import resource_path

temp_dir = tempfile.gettempdir()
TEMP_PATH = os.path.join(temp_dir, f"temp_IV Test Report.pptx")
# ─────────────────────────────────────────────────────────────────────────────
# IMPORTANT: insert_position IS A SHARED MUTABLE GLOBAL VARIABLE.
#
# It tracks where new slides should be inserted in the presentation, starting
# at slide index 10. It is incremented each time a new slide is added, and
# reset back to 10 by add_testing_images() after it finishes.
#
# Functions that READ or WRITE insert_position:
#   - add_tool_description_layouts() → increments by 1 per tool slide
#   - add_testing_images()           → increments by 1 per result slide,
#                                      then RESETS to 10 when done
#   - delete_slides_with_text()      → decrements by number of deleted slides
#
# These functions MUST be called in this exact order (enforced in app.py):
#   1. replace_text_in_pptx()           ← does NOT use insert_position
#   2. delete_shapes_by_index()         ← does NOT use insert_position
#   3. add_tool_description_layouts()   ← INCREMENTS insert_position
#   4. add_mounting_image()             ← does NOT use insert_position
#   5. add_testing_images()             ← INCREMENTS, then RESETS to 10
#   6. remove_extra_slides()            ← may DECREMENT insert_position
#
#  DO NOT call these functions individually or out of order
#  slides will be placed at the wrong position with no error message.
# ─────────────────────────────────────────────────────────────────────────────
insert_position = 10 #After slide 10

testing_image_ph_id = 12   # Which placeholder index holds the image on a Testing Result slide
testing_title_ph_id  = 10  # Which placeholder index holds the title
testing_desc_ph_id   = 11  # Which placeholder index holds the description

def replace_text_in_pptx(data: ReportData, prs_path):
    """
    Perform token-based text replacement on a .pptx template and save
    the result to ``TEMP_PATH``.

    Uses the ``python-pptx-text-replacer`` library to find and replace
    all placeholder tokens in the template's text frames and table cells.
    Tokens are short strings embedded directly in the template slides
    (e.g. ``"se_name"``, ``"comp_full_name"``, ``"calc_h"``).

    The correct PowerPoint template is selected based on the combination
    of ``data.iv_model.iv_gen`` + ``data.iv_model.iv_type`` +
    ``data.mounting.orientation`` (e.g. ``iv4_compact_vertical.pptx``).
    The template is **never modified** — all output is written to a
    fixed temp file (``TEMP_PATH``).

    FOV values (``calc_h``, ``calc_v``) are calculated via
    ``calculate_fov.get_fov()`` before substitution.

    Optional fields (``add_req``, ``bg_color``, ``verdict``,
    ``limitation``) clear both their value token AND their associated
    label token if the field is empty, preventing orphaned label text
    from appearing in the output.

    Args:
        data (ReportData): Fully populated data object. All fields are
            read from this object to build the replacement map.
        prs_path (str): Absolute path to the .pptx template file to use
            as the source.

    Token reference:
        ``se_name``, ``se_position``, ``se_hp``, ``se_email``
        ``comp_full_name``
        ``app_full``, ``app_title``, ``add_req``
        ``iv_model``
        ``mounting_dist``
        ``calc_h``, ``calc_v``
        ``zoom_``
        ``attachments_``
        ``bg_color``
        ``final_verdict``
        ``limitation_1`` … ``limitation_5``
        ``part_number``, ``part_desc``, ``part_qty``
    """
    # calling fov_interpolator
    if "2" in data.mounting.zoom:
        zoom_data = 2
    elif "4" in data.mounting.zoom:
        zoom_data = 4
    else:
        zoom_data = 1

    print([attachment for attachment in data.iv_model.iv_attachment])
    print(f"Magnified?: {any("Magnify" in attachment for attachment in data.iv_model.iv_attachment)}")

    fov_h, fov_v = calculate_fov.get_fov(data.iv_model.iv_model,
                                         data.mounting.distance_surface,
                                         zoom_data,
                                         "Magnify" in data.iv_model.iv_attachment)

    #parsing parts list data
    parsed_pn, parsed_desc, parsed_qty = parts_func.parse_parts_data(data.iv_model.iv_parts)

    # text replacement
    replacer = TextReplacer(prs_path, tables=True, charts=True, textframes=True)
    replacer.replace_text([pair for pair in [
        ('part_number', parsed_pn),
        ('part_desc', parsed_desc),
        ('part_qty', parsed_qty),
        ('se_name', data.se.name),
        ('se_position', data.se.position),
        ('se_hp', data.se.mobile),
        ('se_email', data.se.email),
        ('comp_full_name', data.company.fullname),
        ('app_full', data.application.app_full),
        ('app_title', data.application.app_title),
        ('add_req', data.application.add_req),
        ('Additional requirement: ', '') if not data.application.add_req else None,
        ('iv_model', data.iv_model.iv_model),
        ('mounting_dist', f'{data.mounting.distance_surface}mm' if data.mounting.distance_surface else ''),
        ('calc_h', f'{fov_h}mm'),
        ('calc_v', f'{fov_v}mm'),
        ("zoom_", "(2x zoom)" if "2" in data.mounting.zoom else "(4x zoom)" if "4" in data.mounting.zoom else ""),
        ('attachments_', ", ".join(data.iv_model.iv_attach_disp_names) if data.iv_model.iv_attach_disp_names else "None"),
        ('bg_color', data.mounting.bg_color),
        ('Background Color / Material', '') if not data.mounting.bg_color else None,
        ('final_verdict', data.summary.verdict),
        ('Verdict:', '') if not data.summary.verdict else None,
        ('Limitation / Additional Information', '') if not len(data.summary.limitation) > 0 else None,
        ('limitation_1', f"1.  {data.summary.limitation[0]}" if len(data.summary.limitation) > 0 else ''),
        ('limitation_2', f"2.  {data.summary.limitation[1]}" if len(data.summary.limitation) > 1 else ''),
        ('limitation_3', f"3.  {data.summary.limitation[2]}" if len(data.summary.limitation) > 2 else ''),
        ('limitation_4', f"4.  {data.summary.limitation[3]}" if len(data.summary.limitation) > 3 else ''),
        ('limitation_5', f"5.  {data.summary.limitation[4]}" if len(data.summary.limitation) > 4 else ''),
    ] if pair is not None])
    replacer.write_presentation_to_file(TEMP_PATH)

def delete_shapes_by_index(prs, parts_list):
    """
    Reveal selected parts on the product catalogue slide by deleting
    their covering shapes.

    The "model config" slide contains the IV series product catalogue as
    a background image. Each orderable part is covered by a semi-transparent
    shape that hides it. When a part is selected by the engineer, its
    covering shape is deleted, making that part visible in the final report.

    The shape index for each part is stored in the ``Index`` column of
    the parts catalogue CSV. Multiple indices per part are supported
    using comma-separated values (e.g. ``"5,6"``).

    Shapes are deleted in **descending index order** to prevent earlier
    deletions from shifting the indices of remaining shapes.

    Args:
        prs (pptx.Presentation): A ``Presentation`` object loaded from
            ``TEMP_PATH`` (after ``replace_text_in_pptx()`` has run).
        parts_list (list[dict] | list[str]): The selected parts. Either
            a list of part dicts (advanced mode) or a list of part number
            strings (simple mode). Passed directly to
            ``parts_func.get_shape_index()``.

    Note:
        This function saves the presentation back to ``TEMP_PATH`` after
        completing.
        Only the first slide with layout name ``"model config"`` is modified.
        Out-of-range shape indices are silently skipped.
    """
    idx = [i for i, slide in enumerate(prs.slides)
        if slide.slide_layout.name == "model config"]
    slide = prs.slides[next(iter(idx))]

    indices = parts_func.get_shape_index(parts_list)
    # Remove duplicates and sort in descending order
    sorted_indices = sorted(set(indices), reverse=True)
    for idx in sorted_indices:
        # Validate index
        if 0 <= idx < len(slide.shapes):
            # Access the underlying XML element and remove it
            shape_element = slide.shapes[idx]._element
            shape_element.getparent().remove(shape_element)
    prs.save(TEMP_PATH)

def add_tool_description_layouts(prs, tools_list):
    """
    Insert tool introduction slides after slide 9 (0-indexed position 10).

    For each tool name in ``tools_list``, the function finds the slide
    layout in the template with a matching name (e.g. `Color Prohibit`)
    and inserts a new slide at ``insert_position``. This allows the
    "Detection Method" section of the report to be populated with pre-made
    illustrative slides for whichever tools the engineer used.

    The global ``insert_position`` is incremented by 1 for each slide added.
    Unrecognised tool names (i.e. no layout with that name exists) are
    skipped with a warning printed to the console.

    Args:
        prs (pptx.Presentation): The presentation loaded from ``TEMP_PATH``.
        tools_list (list[str]): Tool names selected in the Application tab
            (e.g. `["AI Identify", "Color Prohibit"]`). Each name must
            match a slide layout name in the template.

    Note:
        This function saves the presentation back to ``TEMP_PATH`` after
        completing.
        **Must be called before** ``add_testing_images()`` because both
        functions modify ``insert_position``.
    """
    for layout_name in tools_list:
        # Find the layout by name
        layout = None
        for slide_layout in prs.slide_layouts:
            if slide_layout.name == layout_name:
                layout = slide_layout
                break

        if layout is None:
            print(f"Warning: Layout '{layout_name}' not found. Skipping.")
            continue

        # Add slide at end
        prs.slides.add_slide(layout)

        global insert_position
        # Move to correct position
        xml_slides = prs.slides._sldIdLst
        slides = list(xml_slides)
        xml_slides.remove(slides[-1])
        xml_slides.insert(insert_position, slides[-1])
        insert_position += 1

    prs.save(TEMP_PATH)


def add_mounting_image(prs, image_path):
    """
    Insert the mounting photo into the "Mounting Method" slide.

    Locates the slide whose text contains `"Mounting Method"` and
    inserts the provided image into the first placeholder on that slide.
    The image is fitted without cropping (``crop=False``) and centred
    both horizontally and vertically within the placeholder bounds.

    If ``image_path`` is empty or ``None``, this function does nothing
    (the Mounting slide will be removed later by ``remove_extra_slides()``
    if no mounting image AND mounting distance is provided).

    Args:
        prs (pptx.Presentation): The presentation loaded from ``TEMP_PATH``.
        image_path (str): Absolute path to the mounting photo. An empty
            string or ``None`` means no image was attached.

    Note:
        This function saves the presentation back to ``TEMP_PATH`` after
        inserting the image.
        The image insertion uses the patched ``PicturePlaceholder.insert_picture()``
        (``crop=False``, ``vcenter=True``, ``hcenter=True``), which requires
        the pptx module modification described in README.
    """
    if image_path:
        targets=["Mounting Method"]
        idx = [
            i for i, slide in enumerate(prs.slides)
            if any(para.text.strip() in targets
                   for shape in slide.shapes if shape.has_text_frame
                   for para in shape.text_frame.paragraphs)
        ]
        slide = prs.slides[next(iter(idx))]
        placeholder = next(iter(slide.placeholders))
        placeholder.insert_picture(image_path, crop=False, vcenter=True, hcenter=True)
        prs.save(TEMP_PATH)

def add_testing_images(prs, images_data):
    """
    Insert one "Testing Results" slide for each result image entry.

    For each ``ImageEntryData`` entry that has a non-empty ``image_path``,
    a new slide is created from the `Testing Result` layout and inserted
    at the current ``insert_position``. The slide's image, title, and
    description placeholders are populated from the entry data.

    Additional behaviours:
        - The inserted image's ``name`` attribute is set to
        ``entry.image_name`` (the original filename). This alt text is used
        later to identify and extract the image from the .pptx during the
        database upload step.

        - If the entry has no description (``entry.desc`` is blank), the
        description placeholder is removed entirely from the slide rather
        than left empty.

    After all entries are processed, ``insert_position`` is **reset to 10**
    so it is ready for any future calls.

    Args:
        prs (pptx.Presentation): The presentation loaded from ``TEMP_PATH``.
        images_data (list[ImageEntryData]): The list of result image entries
            from ``ReportData.results``. Entries without an ``image_path``
            are skipped.

    Note:
        This function saves the presentation back to ``TEMP_PATH`` after
        all slides are inserted.
        **Must be called after** ``add_tool_description_layouts()`` because
        both functions modify ``insert_position``.
    """
    #find testing results layout index
    slide_master = prs.slide_masters[0]  # Usually only 1 master
    testing_image_layout_idx = 17 # default index of the layout in prs.slide_layouts
    for i, layout in enumerate(slide_master.slide_layouts):
        if layout.name == "Testing Result":
            testing_image_layout_idx = i

    global insert_position

    layout = prs.slide_layouts[testing_image_layout_idx]

    for entry in images_data:
        if not entry:
            continue
        if not entry.image_path:
            continue
        # --- Add slide at the end, then move it to insert_position ---
        new_slide = prs.slides.add_slide(layout)

        xml_slides = prs.slides._sldIdLst
        slides = list(xml_slides)
        xml_slides.remove(slides[-1])
        xml_slides.insert(insert_position, slides[-1])
        insert_position += 1

        current_slide = prs.slides[insert_position - 1]
        # --- Populate placeholders by placeholder idx ---
        placeholders = {ph.placeholder_format.idx: ph for ph in current_slide.placeholders}

        if testing_image_ph_id in placeholders:
            pic_ph = placeholders[testing_image_ph_id]
            pic_ph.insert_picture(entry.image_path, crop=False, vcenter=True, hcenter=True)

            # Find the inserted picture by scanning all shapes for image attribute
            inserted_pic = None
            for shape in current_slide.shapes:
                if hasattr(shape, "image"):
                    inserted_pic = shape
                    break

            if inserted_pic is not None:
                try:
                    inserted_pic.name = entry.image_name
                    print(f"✅ Alt text set to '{entry.image_name}'")
                except AttributeError as e:
                    print(f"Warning: Could not set alt text for '{entry.image_name}': {e}")
            else:
                print(f"Warning: Could not find inserted picture on slide.")
        else:
            print(f"Warning: Image placeholder (idx={testing_image_ph_id}) not found.")

        if testing_title_ph_id in placeholders:
            placeholders[testing_title_ph_id].text = f"Testing Results: {entry.title}"
        else:
            print(f"Warning: Title placeholder (idx={testing_title_ph_id}) not found.")

        if testing_desc_ph_id in placeholders:
            if entry.desc.strip():
                placeholders[testing_desc_ph_id].text = entry.desc
            else:
                remove_placeholder(placeholders[testing_desc_ph_id])
                print(f"Info: No description found for image {entry.title}. Placeholder removed.")
        else:
            print(f"Warning: Description placeholder (idx={testing_desc_ph_id}) not found.")

    prs.save(TEMP_PATH)
    insert_position = 10

def remove_placeholder(placeholder):
    """
    Physically remove a placeholder shape from its parent slide's XML.

    Used to delete the description placeholder on Testing Result slides
    where no description was provided, rather than leaving an empty text box.

    Args:
        placeholder: A python-pptx placeholder object (from
            ``current_slide.placeholders[idx]``).
    """
    sp = placeholder._element
    sp.getparent().remove(sp)

def delete_slide(prs, index):
    """
    Delete a single slide from the presentation by its index.

    Removes the slide both from the slide ID list and drops the
    associated relationship from the presentation part, which is
    necessary to produce a valid .pptx file.

    Args:
        prs (pptx.Presentation): The target presentation.
        index (int): Zero-based index of the slide to delete.

    Warning:
        After deletion, all slides at higher indices shift down by one.
        Always delete slides in **descending index order** (highest
        index first) to avoid index-shifting errors.
    """
    xml_slides = prs.slides._sldIdLst
    prs.part.drop_rel(xml_slides[index].get(qn('r:id')))
    del xml_slides[index]

def delete_slides_with_text(prs, targets):
    """
    Delete all slides that contain any of the specified target strings.

    Searches every text frame paragraph on every slide. If a paragraph's
    stripped text matches any entry in ``targets``, that slide is marked
    for deletion. All matching slides are deleted in descending index
    order, and ``insert_position`` is decremented by the number of slides
    removed.

    Args:
        prs (pptx.Presentation): The target presentation.
        targets (list[str]): A list of exact text strings to match.
            The slide containing this text will be removed
            (e.g. ``["Estimate FOV", "Mounting Method"]``).

    Note:
        The decrement of ``insert_position`` is necessary because this
        function may be called after ``add_testing_images()``, which has
        already reset ``insert_position`` to 10. If FOV or Mounting
        slides that were originally in the first 10 slides are deleted,
        the effective position of later slides shifts.
    """
    targets = set(targets)
    indices = [
        i for i, slide in enumerate(prs.slides)
        if any(para.text.strip() in targets
               for shape in slide.shapes if shape.has_text_frame
               for para in shape.text_frame.paragraphs)
    ]
    for i in sorted(indices, reverse=True):
        delete_slide(prs, i)
        print(f"Deleted Slide {i + 1}")
    global insert_position
    insert_position -= len(indices)


def remove_extra_slides(prs, distance, image):
    """
    Remove optional slides that are not applicable to this test report.

    The template always includes both an "Estimate FOV" slide and a
    "Mounting Method" slide. If the user did not provide the relevant
    data for these slides, they should be removed from the final report
    rather than left blank.

    Logic:
    - If no distance AND no mounting image → remove both slides.
    - If no distance (but image exists) → remove only the FOV slide.
    - If distance exists (regardless of image) → keep both slides.

    Args:
        prs (pptx.Presentation): The target presentation.
        distance (int): The mounting distance value. ``0`` or ``None``
            means no distance was entered.
        image (str): The mounting image path. An empty string or
            ``None`` means no image was attached.

    Note:
        Saves the presentation to ``TEMP_PATH`` after any deletions.
    """

    if not distance and not image:
        delete_slides_with_text(prs, ["Estimate FOV", "Mounting Method"])
    elif not distance:
        delete_slides_with_text(prs, ["Estimate FOV"])
    prs.save(TEMP_PATH)


def find_and_export_images(prs, export_folder, images_data):
    """
    Extract and export all tagged testing result images from a .pptx file.

    Scans every shape on every slide looking for shapes with an ``image``
    attribute. For each image whose ``name`` (alt text) matches an entry
    in ``images_data`` (matched via ``image_name``), the image blob is
    written to ``export_folder`` using the corresponding ``entry.title``
    as the output filename.

    This function is called during the database upload step to extract
    the result images from the completed report file before they are
    committed to the SharePoint database folder.

    Args:
        prs (pptx.Presentation): A loaded ``Presentation`` object for
            the completed test report.
        export_folder (str | Path): Destination directory for extracted
            images. Created if it does not exist.
        images_data (list[ImageEntryData]): The results list from the
            embedded ``ReportData``. Provides the mapping from
            ``image_name`` (alt text) to ``title`` (output filename).

    Returns:
        list[str]: A list of human-readable status messages describing
            which images were found, exported, or missing. Displayed in
            the completion popup after a successful database upload.
    """
    message_texts = []
    os.makedirs(export_folder, exist_ok=True)

    name_map = {entry.image_name: entry.title for entry in images_data}

    found_images = []
    matched_names = set()

    for slide_index, slide in enumerate(prs.slides):
        for shape in slide.shapes:
            if hasattr(shape, "image"):
                if shape.name in name_map:
                    export_filename = name_map[shape.name]

                    _, existing_ext = os.path.splitext(shape.name)
                    export_filename = f"{export_filename}{existing_ext}"

                    export_path = os.path.join(export_folder, export_filename)

                    with open(export_path, "wb") as f:
                        f.write(shape.image.blob)

                    matched_names.add(shape.name)
                    found_images.append({
                        "slide_index": slide_index + 1,
                        "shape": shape,
                        "export_path": export_path
                    })
                    message_texts.append(f"[{len(found_images)}] Slide {slide_index + 1} | Found '{shape.name}' → Exported as '{export_filename}'\n")
    missing = set(name_map.keys()) - matched_names
    if missing:
        for name in missing:
            message_texts.append(f"Warning: No image found with alt text '{name}'.")

    if not found_images:
        message_texts.append("Warning: None of the specified images were found.")
    else:
        message_texts.append(f"\n✅ Done. {len(found_images)}/{len(images_data)} image(s) "
                             f"exported to '{export_folder}'.")

    return message_texts

def find_and_export_image(prs, export_folder, image_data):
    """
    Extract a single result image from a .pptx file by its alt text.

    A lighter version of ``find_and_export_images()`` used during the
    "load from .pptx" flow (``ImagePage.set_data()``). When the original
    image file path no longer exists on the current machine, this function
    attempts to recover the image from its embedded copy in the .pptx.

    The image is identified by matching the shape's ``name`` attribute
    (alt text, set to ``image_data.image_name`` during generation) and
    saved using ``image_data.title`` as the output filename.

    Args:
        prs (pptx.Presentation): A loaded ``Presentation`` object.
        export_folder (str | Path): Directory where the extracted image
            is saved. Created if it does not exist.
        image_data (ImageEntryData): The entry whose image should be
            extracted. ``image_data.image_name`` is used for matching;
            ``image_data.title`` is used for the output filename.

    Returns:
        str | None: The absolute path to the exported image file if
            found, or ``None`` if no matching image was found in the
            presentation.
    """
    os.makedirs(export_folder, exist_ok=True)

    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "image") and shape.name == image_data.image_name:
                _, ext = os.path.splitext(shape.name)
                export_filename = f"{image_data.title}{ext}"
                export_path = os.path.join(export_folder, export_filename)

                with open(export_path, "wb") as f:
                    f.write(shape.image.blob)

                return export_path

    return None  # image not found


