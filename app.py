import csv
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

from PySide6.QtCore import Qt, QSettings
from PySide6.QtGui import QPixmap, QIcon, QResizeEvent
from PySide6.QtWidgets import (
    QPlainTextEdit, QComboBox,
    QListWidget, QSpinBox,
    QStackedWidget, QApplication,
    QMainWindow, QDialog,
    QVBoxLayout, QCheckBox,
    QLabel, QPushButton,
    QHBoxLayout, QFileDialog,
    QSizePolicy, QLineEdit,
    QTableWidgetItem, QHeaderView,
    QMessageBox, QDialogButtonBox
)
from pptx import Presentation
from pptx.enum.shapes import PP_PLACEHOLDER_TYPE

import customXML_data
import data_load
import parts_func
import parts_selection
import pptx_func
import se
from data_classes import (ReportData, SEData, CompanyData,
                          ApplicationData, IVModelData, MountingData,
                          ImageEntryData, SummaryData)
from drop_label import DropLabel
from exe import resource_path
from image_page import ImagePage
from parts_selection import PartsSelectionDialog
from ui_py.ui import Ui_MainWindow

class ValidationDialog(QDialog):
    """
    A modal dialog that lists all mandatory fields that were left empty
    when the user clicked Generate.

    Displayed by ``MainWindow.collect_data()`` when ``validate_data()``
    returns a non-empty list. Prevents report generation from proceeding
    until all required fields are filled.

    Args:
        missing_fields (list[str]): Human-readable field names to display
            (taken from the corresponding label text in the UI).
        parent (QWidget, optional): Parent widget.
    """
    def __init__(self, missing_fields: list, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Incomplete Submission")
        self.setMinimumWidth(350)

        layout = QVBoxLayout(self)

        # Header label
        header = QLabel("Please fill in the following mandatory fields:")
        header.setStyleSheet("font-weight: bold; color: red;")
        header.setWordWrap(True)
        layout.addWidget(header)

        # List missing fields
        fields_label = QLabel("\n".join(f"  • {field}" for field in missing_fields))
        fields_label.setStyleSheet("margin: 8px 0px;")
        fields_label.setWordWrap(True)
        layout.addWidget(fields_label)

        # OK button
        ok_button = QPushButton("OK")
        ok_button.clicked.connect(self.accept)
        ok_button.setFixedWidth(80)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(ok_button)
        layout.addLayout(btn_layout)


class ConfirmDialog(QDialog):
    """
    (STUB: Can be used in the future as a generation preview window.)
    A modal confirmation dialog asking the user to confirm submission.

    Shown after validation passes, before the report generation pipeline
    starts. Currently not used in the active code path (generation
    proceeds directly after validation).

    Args:
        parent (QWidget, optional): Parent widget.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Confirm Submission")
        self.setMinimumWidth(300)

        layout = QVBoxLayout(self)

        # Confirmation message
        msg = QLabel("Mandatory fields are filled.\n\nAre you sure you want to submit?")
        msg.setAlignment(Qt.AlignCenter)
        msg.setWordWrap(True)
        msg.setStyleSheet("margin: 10px 0px;")
        layout.addWidget(msg)

        # Confirm / Cancel buttons
        btn_layout = QHBoxLayout()
        confirm_button = QPushButton("Confirm")
        cancel_button = QPushButton("Cancel")

        confirm_button.setFixedWidth(90)
        cancel_button.setFixedWidth(90)

        confirm_button.clicked.connect(self.accept)
        cancel_button.clicked.connect(self.reject)

        btn_layout.addStretch()
        btn_layout.addWidget(confirm_button)
        btn_layout.addWidget(cancel_button)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)


class DatabaseCommitDialog(QDialog):
    """
        The "Upload to Database" dialog.

        Allows user to attach a completed .pptx report and specify
        the database folder path (a locally synced SharePoint directory).
        On confirmation, the dialog:
        1. Validates that the .pptx contains Keyence hidden metadata.
        2. Checks for duplicate files in the database folder.
        3. Writes the .json metadata file.
        4. Extracts testing result images from the .pptx.
        5. Copies the .pptx into the database folder.

        The database path is persisted between sessions using ``QSettings``
        (stored under key ``"database_path"`` in the ``"KEYENCE"`` /
        ``"IV-TEST-REPORTGENERATOR"`` settings scope).

        Args:
            parent (QWidget, optional): Parent widget.
    """
    database_path: str

    def __init__(self, parent=None):
        super().__init__(parent)
        self.selected_file = None
        self.settings = QSettings("KEYENCE", "IV-TEST-REPORT-GENERATOR")
        self.database_path = str(self.settings.value("database_path", ""))
        self.setWindowTitle("Upload to Database")
        self.setFixedSize(500, 150)

        layout = QVBoxLayout(self)

        # ── Row 1: Attach .pptx ────────────────────────────────────────
        attach_layout = QHBoxLayout()
        attach_btn = QPushButton("Attach .pptx")
        attach_btn.setSizePolicy(QSizePolicy.Policy.Maximum, attach_btn.sizePolicy().verticalPolicy())
        attach_btn.clicked.connect(self._browse_file)

        self.file_label = DropLabel(accepted_extensions=['.pptx'])
        self.file_label.setText("No file selected")
        self.file_label.setWordWrap(True)
        self.file_label.file_dropped.connect(self._on_file_dropped)

        attach_layout.addWidget(attach_btn)
        attach_layout.addWidget(self.file_label)
        layout.addLayout(attach_layout)

        # ── Row 2: Database Path ───────────────────────────────────────
        db_layout = QHBoxLayout()
        db_label = QLabel("Database Path")
        db_label.setSizePolicy(QSizePolicy.Policy.Maximum, db_label.sizePolicy().verticalPolicy())

        self.db_path_line = QLineEdit()
        self.db_path_line.setReadOnly(True)
        self.db_path_line.setPlaceholderText("No folder selected")

        if self.database_path:
            self.db_path_line.setText(self.database_path)

        db_browse_btn = QPushButton("...")
        db_browse_btn.setFixedWidth(30)
        db_browse_btn.clicked.connect(self._browse_database_path)

        db_layout.addWidget(db_label)
        db_layout.addWidget(self.db_path_line)
        db_layout.addWidget(db_browse_btn)
        layout.addLayout(db_layout)

        # ── Standard Dialog Buttons ────────────────────────────────────
        self.button_box = QDialogButtonBox()
        self.button_box.addButton("Upload to Database", QDialogButtonBox.ButtonRole.AcceptRole)
        self.button_box.addButton(QDialogButtonBox.StandardButton.Cancel)

        self.button_box.accepted.connect(self._on_commit)
        self.button_box.rejected.connect(self.reject)  # ✅ Cancel closes dialog

        layout.addWidget(self.button_box)

    def _browse_database_path(self):
        folder_path = QFileDialog.getExistingDirectory(self, "Select Database Folder", "")
        if folder_path:
            self.database_path = folder_path
            self.db_path_line.setText(folder_path)
            self.settings.setValue("database_path", folder_path)
            self.settings.sync()

    def _on_file_dropped(self, path: str):
        self.selected_file = path
        self.file_label.setText(path.split("/")[-1])

    def _browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open PowerPoint File", "", "PowerPoint Files (*.pptx)")
        if file_path:
            self.selected_file = file_path
            self.file_label.setText(file_path.split("/")[-1])

    def _on_commit(self):
        """
        Execute the full database upload pipeline.

        Called when the user clicks "Upload to Database". Runs in two
        stages to ensure nothing is written to disk if the file is invalid:

        **Stage 1 — Validate (before writing anything):**
        Opens the .pptx as a ZIP archive and calls
        ``customXML_data._find_keyence_item_number()`` to confirm that
        embedded Keyence metadata exists.
        Shows an error dialog and aborts if:

        - No metadata is found (file was not generated by this app).
        - The .pptx is currently open in another application (``PermissionError``).

        **Stage 2 — Write to database folder:**

        - Checks for an existing .pptx with the same name in the destination folder. If found, warns the user and aborts.

        - Writes the .json metadata file.

        - Extracts and saves result images.

        - Copies the .pptx to the destination.

        - Shows a completion dialog with a summary of exported images.
        """
        if not self.selected_file or not self.database_path:
            return

        pptx_path = Path(self.selected_file)
        pptx_name = pptx_path.stem

        dest_folder = Path(self.database_path).resolve() / pptx_name

        # ── Step 1: Check for hidden data BEFORE copying anything ─────────
        try:
            self.button_box.setEnabled(False) #disable during processing
            with zipfile.ZipFile(self.selected_file, 'r') as z:
                n = customXML_data._find_keyence_item_number(z)
                if n is None:
                    raise KeyError("No Keyence schema URI found")

                with z.open(f"customXml/item{n}.xml") as f:
                    raw = f.read().decode("utf-8")

            inner = re.search(
                r'<keyenceReport[^>]*>(.*?)</keyenceReport>', raw, re.DOTALL
            ).group(1)
            json_str = (
                inner
                .replace("&amp;", "&")
                .replace("&lt;", "<")
                .replace("&gt;", ">")
                .strip()
            )

        except (KeyError, AttributeError):
            msg_box = QMessageBox(self)
            msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
            msg_box.setIcon(QMessageBox.Warning)
            msg_box.setWindowTitle("No Test Data Found")
            msg_box.setText(
                f"No hidden test data found in {pptx_name}.\nThis function only works with PPTX produced from this application.")
            msg_box.setStandardButtons(QMessageBox.Ok)
            msg_box.exec()
            print(f"No hidden data found in {self.selected_file}")
            return  # ← Abort early, nothing has been written to disk yet

        except PermissionError:
            msg_box = QMessageBox(self)
            msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
            msg_box.setIcon(QMessageBox.Warning)
            msg_box.setWindowTitle("PPTX is Opened")
            msg_box.setText(
                f"PPTX is currently opened in another application. Close it and try again.")
            msg_box.setStandardButtons(QMessageBox.Ok)
            msg_box.exec()
            return  # ← Abort early, nothing has been written to disk yet

        finally:
            self.button_box.setEnabled(True) #enable

        # ── Step 2: Hidden data confirmed — check for dupes then copy and write ─────
        dest_folder.mkdir(parents=True, exist_ok=True)
        dest_pptx = dest_folder / pptx_path.name

        if dest_pptx.exists():
            msg_box = QMessageBox(self)
            msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
            msg_box.setIcon(QMessageBox.Warning)
            msg_box.setWindowTitle("PPTX Already Exists")
            msg_box.setText(
                "PPTX already exists in the database folder. To change the PPTX, please delete and wait for OneDrive syncing before retrying.\n\nMake sure that the existing entry in SharePoint List is deleted")
            msg_box.setDetailedText(f"{dest_pptx}")
            msg_box.setStandardButtons(QMessageBox.Ok)
            msg_box.exec()
            return

        json_dest = os.path.join(dest_folder, pptx_name + ".json")
        with open(json_dest, 'w', encoding='utf-8') as f:
            f.write(json_str)

        hidden_data = None
        try:
            hidden_data = customXML_data.extract_custom_xml(self.selected_file)
        finally:
            if hidden_data:
                results = hidden_data.results
                msg_text = [f"JSON file created in {json_dest}\n"]

                msg_text.extend(pptx_func.find_and_export_images(Presentation(str(pptx_path)), dest_folder, results))
                shutil.copy2(pptx_path, dest_pptx)

                msg_box = QMessageBox(self)
                msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
                msg_box.setIcon(QMessageBox.Information)
                msg_box.setWindowTitle("PPTX Upload Completed")
                msg_box.setText(
                    "\n".join(msg_text))
                msg_box.setDetailedText(f"{dest_pptx}")
                msg_box.setStandardButtons(QMessageBox.Ok)
                msg_box.exec()

            else:
                msg_box = QMessageBox(self)
                msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
                msg_box.setIcon(QMessageBox.Warning)
                msg_box.setWindowTitle("Cannot Extract Data")
                msg_box.setText(
                    "Failed to Extract Data. PPTX may be generated with an older version of the software.")
                msg_box.setStandardButtons(QMessageBox.Ok)
                msg_box.exec()

class SettingsDialog(QDialog):
    """
    Application settings dialog.

    Provides buttons to open data files for editing and to restore all
    files to their factory defaults. Opening files uses the Windows
    "Open With" dialog (``OpenWith.exe``) so the user can choose their
    preferred editor.

    Args:
        parent (QWidget, optional): Parent widget.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.setWindowIcon(QIcon(resource_path("logo.ico")))
        self.setFixedWidth(300)
        self.setModal(True)

        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)
        self.setLayout(layout)

        # --- Title ---
        title = QLabel("Settings")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # --- Buttons ---
        self.btn_one = QPushButton("Modify SE Details (csv)")
        self.btn_two = QPushButton("Modify Default Parts (csv)")
        self.btn_three = QPushButton("Modify Parts Catalogue")
        self.btn_four = QPushButton("Modify FOV Data (csv)")
        self.btn_five = QPushButton("Modify PPTX Template")
        self.btn_six = QPushButton("Restore to Default")


        for btn in [self.btn_one, self.btn_two, self.btn_three, self.btn_four, self.btn_five, self.btn_six]:
            layout.addWidget(btn)

        layout.addStretch()

        self.btn_one.clicked.connect(self.se_csv)
        self.btn_two.clicked.connect(self.default_part_csv)
        self.btn_three.clicked.connect(self.open_parts_dir)
        self.btn_four.clicked.connect(self.fov_data_csv)
        self.btn_five.clicked.connect(self.open_pptx_dir)
        self.btn_six.clicked.connect(self.restore_to_default)

    def se_csv(self):
        self._open_file_with_app_picker(resource_path("se.csv"))

    def default_part_csv(self):
        self._open_file_with_app_picker(resource_path("parts/default_parts.csv"))

    @staticmethod
    def open_parts_dir():
        os.startfile(resource_path("parts"))

    def fov_data_csv(self):
        self._open_file_with_app_picker(resource_path("fov_data.csv"))

    @staticmethod
    def open_pptx_dir():
        os.startfile(resource_path("pptx templates"))

    @staticmethod
    def restore_to_default():
        """
        Restore all modifiable data files to their factory defaults.

        Shows a confirmation dialog first. If confirmed, recursively
        copies all files from the ``default/`` folder over the working
        directory (``dirs_exist_ok=True``), overwriting any changes the
        user has made to CSVs or templates.
        """
        warning_msg_box = QMessageBox()
        warning_msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
        warning_msg_box.setIcon(QMessageBox.Warning)
        warning_msg_box.setWindowTitle("Restore to Default")
        warning_msg_box.setText("Are you sure you want to restore all data & templates to their default values?")
        warning_msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        warning_msg_box.setDefaultButton(QMessageBox.No)
        if warning_msg_box.exec() == QMessageBox.Yes:
            src = Path(resource_path("default"))
            dst = Path(resource_path(""))
            shutil.copytree(src, dst, dirs_exist_ok=True, copy_function=shutil.copy2)
            done_msg_box = QMessageBox()
            done_msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
            done_msg_box.setIcon(QMessageBox.Information)
            done_msg_box.setWindowTitle("Restore to Default")
            done_msg_box.setText("All data & templates have been restored to their default values.")
            done_msg_box.setStandardButtons(QMessageBox.Ok)
            done_msg_box.exec()

    @staticmethod
    def _open_file_with_app_picker(file_path):
        # Absolute path ensures Windows can find the file reliably
        abs_path = os.path.abspath(file_path)

        if not os.path.exists(abs_path):
            print(f"Error: The file '{abs_path}' does not exist.")
            return

        try:
            # Launch the native Windows "Open With" dialog
            subprocess.Popen([r"C:\Windows\System32\OpenWith.exe", abs_path])
            print("Windows 'Open With' dialog triggered successfully.")
        except Exception as e:
            print(f"Failed to open dialog: {e}")

class MainWindow(QMainWindow):
    """
    The main application window.

    Hosts the six-tab report entry form (Basic Info, Application,
    IV Model & Parts, Mounting, Results, Summary) and the toolbar.
    Coordinates the full report generation pipeline via
    ``collect_data()`` → ``submit_data()``.

    Also handles loading previously saved reports back into the form
    via ``load_pptx_json()`` → ``fill_data_from_load()``.

    Key instance attributes:
        _mounting_image_path (str | None): Absolute path to the
            currently attached mounting image, or ``None``.
        parts_csv_path (str | None): Path to the currently loaded
            parts catalogue CSV, or ``None``.
        parts_by_group (dict): Grouped parts data for the current
            model. Set by ``_trigger_parts_list_update()``.
        parts_by_number (dict): Flat part number lookup for the current
            model. Set by ``_trigger_parts_list_update()``.
        parts_order_index (dict): Part number → CSV row index for
            ordering. Set by ``_trigger_parts_list_update()``.
    """
    def __init__(self):
        super().__init__()
        os.makedirs(resource_path("extracted_images"), exist_ok=True)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowIcon(QIcon(resource_path("logo.ico")))

        self.ui.seComboBox.addItems(sorted(se.get_se_shortname()))
        self.ui.testReportTabWidget.setCurrentIndex(0)

        self._mounting_image_path = None
        self.parts_csv_path = None

        self._update_image_counter()  # initialize counter to "Entry 0 of 0"

        table = self.ui.partsListPreviewTable
        table.setRowCount(0)  # clear existing rows
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)

        self._connect_signals()
        self._set_defaults()

    def _connect_signals(self):
        # SE info
        self.ui.seComboBox.currentTextChanged.connect(self._get_and_disp_se_info)

        # Change model names according to model type
        self.ui.ivGenComboBox.currentTextChanged.connect(self._populate_iv_models)
        self.ui.modelTypeComboBox.currentTextChanged.connect(self._populate_iv_models)

        # attachments & polarizer
        self.ui.attachmentCheckBox.checkStateChanged.connect(self._toggle_attachment_combo)
        self.ui.ivGenComboBox.currentTextChanged.connect(self._populate_attachments_polarizer)
        self.ui.modelTypeComboBox.currentTextChanged.connect(self._populate_attachments_polarizer)
        self.ui.polarizerCheckBox.checkStateChanged.connect(self._toggle_polarizer_combo)

        #advanced parts list
        self.ui.modelComboBox.currentTextChanged.connect(self._trigger_parts_list_update)
        self.ui.attachmentComboBox.currentTextChanged.connect(self._trigger_parts_list_update)
        self.ui.polarizerComboBox.currentTextChanged.connect(self._trigger_parts_list_update)

        # Advanced Parts Signals
        self.ui.customizePartsListPush.clicked.connect(self._open_parts_dialog)

        # NEXT navigation buttons
        self.ui.basicInfoNextPush.clicked.connect(self._tabwidget_index_next)
        self.ui.applicationNextPush.clicked.connect(self._tabwidget_index_next)
        self.ui.mountingNextPush.clicked.connect(self._tabwidget_index_next)
        self.ui.resultsNextPush.clicked.connect(self._tabwidget_index_next)
        self.ui.ivModelNextPush.clicked.connect(self._tabwidget_index_next)

        # BACK navigation buttons
        self.ui.applicationBackPush.clicked.connect(self._tabwidget_index_back)
        self.ui.ivModelBackPush.clicked.connect(self._tabwidget_index_back)
        self.ui.mountingBackPush.clicked.connect(self._tabwidget_index_back)
        self.ui.resultsBackPush.clicked.connect(self._tabwidget_index_back)
        self.ui.summaryBackPush.clicked.connect(self._tabwidget_index_back)

        # Tool list buttons
        self.ui.toolsAdd.clicked.connect(self._add_tool_list)
        self.ui.toolsDelete.clicked.connect(self._del_tool_list)

        # SUBMIT button
        self.ui.submitPush.clicked.connect(self.collect_data)

        # Attaching / Removing Mounting Images Push Button
        self.ui.mountingImageAdd.clicked.connect(lambda: self._attach_mounting_image(path=None))
        self.ui.mountingImageRemove.clicked.connect(self._remove_mounting_image)
        self.ui.mountingImagePreview.file_dropped.connect(self._attach_mounting_image)

        # Results Image Panel
        self.ui.imagePanelAddPush.clicked.connect(self._on_image_add)
        self.ui.imagePanelRemovePush.clicked.connect(self._on_image_remove)
        self.ui.imagePanelPreviousPush.clicked.connect(self._on_image_previous)
        self.ui.imagePanelNextPush.clicked.connect(self._on_image_next)
        self.ui.previewPush.clicked.connect(self._on_preview)
        self.ui.imagePanelMoveUp.clicked.connect(self._on_image_move_up)
        self.ui.imagePanelMoveDown.clicked.connect(self._on_image_move_down)

        # ToolBar
        self.ui.actionCommit.triggered.connect(self._open_commit_dialog)
        self.ui.actionReset.triggered.connect(self._action_reset)
        self.ui.actionLoad.triggered.connect(self.load_pptx_json)
        self.ui.actionSettings.triggered.connect(self._open_settings_dialog)

    def _set_defaults(self):
        """
        Set all form inputs to their initial default values.

        Called during ``__init__`` and after a form reset. Sets:

        - Polarizer and attachment checkboxes to unchecked.

        - Attachment and model type dropdowns to index 0.

        - IV orientation to Vertical.

        - Removes any mounted image and clears SE info display labels.

        - Triggers parts list update and populates IV model dropdown.
        """
        self.ui.polarizerCheckBox.setChecked(False)
        self.ui.attachmentCheckBox.setChecked(False)
        self.ui.attachmentComboBox.setCurrentIndex(0)
        self.ui.modelTypeComboBox.setCurrentIndex(0)
        self.ui.ivGenComboBox.setCurrentIndex(0)
        self.ui.ivVerticalRadio.setChecked(True)

        #mounting image
        self._remove_mounting_image()

        #se info display
        self.ui.seFullNameDisp.clear()
        self.ui.sePosDisp.clear()
        self.ui.seHpDisp.clear()
        self.ui.seEmailDisp.clear()

        self._trigger_parts_list_update()
        self._populate_iv_models()
        self._toggle_attachment_combo()
        self._toggle_polarizer_combo()

    def _toggle_attachment_combo(self):
        """
        Show or hide the attachment dropdown based on the checkbox state.

        When the attachment checkbox is checked, populates and shows the
        attachment dropdown. When unchecked, clears and hides it. Called
        whenever the checkbox state changes and also on ``_set_defaults()``.
        """

        if self.ui.attachmentCheckBox.isChecked():
            self._populate_attachments_polarizer()
            self.ui.attachmentComboBox.setVisible(True)
            self.ui.attachmentComboBox.setEnabled(True)
        else:
            self.ui.attachmentComboBox.clear()
            self.ui.attachmentComboBox.setVisible(False)
            self.ui.attachmentComboBox.setEnabled(False)

    def _toggle_polarizer_combo(self):
        """
        Show or hide the polarizer dropdown based on the checkbox state.

        When the Polarizer checkbox is checked, shows the dropdown (which
        was already populated by ``_populate_attachments_polarizer()``).
        When unchecked, hides the dropdown and resets its selection to -1.
        """
        if self.ui.polarizerCheckBox.isChecked():
            self.ui.polarizerComboBox.setVisible(True)
            self.ui.polarizerComboBox.setEnabled(True)
        else:
            self.ui.polarizerComboBox.setCurrentIndex(-1)
            self.ui.polarizerComboBox.setVisible(False)
            self.ui.polarizerComboBox.setEnabled(False)

    def _trigger_parts_list_update(self):
        """
        Reload the parts catalogue and refresh the preview table.

        Called whenever the IV model, attachment, or polarizer selection
        changes. If no model is selected, the parts table is hidden and
        the customise button is disabled. Otherwise:

        1. Determines the correct CSV path for the current model.

        2. Loads the catalogue data via ``parts_selection.load_parts_from_csv()``.

        3. Calls ``preload_parts_by_number()`` with the default parts for
        the current gen/type combination to pre-populate the table.
        """
        if self.ui.modelComboBox.currentIndex() == -1:
            self.ui.customizePartsListPush.setEnabled(False)
            self.ui.partsListPreviewTable.setVisible(False)
            self.ui.partsListPreviewTable.clearContents()
        else:
            self.ui.customizePartsListPush.setEnabled(True)
            # init_parts_list
            # Must have a model selected, because CSV path depends on it
            model = self.ui.modelComboBox.currentText()
            if not model:
                raise ValueError("No model selected; cannot preload parts.")

            # Ensure CSV lookup tables are loaded
            path = self._get_parts_csv_path_by_model(model)
            if not path:
                raise ValueError(f"Could not find parts CSV for model: {model}")

            self.parts_by_group, self.parts_by_number, self.parts_order_index = (
                parts_selection.load_parts_from_csv(resource_path(path))
            )
            self.ui.partsListPreviewTable.clearContents()
            self.ui.customizePartsListPush.setVisible(True)
            self.ui.partsListPreviewTable.setVisible(True)
            self.preload_parts_by_number(self.get_preload_parts())

    def _open_commit_dialog(self):
        """
        Open the ``DatabaseCommitDialog`` and update the status bar.

        Shows the dialog modally. Updates the status bar with a success
        or cancellation message depending on the dialog result.
        """
        dlg = DatabaseCommitDialog(parent=self)
        if dlg.exec() == QDialog.Accepted:
            self.ui.statusBar.showMessage("Upload to database successful", timeout=10000)
        else:
            self.ui.statusBar.showMessage("Upload cancelled", timeout=10000)

    def _open_settings_dialog(self):
        dlg = SettingsDialog(parent=self)
        dlg.exec()

    @staticmethod
    def _get_parts_csv_path_by_model(model_number):
        """
        Determine the parts catalogue CSV path for a given model number.

        Uses the model number string to extract the IV generation and
        model type (compact vs. integrated) and constructs the
        corresponding CSV filename.

        Logic:

        - Generation: look for ``"IV4"``, ``"IV3"``, or ``"IV2"`` in the model number.

        - Model type: ``"compact"`` if ``"G"`` is present (e.g. ``IV4-G500CA``); ``"integrated"`` otherwise.

        - Only sensor head models (ending in ``"CA"`` or ``"MA"``) are valid inputs.

        Args:
            model_number (str): The full model number
                (e.g. ``"IV4-G500CA"``).

        Returns:
            str | None: A relative path such as
                ``"parts/iv4_compact_parts.csv"``, or ``None`` if
                the model number is empty, unrecognised, or does not
                end in ``"CA"`` / ``"MA"``.

        Example:
            >>> MainWindow._get_parts_csv_path_by_model("IV4-G500CA")
            returns: "parts/iv4_compact_parts.csv"
        """
        if not model_number:
            return None
        for gen in ["IV4", "IV3", "IV2"]:
            if gen in model_number:
                break
        else:
            return None
        if "CA" not in model_number and "MA" not in model_number:
            return None
        model_type = "compact" if "G" in model_number else "integrated"
        return rf"parts/{gen.lower()}_{model_type}_parts.csv"

    def _open_parts_dialog(self):
        """
        Open the advanced parts selection dialog.

        Loads the catalogue for the currently selected model, pre-populates
        the dialog with whatever is already in the preview table, and updates
        the preview table from the dialog's selection on confirmation.
        """
        if self.ui.modelComboBox.currentText():
            path = self._get_parts_csv_path_by_model(self.ui.modelComboBox.currentText())
            self.parts_by_group, self.parts_by_number, self.parts_order_index = parts_selection.load_parts_from_csv(
                resource_path(path))
            dialog = PartsSelectionDialog(
                self.parts_by_group,
                self.parts_by_number,
                self.parts_order_index,
                parent=self
            )
        else:
            raise ValueError("No model selected")

        saved = self.read_saved_parts_from_preview_table()
        dialog.set_selected_parts(saved)

        if dialog.exec() == QDialog.Accepted:
            selected = dialog.get_selected_parts()
            self._update_preview_parts_list_table(selected)

    def _update_preview_parts_list_table(self, selected_parts):
        """
        Repopulate the parts preview table from a list of selected parts.

        Clears the table and re-inserts all parts sorted by their position
        in the parts catalogue CSV (using ``self.parts_order_index``).

        Args:
            selected_parts (list[dict]): List of part dicts, each with
                ``"number"``, ``"description"``, and ``"quantity"`` keys.
        """
        table = self.ui.partsListPreviewTable
        table.setRowCount(0)

        # Sort by the same tree order index used by the dialog
        selected_parts_sorted = sorted(
            selected_parts,
            key=lambda p: self.parts_order_index.get(p["number"], 10 ** 12)
        )

        for part in selected_parts_sorted:
            row = table.rowCount()
            table.insertRow(row)
            table.setItem(row, 0, QTableWidgetItem(part["number"]))
            table.setItem(row, 1, QTableWidgetItem(part["description"]))
            table.setItem(row, 2, QTableWidgetItem(str(part["quantity"])))

    def get_attachment_names(self):
        """
        Return the display names of all attachment parts currently in
        the parts preview table.

        Reads the part numbers from the preview table and delegates to
        ``parts_func.get_attachment_display_name()`` to find which ones
        belong to the ``"Attachment"`` category.

        Returns:
            list[str]: Display names for all attachment parts selected.
        """
        parts_dict = self.read_saved_parts_from_preview_table()
        parts_list = [part["number"] for part in parts_dict]
        attach_disp_list = parts_func.get_attachment_display_name(parts_list)
        return attach_disp_list

    def get_preload_parts(self):
        """
        Build the initial default parts list for the current model selection.

        Combines:

        1. Default parts from ``parts/default_parts.csv`` matching the
        current IV generation and model type.

        2. The currently selected sensor head model number.

        3. Attachment and polarizer part numbers (via
        ``parts_func.get_attachment_part_number()``).

        The combined list is sorted by ``self.parts_order_index`` to
        maintain catalogue CSV order.

        Returns:
            list[str]: Part numbers in catalogue order, ready to be
                passed to ``preload_parts_by_number()``.
        """
        #gets default parts according to gen & type
        iv_type = self.ui.modelTypeComboBox.currentText().replace(" Type", "")
        iv_gen = self.ui.ivGenComboBox.currentText()

        print(f"default iv_type: {iv_type}")
        print(f"default iv_gen: {iv_gen}")

        part_number = []
        with open(resource_path(r"parts/default_parts.csv"), newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                gen_match = (iv_gen is None) or (row["Gen"] == iv_gen)
                type_match = (iv_type is None) or (row["Type"] == iv_type)

                if gen_match and type_match:
                    part_number.append(row["Part Number"])

        #add sensor head part number
        model_number = self.ui.modelComboBox.currentText()
        part_number.append(model_number)

        attachment = self.ui.attachmentComboBox.currentText()
        polarizer = self.ui.polarizerComboBox.currentText()

        #get attachment
        attachment_list = parts_func.get_attachment_part_number(model_number, attachment, polarizer)
        if attachment_list:
            part_number.extend(attachment_list)

        part_number.sort(key=lambda p: self.parts_order_index.get(p, 10 ** 12))

        return part_number

    def preload_parts_by_number(self, part_numbers: list[str]):
        """
        Add parts to the preview table by part number, avoiding duplicates.

        For each part number in ``part_numbers``, looks up the full
        metadata from ``self.parts_by_number``. Parts not found in the
        catalogue CSV are skipped with a console warning. Quantity is
        always set to 1 for preloaded parts.

        The new parts are merged with whatever is already in the table
        and ``_update_preview_parts_list_table()`` is called to refresh
        the display in sorted order.

        Args:
            part_numbers (list[str]): Part numbers to add. Already-present parts are silently skipped.
        """
        print(f"preloading: {part_numbers}")

        # Current preview table state (avoid duplicates)
        existing = {p["number"] for p in self.read_saved_parts_from_preview_table()}

        to_add: list[dict] = []
        for pn in part_numbers:
            pn = (pn or "").strip()
            if not pn or pn in existing:
                continue

            meta = self.parts_by_number.get(pn)
            if not meta:
                # If you prefer to silently skip unknown part numbers, keep this as 'continue'
                # If you want to fail fast, change to: raise KeyError(...)
                print(f"[preload_parts_by_number] Unknown part number in CSV: {pn}")
                continue

            to_add.append({
                "number": pn,
                "description": meta.get("description", ""),
                "quantity": 1,
            })

        if not to_add:
            return

        # Merge with current rows and refresh table using your existing ordering logic
        merged = self.read_saved_parts_from_preview_table() + to_add
        self._update_preview_parts_list_table(merged)

    def read_saved_parts_from_preview_table(self, desc=True) -> list[dict]:
        """
        Read the current contents of the parts preview table into a list.

        Used as the communication bridge between the preview table and the
        parts selection dialog — the dialog is seeded with the table's
        current contents, and confirmed changes are written back to the
        table.

        Also used during data collection to build ``IVModelData.iv_parts``.

        Args:
            desc (bool): If ``True`` (default), the description for each
            part is looked up from ``self.parts_by_number`` (the CSV is
            the authoritative source). If ``False``, only ``"number"``
            and ``"quantity"`` are included.

        Returns:
            list[dict]: Parts in catalogue order. Each dict has:

                - ``"number"`` (str): Part number.

                - ``"description"`` (str): Description (if ``desc=True``).

                - ``"quantity"`` (int): Quantity from the Qty column.
        """
        table = self.ui.partsListPreviewTable
        result = []
        for row in range(table.rowCount()):
            pn_item = table.item(row, 0)
            qty_item = table.item(row, 2)
            if not pn_item:
                continue
            pn = pn_item.text().strip()
            qty = int(qty_item.text()) if qty_item and qty_item.text().isdigit() else 1

            if desc:
                # Always use CSV description as authoritative
                description = self.parts_by_number.get(pn, {}).get("description", "")
                result.append({"number": pn, "description": description, "quantity": qty})
            else:
                result.append({"number": pn, "quantity": qty})

        # keep canonical order
        result.sort(key=lambda p: self.parts_order_index.get(p["number"], 10 ** 12))
        return result

    def get_selected_parts_info(self) -> tuple[list[dict], list[str], list[str]]:
        """
        Return categorised part information for all selected parts.

        Reads the preview table and categorises each part into three groups:

        1. **All parts** with display names and quantities — used for the
        parts list table on the System Configuration slide.

        2. **Sensor head models** (parts ending in ``"CA"`` or ``"MA"``) —
        used on slides that show the specific model name.

        3. **Attachment parts** (category == ``"Attachment"``) — used on
        the Summary slide to list attachments used.

        Returns:
            tuple[list[dict], list[str], list[str]]: A three-element tuple:

            - ``display_names_with_qty``: list of `{"display_name": str, "quantity": int}`
            - ``camera_model_display_names``: list of str (sensor head display names)

            - ``attachment_display_names``: list of str (attachment display names)
        """

        table = self.ui.partsListPreviewTable

        display_names_with_qty: list[dict] = []
        camera_model_display_names: list[str] = []
        attachment_display_names: list[str] = []

        for row in range(table.rowCount()):
            pn_item = table.item(row, 0)
            qty_item = table.item(row, 2)

            if not pn_item:
                continue

            part_number = pn_item.text().strip()
            quantity = int(qty_item.text()) if qty_item and qty_item.text().isdigit() else 1

            # Look up full part metadata from CSV
            part_meta = self.parts_by_number.get(part_number, {})
            display_name = part_meta.get("display_name", part_number)  # fallback to part number
            category = part_meta.get("category", "")

            # ── 1. All selected parts: display name + quantity ─────────────
            display_names_with_qty.append({
                "display_name": display_name,
                "quantity": quantity
            })

            # ── 2. Parts whose number ends with "CA" or "MA" ───────────────
            if part_number.endswith("CA") or part_number.endswith("MA"):
                camera_model_display_names.append(display_name)

            # ── 3. Parts under "Attachments" category ──────────────────────
            if category.strip().lower() == "attachment":
                attachment_display_names.append(display_name)

        return display_names_with_qty, camera_model_display_names, attachment_display_names

    def _tabwidget_index_next(self):
        current_index = self.ui.testReportTabWidget.currentIndex()
        self.ui.testReportTabWidget.setCurrentIndex(current_index + 1)

    def _tabwidget_index_back(self):
        current_index = self.ui.testReportTabWidget.currentIndex()
        self.ui.testReportTabWidget.setCurrentIndex(current_index - 1)

    def _get_and_disp_se_info(self, shortname):
        """
        Look up SE data by short name and update the info display labels.

        Called when the SE dropdown selection changes. Updates the
        Full Name, Position, H/P, and Email display labels with the
        data from ``se.get_se_data()``.

        Args:
            shortname (str): The selected SE short name.

        Returns:
            tuple[str | None, str | None, str | None, str | None]:
                ``(name, position, mobile, email)`` if found, or
                ``(None, None, None, None)`` if the SE is not in the CSV.
        """
        se_info = se.get_se_data(shortname)
        if isinstance(se_info, dict):
            name = se_info.get("name")
            position = se_info.get("position")
            mobile = se_info.get("mobile")
            email = se_info.get("email")

            self.ui.seFullNameDisp.setText(name)
            self.ui.sePosDisp.setText(position)
            self.ui.seHpDisp.setText(mobile)
            self.ui.seEmailDisp.setText(email)
            return name, position, mobile, email
        else:
            print("No SE Found")
            return None, None, None, None

    def validate_data(self) -> list:
        """
        Check that all mandatory form fields are filled.

        Mandatory fields are:

        - SE selection (dropdown index not -1)

        - Report Title

        - Company Full Name

        - Company Short Name

        - Application description

        - IV Model selection

        - Industry selection

        Returns:
            list[str]: A list of human-readable field names for any fields
                that are empty or unselected. An empty list means all
                mandatory fields are valid and generation can proceed.
        """
        missing = []

        if self.ui.seComboBox.currentIndex() == -1:
            missing.append(self.ui.seFormLabel.text())

        if not self.ui.appTitleLineEdit.text():
            missing.append(self.ui.reportTitleLabel.text())

        if not self.ui.compFullNameLine.text():
            missing.append(self.ui.fullNameLabel.text())

        if not self.ui.compShortNameLine.text():
            missing.append(self.ui.shortNameLabel.text())

        if not self.ui.appTextEdit.toPlainText():
            missing.append(self.ui.appLabel.text())

        if self.ui.modelComboBox.currentIndex() == -1:
            missing.append(self.ui.modelNameLabel.text())

        if self.ui.compIndustryCombo.currentIndex() == -1:
            missing.append(self.ui.industryLabel.text())

        return missing

    def check_duplicate_title(self):
        """
        Detect duplicate titles across all entries in the Results tab.

        Iterates over all ``ImagePage`` widgets in the stacked widget and
        reads each one's title ``QLineEdit``. Titles that appear more than
        once are collected into the result.

        Returns:
            tuple[list[int], list[str]]: A two-element tuple:
            - ``dupli_index``: 0-based indices of all entries with
              a duplicated title.
            - ``dupli_text``: The duplicated title strings (one entry
              per occurrence, so each duplicated title appears multiple
              times in this list).
        """
        stack = self.ui.resultsImageContainer
        widget_list = [stack.widget(i) for i in range(stack.count())]
        # ── 1. Collect (index, text) pairs ──────────────────────────────────────
        index_text_pairs = []
        for idx, widget in enumerate(widget_list):
            line_edit = widget.findChild(QLineEdit)
            if line_edit is not None:
                index_text_pairs.append((idx, line_edit.text().strip()))

        # ── 2. Find which text values appear more than once ──────────────────────
        from collections import Counter
        text_counts = Counter(text for _, text in index_text_pairs)
        duplicate_texts = {text for text, count in text_counts.items() if count > 1}

        # ── 3. Build result lists ────────────────────────────────────────────────
        dupli_index = [idx for idx, text in index_text_pairs if text in duplicate_texts]
        dupli_text = [text for idx, text in index_text_pairs if text in duplicate_texts]

        return dupli_index, dupli_text

    def collect_data(self):
        """
        Entry point for report generation. Called when the user clicks Generate.

        Performs two validation checks before proceeding:

        1. **Mandatory field validation** — calls ``validate_data()``.
        If any fields are missing, shows ``ValidationDialog`` and aborts.

        2. **Duplicate title check** — calls ``check_duplicate_title()``.
        If duplicates exist, shows a warning with page numbers and aborts.

        If both checks pass, reads all GUI inputs and constructs a fully
        populated ``ReportData`` dataclass, then calls ``submit_data()``.

        The ``tools`` list is read from the ``toolsList`` widget.
        Limitation lines are filtered to exclude empty strings.
        """
        # ── Validate ──────────────────────────────────────────────
        missing_fields = self.validate_data()
        if missing_fields:
            # Case 1: show validation error dialog
            dlg = ValidationDialog(missing_fields, parent=self)
            dlg.exec()
            return

        dupli_index, dupli_text = self.check_duplicate_title()
        if dupli_index:
            # ── 1. Group page numbers by their duplicate text ────────────────────────
            title_to_pages = defaultdict(list)
            for idx, text in zip(dupli_index, dupli_text):
                title_to_pages[text].append(idx + 1)  # Convert to 1-based page number

            # ── 2. Build the message string ──────────────────────────────────────────
            lines = ["The following duplicate titles were found:\n"]
            for title, pages in title_to_pages.items():
                page_str = ", ".join(f"Page {p}" for p in pages)
                lines.append(f'  • "{title}"  →  {page_str}')

            message = "\n".join(lines)

            # ── 3. Display the warning message box ──────────────────────────────────
            msg_box = QMessageBox(self)
            msg_box.setIcon(QMessageBox.Warning)
            msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
            msg_box.setWindowTitle("Duplicate Titles Detected")
            msg_box.setText("Duplicate titles detected in results tab. Please ensure all titles are unique.")
            msg_box.setDetailedText(message)
            msg_box.setStandardButtons(QMessageBox.Ok)
            msg_box.exec()
            return

        # ── Gather SE info ─────────────────────────────────────────
        se_shortname = self.ui.seComboBox.currentText()
        se_name, se_position, se_mobile, se_email = self._get_and_disp_se_info(se_shortname)

        # ── Build ReportData dataclass ─────────────────────────────
        data = ReportData(
            se=SEData(
                se_short=se_shortname or "",
                name=se_name or "",
                position=se_position or "",
                mobile=se_mobile or "",
                email=se_email or "",
            ),
            company=CompanyData(
                fullname=self.ui.compFullNameLine.text().upper(),
                shortname=self.ui.compShortNameLine.text().upper(),
                industry=self.ui.compIndustryCombo.currentText(),
            ),
            application=ApplicationData(
                app_full=self.ui.appTextEdit.toPlainText(),
                add_req=self.ui.addReqTextEdit.toPlainText(),
                app_title=self.ui.appTitleLineEdit.text(),
                app_product=self.ui.appProductLineEdit.text(),
                tools=[self.ui.toolsList.item(i).text()
                       for i in range(self.ui.toolsList.count())],
                date=date.today().strftime("%d/%m/%Y")
            ),
            iv_model=IVModelData(
                iv_type=self.ui.modelTypeComboBox.currentText(),
                iv_gen=self.ui.ivGenComboBox.currentText(),
                iv_model=self.ui.modelComboBox.currentText(),
                iv_attachment=self.ui.attachmentComboBox.currentText(),
                iv_polarizer=self.ui.polarizerComboBox.currentText(),
                iv_attach_disp_names=self.get_attachment_names(),
                iv_parts=[part for part in self.read_saved_parts_from_preview_table()]
            ),

            mounting=MountingData(
                orientation=self.ui.ivOrientationRadioGroup.checkedButton().text(),
                distance_surface=self.ui.toSurfaceSpinBox.value(),
                bg_color=self.ui.bgColorLineEdit.text(),
                image_path=self._mounting_image_path,
                zoom=self.ui.zoomComboBox.currentText()
            ),
            results=self.get_image_entries(),
            summary=SummaryData(
                verdict=self.ui.verdictLineEdit.text(),
                limitation=list(filter(lambda x: x.strip(), [self.ui.limitation1LineEdit.text(),
                                                             self.ui.limitation2LineEdit.text(),
                                                             self.ui.limitation3LineEdit.text(),
                                                             self.ui.limitation4LineEdit.text(),
                                                             self.ui.limitation5LineEdit.text()]))
            ),
        )

        self.submit_data(data)

    def _populate_iv_models(self):
        """
        Clear and repopulate the IV model dropdown.

        Called when the IV generation or model type selection changes.
        Updates the globally accessible ``parts_func.csv_path`` via
        ``_get_parts_csv_path_by_gen_type()``, then reads the sensor head
        part numbers from the catalogue via ``parts_func.get_head_list()``.
        """
        self.ui.modelComboBox.clear()
        self._get_parts_csv_path_by_gen_type()
        self.ui.modelComboBox.addItems(parts_func.get_head_list())

    def _populate_attachments_polarizer(self):
        """
        Clear and repopulate the attachment and polarizer dropdowns.

        Called when the IV generation or model type changes, and when the
        Attachment checkbox is checked. Reads the attachment list from
        the catalogue (excluding polarizer items), and conditionally adds
        the "External Lighting Polarizer" option to the polarizer dropdown
        if the catalogue includes external-lighting entries.
        """
        self.ui.attachmentComboBox.clear()
        self._get_parts_csv_path_by_gen_type()
        attachment_list = list(dict.fromkeys(parts_func.get_all_attachment_list()))
        attachment_not_polari_list = [a for a in attachment_list if "polari" not in a.lower()]
        self.ui.attachmentComboBox.addItems(attachment_not_polari_list)

        self.ui.polarizerComboBox.clear()
        self.ui.polarizerComboBox.addItem("Sensor Head Polarizer")
        print([a.lower() for a in attachment_list])
        if any("external" in item for item in [a.lower() for a in attachment_list]):
            self.ui.polarizerComboBox.addItem("External Lighting Polarizer")

    def _get_parts_csv_path_by_gen_type(self):
        """
        Find and set the parts catalogue CSV path for the current
        IV generation and model type selection.

        Scans the ``parts/`` folder for a file whose name contains both
        the current generation (e.g. ``"iv4"``) and the current type
        (e.g. ``"compact"``). Sets:

        - ``self.parts_csv_path`` on ``MainWindow``

        - ``parts_func.csv_path`` (module-level global used by all
          ``parts_func`` functions)

        Raises:
            KeyError: If no matching CSV file is found in the ``parts/``
                folder, which would indicate a mismatch between the
                dropdown options and the available catalogue files.
        """
        self.parts_csv_path = None
        iv_gen = self.ui.ivGenComboBox.currentText().lower()
        iv_type = self.ui.modelTypeComboBox.currentText().replace(" Type", "").lower()
        parts_folder_files = os.listdir(resource_path("parts"))
        for file in parts_folder_files:
            gen_match = iv_gen in file
            type_match = iv_type in file
            if gen_match and type_match:
                self.parts_csv_path = resource_path(rf"parts\{file}")
                parts_func.csv_path = resource_path(rf"parts\{file}")
                break
        if self.parts_csv_path is None:
            raise KeyError("Wrong FileName / Wrong values of iv_gen or iv_type")

    def _add_tool_list(self):
        new_item = self.ui.toolsCombo.currentText()
        existing_items = [self.ui.toolsList.item(i).text()
                          for i in range(self.ui.toolsList.count())]
        if new_item not in existing_items and new_item:
            self.ui.toolsList.addItem(new_item)

    def _del_tool_list(self):
        self.ui.toolsList.takeItem(self.ui.toolsList.currentRow())

    def _action_reset(self):
        """
        Clear all form inputs after user confirmation.

        Shows a warning dialog asking the user to confirm that all data
        will be lost (it cannot be recovered). If confirmed, calls
        ``clear_all_tabs_input()`` and shows a status bar message.
        """
        msg_box = QMessageBox()
        msg_box.setWindowIcon(QIcon(resource_path("logo.ico")))
        msg_box.setWindowTitle("Reset All Inputs")
        msg_box.setText("Are you sure you want to clear all entries?\nLost data will not be recoverable.")
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel)
        msg_box.setIcon(QMessageBox.Icon.Question)  # Adds the question icon inside the dialog

        response = msg_box.exec()

        # Process the response enum
        if response == QMessageBox.StandardButton.Ok:
            self.clear_all_tabs_input()
            self.ui.statusBar.showMessage("Application Reset", timeout=5000)
        else:
            return

    def clear_all_tabs_input(self):
        """
        Reset every input widget across all tabs to its empty/default state.

        Iterates over all tabs and finds every child widget of a known
        input type (``QLineEdit``, ``QPlainTextEdit``, ``QListWidget``,
        ``QComboBox``, ``QSpinBox``, ``QStackedWidget``, ``QCheckBox``,
        ``DropLabel``). A small set of widgets listed in ``except_widget``
        (currently the IV Gen and Model Type dropdowns) are skipped to
        preserve sensible defaults.

        After clearing, calls ``_set_defaults()`` to restore initial values.
        """
        except_widget = [self.ui.ivGenComboBox, self.ui.modelTypeComboBox]
        tab_widget = self.ui.testReportTabWidget
        for tab in range(tab_widget.count()):
            page_widget = tab_widget.widget(tab)
            for field_type in [DropLabel, QPlainTextEdit, QListWidget,
                               QComboBox, QSpinBox, QStackedWidget,
                               QLineEdit, QCheckBox]:
                for input_field in page_widget.findChildren(field_type):
                    if input_field in except_widget:  # Skip the excepted widget
                        continue
                    if isinstance(input_field, QLineEdit):
                        input_field.clear()
                    elif isinstance(input_field, QPlainTextEdit):
                        input_field.clear()
                    elif isinstance(input_field, QListWidget):
                        input_field.clear()
                    elif isinstance(input_field, QComboBox):
                        input_field.setCurrentIndex(-1)
                    elif isinstance(input_field, QSpinBox):
                        input_field.setValue(input_field.minimum())
                    elif isinstance(input_field, QCheckBox):
                        input_field.setChecked(False)
                    elif isinstance(input_field, QStackedWidget):
                        for i in range(input_field.count() - 1, -1, -1):
                            widget = input_field.widget(i)
                            input_field.removeWidget(widget)
                            widget.deleteLater()

        self._set_defaults()

    # Mounting Image
    def _apply_mounting_pixmap(self):
        """Scale the stored original pixmap to the label's current size."""
        if self._original_mounting_pixmap is None or self._original_mounting_pixmap.isNull():
            return
        self.ui.mountingImagePreview.setPixmap(
            self._original_mounting_pixmap.scaled(
                self.ui.mountingImagePreview.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
        )

    def resizeEvent(self, event):
        """Re-scale the pixmap whenever the widget (and thus the label) resizes."""
        super().resizeEvent(event)
        if self._mounting_image_path:
            self._apply_mounting_pixmap()

    def _attach_mounting_image(self, path: str = None):
        if path is None:
            path, _ = QFileDialog.getOpenFileName(
                self, "Select Image", "",
                "Images (*.png *.jpg *.jpeg *.bmp)"
            )
        if not path:
            return

        self._mounting_image_path = path
        self.ui.mountingImagePathLabel.setText(Path(path).name)

        pixmap = QPixmap(path)
        if not pixmap.isNull():
            self._original_mounting_pixmap = pixmap  # ← save original (was wrongly set to None)
            self._apply_mounting_pixmap()  # ← use helper instead of inline scaled()

        self.ui.mountingImagePreview.setStyleSheet(
            '''
            border: 0px;
            '''
        )

    def _remove_mounting_image(self):
        self._mounting_image_path = ""
        self.ui.mountingImagePathLabel.setText("No Image Attached")
        self.ui.mountingImagePreview.setText("Drag & Drop Image Here")
        self.ui.mountingImagePreview.setStyleSheet(
            '''
            border: 2px dashed #636363;
            border-radius: 8px;
            '''
        )

    # Image Panel
    def _on_image_add(self) -> ImagePage:
        page = ImagePage(parent=self)
        self.ui.resultsImageContainer.addWidget(page)
        self.ui.resultsImageContainer.setCurrentWidget(page)
        self._update_image_counter()
        return page

    def _on_image_remove(self):
        if self.ui.resultsImageContainer.count() == 0:
            return
        current = self.ui.resultsImageContainer.currentWidget()
        self.ui.resultsImageContainer.removeWidget(current)
        current.deleteLater()
        self._update_image_counter()

    def _on_image_move_up(self):
        stack = self.ui.resultsImageContainer
        current_index = stack.currentIndex()
        if current_index <= 0:  # already at top
            return

        widget = stack.currentWidget()
        stack.removeWidget(widget)
        stack.insertWidget(current_index - 1, widget)
        stack.setCurrentWidget(widget)  # keep focus on the moved page
        self._update_image_counter()

    def _on_image_move_down(self):
        stack = self.ui.resultsImageContainer
        current_index = stack.currentIndex()
        if current_index >= stack.count() - 1:  # already at bottom
            return

        widget = stack.currentWidget()
        stack.removeWidget(widget)
        stack.insertWidget(current_index + 1, widget)
        stack.setCurrentWidget(widget)
        self._update_image_counter()

    def _on_image_previous(self):
        current = self.ui.resultsImageContainer.currentIndex()
        if current > 0:
            self.ui.resultsImageContainer.setCurrentIndex(current - 1)
            self._update_image_counter()

    def _on_image_next(self):
        current = self.ui.resultsImageContainer.currentIndex()
        if current < self.ui.resultsImageContainer.count() - 1:
            self.ui.resultsImageContainer.setCurrentIndex(current + 1)
            self._update_image_counter()

    def _update_image_counter(self):
        total = self.ui.resultsImageContainer.count()
        current = self.ui.resultsImageContainer.currentIndex() + 1 if total > 0 else 0
        self.ui.imageEntryTrackerLabel.setText(f"Entry {current} of {total}")

        self.ui.imagePanelPreviousPush.setEnabled(current > 1)
        self.ui.imagePanelNextPush.setEnabled(current < total)

        self.ui.imagePanelMoveUp.setEnabled(current > 1)
        self.ui.imagePanelMoveDown.setEnabled(current < total)

    def get_image_entries(self) -> list[ImageEntryData]:
        """
        Collect ``ImageEntryData`` from every page in the Results tab.

        Returns:
            list[ImageEntryData]: One entry per page, in display order
                (top of stack = index 0).
        """
        return [
            self.ui.resultsImageContainer.widget(i).get_data()
            for i in range(self.ui.resultsImageContainer.count())
        ]

    @staticmethod
    def get_unique_output_path(folder_path: str, filename: str) -> str:
        """
        Return a unique file path by appending a counter if the file
        already exists.

        Avoids overwriting existing reports by producing filenames like:
        ``"JASON IV4_280125_KEYENCE_Detect Wire Trimming_electronics.pptx"``
        ``"JASON IV4_280125_KEYENCE_Detect Wire Trimming_electronics (1).pptx"``
        ``"JASON IV4_280125_KEYENCE_Detect Wire Trimming_electronics (2).pptx"``

        Args:
            folder_path (str): The target directory.
            filename (str): The desired filename including extension.

        Returns:
            str: The full absolute path to a filename that does not yet exist.
        """
        base, ext = os.path.splitext(filename)
        output_path = os.path.join(folder_path, filename)

        counter = 1
        while os.path.exists(output_path):
            output_path = os.path.join(folder_path, f"{base} ({counter}){ext}")
            counter += 1

        return output_path

    @staticmethod
    def strip_invalid_windows_filename_chars(file: str) -> str:
        """
        Remove characters not permitted in Windows filenames.

        Strips the characters: ``/ \\ : * ? " < > |``

        Used to sanitise company short names and application titles before
        incorporating them into the output filename.

        Args:
            file (str): Raw string to sanitise.

        Returns:
            str: The sanitised string safe for use as part of a filename.
        """
        # characters not allowed
        invalid_chars = r'[/\:*?"<>|]'
        return re.sub(invalid_chars, '', file)

    def _on_preview(self):
        """
        (STUB: To be implemented in the future)
        """
        all_parts, camera_models, attachments = self.get_selected_parts_info()

        # 1. All selected display names + quantities
        for p in all_parts:
            print(f"{p['display_name']}  x{p['quantity']}")

        # 2. Camera model display names (CA / MA suffix)
        print("Camera Models:", camera_models)

        # 3. Attachment display names
        print("Attachments:", attachments)

    def submit_data(self, data, preview=False):
        """
        Execute the full PowerPoint report generation pipeline.

        Called by ``collect_data()`` after both validation checks pass.
        Prompts the user to choose an output folder, then runs the
        following steps:

        **Step 1 — Template selection:**
        The template filename is constructed from
        ``iv_gen`` + ``iv_type`` + ``orientation``
        (e.g. ``iv4_compact_vertical.pptx``).

        **Step 2 — Text replacement:**
        ``pptx_func.replace_text_in_pptx(data, prs_path)`` populates
        all tokens in the template and saves to ``TEMP_PATH``.

        **Step 3 — Shape & image modifications (loaded from TEMP_PATH):**

        - ``delete_shapes_by_index()`` — reveals selected parts on the catalogue slide.

        - ``add_tool_description_layouts()`` — inserts tool intro slides.

        - ``add_mounting_image()`` — places the mounting photo.

        - ``add_testing_images()`` — inserts one result slide per entry.

        - ``remove_extra_slides()`` — removes FOV/Mounting slides if distance or image was not provided.

        **Step 4 — Save to TEMP_PATH.**

        **Step 5 — Metadata injection:**
        ``customXML_data.inject_custom_xml(data, TEMP_PATH, output_path)``
        embeds all ``ReportData`` as hidden JSON inside the final .pptx.

        The temp file is always deleted in the ``finally`` block regardless
        of whether generation succeeds or fails.

        Args:
            data (ReportData): Fully populated dataclass from
                ``collect_data()``.
            preview (bool): Reserved for a planned preview feature.
                If ``True``, saves to TEMP_PATH and opens without injecting
                metadata or moving to the output folder. Currently the
                Preview button only prints to the console.
        """
        # ── Build standardised filename ────────────────────────
        industry_map = {
            "Automotive": "automotive",
            "Electrical Appliance": "elecApp",
            "Food & Packing": "food",
            "Medical": "medical",
            "Plastic": "plastic",
            "Rubber": "rubber",
            "Semicon": "semicon",
            "Electronics": "electronics",
            "Other": "other",
        }
        company_industry = industry_map.get(data.company.industry, "other")

        # Sets file name

        filename = (f"{self.ui.seComboBox.currentText().upper()} "
                    f"{data.iv_model.iv_gen.upper()}_{date.today().strftime("%d%m%y")}_"
                    f"{(self.strip_invalid_windows_filename_chars(data.company.shortname)).upper()}_"
                    f"{self.strip_invalid_windows_filename_chars(data.application.app_title)}_"
                    f"{company_industry}.pptx").replace('\n', '').replace('\r', '').replace('\t', '')

        # ── User selects folder only ───────────────────────────
        folder_path = QFileDialog.getExistingDirectory(
            parent=self,
            caption="Select Output Folder",
            dir=""
        )

        # Finding Template
        iv_gen = data.iv_model.iv_gen.lower()
        iv_type = data.iv_model.iv_type.lower().replace(" type", "")
        orientation = data.mounting.orientation.lower()
        prs_path = resource_path(f"pptx templates/{iv_gen}_{iv_type}_{orientation}.pptx")
        print(prs_path)
        if folder_path:
            output_path = self.get_unique_output_path(folder_path, filename)
            print(f"Starting test report generation protocol:\n{data.results}\n{data.summary} ")
            temp_dir = tempfile.gettempdir()
            fixed_temp_path = os.path.join(temp_dir, f"temp_IV Test Report.pptx")
            try:
                # Step 1: Text replacement
                pptx_func.replace_text_in_pptx(data, prs_path)

                # Step 2: Load temp file
                prs = Presentation(fixed_temp_path)

                # Step 3: pptx shapes & image replacements
                pptx_func.delete_shapes_by_index(prs, data.iv_model.iv_parts)
                pptx_func.add_tool_description_layouts(prs, data.application.tools)
                pptx_func.add_mounting_image(prs, data.mounting.image_path)
                pptx_func.add_testing_images(prs, data.results)
                pptx_func.remove_extra_slides(prs, data.mounting.distance_surface, data.mounting.image_path)

                if preview:
                    prs.save(fixed_temp_path)
                    os.startfile(fixed_temp_path)

                else:
                    # Step 4: Save
                    prs.save(fixed_temp_path)
                    print("powerpoint done")
                    #Step 5: Inject custom xml save file
                    customXML_data.inject_custom_xml(data, fixed_temp_path, output_path)
                    os.startfile(output_path)

            finally:
                if os.path.exists(fixed_temp_path):
                    os.remove(fixed_temp_path)
        else:
            print("Save cancelled by user")

    def load_pptx_json(self):
        """
        Load a previously generated report back into the form.

        Opens a file dialog accepting both ``.pptx`` and ``.json`` files:

        - ``.pptx``: Calls ``customXML_data.extract_custom_xml()`` to recover the embedded ``ReportData``.

        - ``.json``: Calls ``data_load.load_json()`` to load directly.

        If a valid ``ReportData`` object is obtained, calls
        ``fill_data_from_load()`` to populate all form fields.
        """
        data = None
        prs = None
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select a .pptx or .json save file",  # Dialog title
            "",  # Starting directory (empty = last used)
            "Supported Files (*.pptx *.json);;"  # Filter: both types together
            "PowerPoint Files (*.pptx);;"  # Filter: pptx only
            "JSON Files (*.json)"  # Filter: json only
        )

        if file_path:
            if file_path.endswith(".pptx"):
                data = customXML_data.extract_custom_xml(file_path)
                prs = Presentation(file_path)
            elif file_path.endswith(".json"):
                data = data_load.load_json(file_path)
        else:
            print("no file selected")

        if isinstance(data, ReportData):
            self.fill_data_from_load(data, prs)
        else:
            print("Not ReportData instance. Exiting load sequence")

    def fill_data_from_load(self, data: ReportData, prs=None):
        """
        Populate all form tabs from a loaded ``ReportData`` object.

        Always calls ``clear_all_tabs_input()`` first to ensure a clean
        state. Then fills tabs in this order:

        **Basic Info:** SE dropdown, report title, company name / short
        name / industry.

        **Application:** Application description, additional requirements,
        product, tools list (only tools that exist in the Add Tools
        dropdown are restored).

        **IV Model & Parts:** IV generation, model type (index 0 =
        Compact, 1 = Integrated), model dropdown, attachment checkbox
        and dropdown, polarizer checkbox and dropdown. Parts are written
        directly into the preview table if ``iv_parts`` is a list of
        dicts (advanced mode).

        **Mounting:** Orientation radio, distance spinbox, zoom, background
        colour, mounting image. If the original image path no longer exists,
        attempts to extract the image from the ``Presentation`` object's
        Mounting slide.

        **Results:** Creates one ``ImagePage`` per entry in
        ``data.results`` via ``_on_image_add()``, then calls
        ``page.set_data()`` on each.

        **Summary:** Verdict and up to 5 limitation fields.

        Args:
            data (ReportData): The ``ReportData`` object to restore.
            prs (pptx.Presentation | None): A loaded python-pptx
                ``Presentation`` object. Pass this when loading from a
                ``.pptx`` file so that result and mounting images can be
                extracted if their original paths no longer exist.
                Pass ``None`` when loading from a ``.json`` file.
        """
        self.clear_all_tabs_input()

        #Basic Info Tab
        self.ui.seComboBox.setCurrentIndex(
            self.ui.seComboBox.findText(data.se.se_short)
        )
        self.ui.appTitleLineEdit.setText(data.application.app_title)
        self.ui.compFullNameLine.setText(data.company.fullname)
        self.ui.compShortNameLine.setText(data.company.shortname)
        self.ui.compIndustryCombo.setCurrentIndex(
            self.ui.compIndustryCombo.findText(data.company.industry)
        )

        #Application
        self.ui.appTextEdit.setPlainText(data.application.app_full)
        self.ui.addReqTextEdit.setPlainText(data.application.add_req)
        self.ui.appProductLineEdit.setText(data.application.app_product)
        tools_list = data.application.tools
        for tool in tools_list:
            index = self.ui.toolsCombo.findText(tool)
            if index != -1:
                self.ui.toolsList.addItem(self.ui.toolsCombo.itemText(index))

        #IV Model & Parts
        self.ui.ivGenComboBox.setCurrentIndex(
            self.ui.ivGenComboBox.findText(data.iv_model.iv_gen)
        )
        if "integrated" in data.iv_model.iv_type.lower():
            self.ui.modelTypeComboBox.setCurrentIndex(1)
        else:
            self.ui.modelTypeComboBox.setCurrentIndex(0)

        self.ui.modelComboBox.setCurrentIndex(
            self.ui.modelComboBox.findText(data.iv_model.iv_model)
        )
        self._get_parts_csv_path_by_gen_type()
        if data.iv_model.iv_attachment:
            self.ui.attachmentCheckBox.setChecked(True)
            self.ui.attachmentComboBox.setCurrentIndex(
                self.ui.attachmentComboBox.findText(data.iv_model.iv_attachment[0]
                                                    if isinstance(data.iv_model.iv_attachment, list)
                                                    else data.iv_model.iv_attachment)
            )
        else: self.ui.attachmentCheckBox.setChecked(False)

        if data.iv_model.iv_polarizer:
            self.ui.polarizerCheckBox.setChecked(True)
            self.ui.polarizerComboBox.setCurrentIndex(
                self.ui.polarizerComboBox.findText(data.iv_model.iv_polarizer)
            )
        else:
            self.ui.polarizerCheckBox.setChecked(False)
        parts_table = self.ui.partsListPreviewTable
        iv_parts= data.iv_model.iv_parts

        parts_table.setRowCount(len(iv_parts))

        if isinstance(iv_parts, list) and all(isinstance(part, dict) for part in iv_parts):
            parts_table.clearContents()
            for row, part in enumerate(iv_parts):
                parts_table.setItem(row, 0, QTableWidgetItem(part["number"]))
                parts_table.setItem(row, 1, QTableWidgetItem(part["description"]))
                parts_table.setItem(row, 2, QTableWidgetItem(str(part["quantity"])))

        # Mounting Tab
        if "hori" in data.mounting.orientation.lower():
            self.ui.ivHorizontalRadio.setChecked(True)
        else:
            self.ui.ivVerticalRadio.setChecked(True)

        self.ui.toSurfaceSpinBox.setValue(data.mounting.distance_surface)
        self.ui.zoomComboBox.setCurrentIndex(self.ui.zoomComboBox.findText(data.mounting.zoom))
        self.ui.bgColorLineEdit.setText(data.mounting.bg_color)
        if Path(data.mounting.image_path).is_file():
            self._attach_mounting_image(data.mounting.image_path)
        else:
            for i, slide in enumerate(prs.slides):
                if slide.slide_layout.name == "Mounting":
                    for i, shape in enumerate(slide.shapes):
                        if shape.placeholder_format.type == PP_PLACEHOLDER_TYPE.BITMAP or shape.placeholder_format.type == PP_PLACEHOLDER_TYPE.PICTURE:
                            image = shape.image
                            image_bytes = image.blob
                            ext = image.ext  # e.g. 'png', 'jpeg'

                            output_path = os.path.join(resource_path(r"extracted_images"),
                                                       f"Extracted: Mounting_{datetime.now().strftime("%Y%m%d_%H%M%S")}.{ext}")
                            with open(output_path, "wb") as f:
                                f.write(image_bytes)
                            print(f"Saved: {output_path}")
                            self._attach_mounting_image(output_path)

                            break

                        else:
                            print("Mounting image cannot be found nor extracted.")



        # Results Tab
        for image_entry in data.results:
            #calls the function that add pages, then take the returned page identifier.
            page = self._on_image_add()
            if prs:
                page.set_data(image_entry, prs)
            else:
                page.set_data(image_entry)

        # Summary Tab
        self.ui.verdictLineEdit.setText(data.summary.verdict)
        idx = 1
        for limit in data.summary.limitation:
            line = getattr(self.ui, f"limitation{idx}LineEdit")
            line.setText(limit)
            idx += 1
            print(f"{line} replaced with {limit}")

    @staticmethod
    def on_about_to_quit():
        folder_path = Path(resource_path("extracted_images"))
        for item in folder_path.iterdir():
            if item.is_file():
                item.unlink()

    @staticmethod
    def check_number_of_extracted_images(directory, max_img: int):
        """
        STUB
        This function is currently incomplete and not called anywhere.
        Originally intended to validate the number of images extracted from
        a .pptx before database upload. Left as a placeholder for future use.
        :param directory:
        :param max_img:
        :return:
        """
        if isinstance(directory, str):
            directory_path = resource_path(Path(directory))
        else:
            directory_path = resource_path(directory)
        file_count = sum(1 for item in directory_path.iterdir() if item.is_file())
        if file_count > max_img:
            return


app = QApplication(sys.argv)
app.aboutToQuit.connect(MainWindow.on_about_to_quit)
window = MainWindow()
app.setFont(window.font())
window.show()
sys.exit(app.exec())
