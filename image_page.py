import re

from PySide6.QtWidgets import QWidget, QFileDialog
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
from pathlib import Path

from exe import resource_path
from ui_py.image_panel_ui import Ui_ImagePage
from data_classes import ImageEntryData
from pptx_func import find_and_export_image

class ImagePage(QWidget):
    """
    A single testing-result entry widget in the Results tab.

    The Results tab uses a ``QStackedWidget`` (``resultsImageContainer``)
    to hold multiple ``ImagePage`` instances — one per test result. Each
    page allows the user to:
    - Attach a result image (drag-and-drop or file dialog).
    - Enter a title (must be unique across all pages).
    - Enter a short description.
    - Mark the image as OK, NG, or "Do Not Upload" for the database.

    The data from each page is collected by ``MainWindow.get_image_entries()``
    into a list of ``ImageEntryData`` objects, which drive the insertion of
    "Testing Results" slides in the generated PowerPoint.

    Args:
        parent (QWidget, optional): Parent widget (typically MainWindow).
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_ImagePage()
        self.ui.setupUi(self)
        self._image_path = ""
        self._original_pixmap: QPixmap | None = None  # ← store original

        # ── Connect ───────────────────────────────────────────────────────────

        self.ui.attachImage.clicked.connect(lambda: self._on_attach(path = None))
        self.ui.removeImage.clicked.connect(self._on_remove)
        self.ui.imagePreviewLabel.file_dropped.connect(self._on_attach)

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _apply_pixmap(self):
        """
        Scale the stored original pixmap to fit the current label size.

        Preserves the image aspect ratio using ``Qt.KeepAspectRatio``
        with ``Qt.SmoothTransformation``. Called both on initial attachment
        and in ``resizeEvent`` so the preview stays correctly sized if the
        window is resized.
        """
        if self._original_pixmap is None or self._original_pixmap.isNull():
            return
        self.ui.imagePreviewLabel.setPixmap(
            self._original_pixmap.scaled(
                self.ui.imagePreviewLabel.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
        )

    def resizeEvent(self, event):
        """
        Re-scale the image preview when the widget is resized.

        Overrides ``QWidget.resizeEvent`` to call ``_apply_pixmap()``
        whenever the label's bounding box changes, preventing the preview
        from appearing stretched or clipped after a window resize.

        Args:
            event (QResizeEvent): The resize event from Qt.
        """
        super().resizeEvent(event)
        self._apply_pixmap()

    # ── Slots ─────────────────────────────────────────────────────────────────

    def _on_attach(self, path: str = None):
        """
        Attach an image to this result entry.

        If ``path`` is ``None`` (e.g. when the Attach Image button is
        clicked), a file dialog is shown. If ``path`` is provided (e.g.
        from a drag-and-drop signal), the dialog is skipped. After a valid
        path is obtained, the image is displayed in the preview label and
        the attachment button text is updated to show the filename.

        Args:
            path (str, optional): Absolute path to the image file. Pass
                ``None`` to open a file dialog.
        """
        if path is None:
            path, _ = QFileDialog.getOpenFileName(
                self, "Select Image", "",
                "Images (*.png *.jpg *.jpeg *.bmp)"
            )

        if not path:
            return

        self._image_path = path
        self.ui.attachImage.setText(f"{Path(path).name}")

        pixmap = QPixmap(path)
        if not pixmap.isNull():
            self._original_pixmap = pixmap  # ← save original
            self._apply_pixmap()

    def _on_remove(self):
        """
        Remove the currently attached image from this entry.

        Clears the stored image path, resets the preview label to its
        default placeholder text, and resets the attach button text.
        """
        self._image_path = ""
        self._original_pixmap = None  # ← clear original
        self.ui.imagePreviewLabel.clear()
        self.ui.imagePreviewLabel.setText("Drag & Drop Image Here")
        self.ui.imagePreviewLabel.setStyleSheet("font-style: italic;")
        self.ui.attachImage.setText("Attach Image")

    # ── Data ──────────────────────────────────────────────────────────────────

    def get_data(self) -> ImageEntryData:
        """
        Collect the current state of this page into an ``ImageEntryData`` object.

        Reads the image path, title, description, and OK/NG/do not upload radio
        button state. The title is sanitised to remove characters that are
        not permitted in Windows filenames (since the title is used as the
        image filename when extracting for the database).

        Returns:
            ImageEntryData object populated with this page's current field values.
        """
        return ImageEntryData(
            image_path=self._image_path,
            image_name=Path(self._image_path).name if self._image_path else "",
            title=self.strip_invalid_windows_filename_chars(self.ui.titleLineEdit.text().strip()),
            desc=self.ui.descLineEdit.text().strip(),
            db_upload= "OK" if self.ui.uploadRadioGroup.checkedButton().text() == "OK Image"
                        else "NG" if self.ui.uploadRadioGroup.checkedButton().text() == "NG Image"
                        else ""
        )

    @staticmethod
    def strip_invalid_windows_filename_chars(file: str) -> str:
        """
        Remove characters that are not allowed in Windows filenames.

        Strips the characters ``/ \\ : * ? " < > |`` from the input string.
        Used to sanitise the result entry title before using it as a
        filename during image extraction.

        Args:
            file (str): The raw string to sanitise (typically an image path).

        Returns:
            str: The sanitised string safe for use as a Windows filename.
        """
        # characters not allowed
        invalid_chars = r'[/\:*?"<>|]'
        return re.sub(invalid_chars, '', file)

    def set_data(self, entry: ImageEntryData, prs = None):
        """
        Populate this page's fields from a previously saved ``ImageEntryData``.

        Called by ``MainWindow.fill_data_from_load()`` when reloading a
        saved report. Sets the title, description, and OK/NG radio buttons
        from the entry, then attempts to load the result image.

        Image loading uses a two-step fallback:
        1. If the original file path (``entry.image_path``) still exists on
        this machine, it is loaded directly.
        2. If the path no longer exists (e.g. loading on a different machine)
        and a ``Presentation`` object (``prs``) is provided, the image is
        extracted from the embedded .pptx slide using the alt text tag
        (``entry.image_name``) and saved to the ``extracted_images/`` folder.

        Args:
            entry (ImageEntryData): The data to restore.
            prs (pptx.Presentation, optional): A loaded python-pptx
                ``Presentation`` object. Required for image extraction when
                original file paths are unavailable. Pass ``None`` when
                loading from a ``.json`` file.
        """
        self.ui.titleLineEdit.setText(entry.title)
        self.ui.descLineEdit.setText(entry.desc)

        if Path(entry.image_path).exists():
            self._image_path = entry.image_path
            self.ui.attachImage.setText(f"{Path(self._image_path).name}")

        elif not Path(entry.image_path).exists() and prs:
            self._image_path = resource_path(find_and_export_image(prs, resource_path("extracted_images"), entry))
            self.ui.attachImage.setText(f"Extracted: {Path(self._image_path).name}")

        if self._image_path:
            pixmap = QPixmap(self._image_path)
            print(pixmap)
            if not pixmap.isNull():
                self._original_pixmap = pixmap  # ← save original
                self._apply_pixmap()

        else:
            print(f"{entry.title} image does not exist. Please add image manually.")

        if entry.db_upload == "OK":
            self.ui.okRadio.setChecked(True)
        elif entry.db_upload == "NG":
            self.ui.ngRadio.setChecked(True)
        else:
            self.ui.noRadio.setChecked(True)
