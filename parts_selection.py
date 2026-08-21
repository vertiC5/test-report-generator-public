import sys
import csv
from PySide6.QtWidgets import (
    QApplication, QDialog, QSpinBox,
    QAbstractItemView, QHeaderView, QTreeWidgetItem, QTableWidgetItem
)
from PySide6.QtCore import Qt
from ui_py.parts_dialog_ui import Ui_advPartsSelectionDialog


# ── CSV Loader ────────────────────────────────────────────────────────────────

def load_parts_from_csv(filepath: str) -> dict:
    """
    Parse a parts catalogue CSV file into three lookup structures.

    This function is called once each time the user changes the IV model
    or model type, loading the appropriate catalogue file (e.g.
    ``iv4_compact_parts.csv``). The returned structures are stored on
    ``MainWindow`` and passed to ``PartsSelectionDialog``.

    Expected CSV columns: ``Part Number``, ``Category``, ``Description``,
    ``Display Name``, ``Index``.

    Args:
        filepath (str): Absolute path to the parts catalogue CSV file.

    Returns:
        tuple[dict, dict, dict]: A three-element tuple:

        - **parts_by_group** (`dict[str, list[dict]]`):
          Parts grouped by their Category. Each list entry is a dict
          with ``"number"`` and ``"description"`` keys. Used to build
          the tree in ``PartsSelectionDialog``.

        - **parts_by_number** (`dict[str, dict]`):
          Flat lookup from part number to a full dict containing
          ``"number"``, ``"description"``, ``"category"``, and
          ``"display_name"``. Used throughout the application wherever
          a description or display name must be retrieved from a part
          number.

        - **parts_order_index** (`dict[str, int]`):
          Maps each part number to its row index in the CSV (0-based).
          Used to sort the parts list and table in the same order as
          the catalogue CSV, regardless of the order parts were selected.
    """

    parts_by_group: dict[str, list[dict]] = {}
    parts_by_number: dict[str, dict] = {}
    order_index: dict[str, int] = {}

    order = 0
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            group = row["Category"].strip()
            part_number = row["Part Number"].strip()
            description = row["Description"].strip()
            display_name = row["Display Name"].strip()

            part = {"number": part_number,
                    "description": description,
                    "category": group,
                    "display_name": display_name}

            parts_by_group.setdefault(group, []).append(
                {"number": part_number, "description": description}
            )

            # persistent lookup
            parts_by_number[part_number] = part

            # global order (the “tree order”)
            if part_number not in order_index:
                order_index[part_number] = order
                order += 1

    return parts_by_group, parts_by_number, order_index

# ── Dialog ────────────────────────────────────────────────────────────────────

class PartsSelectionDialog(QDialog):
    """
        Advanced parts selection dialog.

        Presents a two-panel interface:
            - **Left panel (tree)**: All available parts from the catalogue, grouped by category. Already-selected parts are hidden.A search bar filters the tree in real time.
            - **Right panel (table)**: Currently selected parts with editable
              quantities (via QSpinBox). Rows maintain the same order as the
              catalogue CSV.

        Parts can be moved between panels by double-clicking or using the
        Add/Remove buttons. The dialog is pre-populated via
        ``set_selected_parts()`` when the user opens it from an existing
        parts list.

        Args:
            parts_by_group (dict): Grouped parts data from
                ``load_parts_from_csv()``.
            parts_by_number (dict): Flat part number → metadata lookup from
                ``load_parts_from_csv()``.
            order_index (dict): Part number → CSV row index from
                ``load_parts_from_csv()``.
            parent (QWidget, optional): Parent widget.
    """
    def __init__(self, parts_by_group: dict, parts_by_number: dict, order_index: dict, parent=None):
        super().__init__(parent)
        self.ui = Ui_advPartsSelectionDialog()
        self.ui.setupUi(self)

        self.parts_by_group = parts_by_group
        self.parts_by_number = parts_by_number
        self.order_index = order_index

        self._setup_widgets()
        self._populate_available_tree()
        self._connect_signals()

    # ── Widget Configuration ──────────────────────────────────────────────────

    def _setup_widgets(self):
        """
        Configure the tree and table widget properties.

        Sets selection modes, header resize behaviour, alternating row
        colours, and other display options for both the available-parts
        tree and the selected-parts table.
        """
        # Available parts tree
        self.ui.treeWidget.setIndentation(10)
        self.ui.treeWidget.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.ui.treeWidget.setAlternatingRowColors(True)
        self.ui.treeWidget.setRootIsDecorated(True)
        self.ui.treeWidget.header().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.ui.treeWidget.header().setSectionResizeMode(1, QHeaderView.Stretch)

        # Selected parts table
        self.ui.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.tableWidget.setAlternatingRowColors(True)
        self.ui.tableWidget.verticalHeader().setVisible(False)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)

    # ── Signal Connections ────────────────────────────────────────────────────

    def _connect_signals(self):
        """
        Connect all widget signals to their handler slots.
        """
        self.ui.addPush.clicked.connect(self._add_parts)
        self.ui.removePush.clicked.connect(self._remove_parts)

        self.ui.treeWidget.itemDoubleClicked.connect(
            lambda item, col: self._add_parts()
        )
        self.ui.tableWidget.itemDoubleClicked.connect(
            lambda item: self._remove_parts()
        )

        self.ui.filterLineEdit.textChanged.connect(self._populate_available_tree)

        self.ui.buttonBox.accepted.connect(self.accept)
        self.ui.buttonBox.rejected.connect(self.reject)

    # ── Tree Population ───────────────────────────────────────────────────────

    def _populate_available_tree(self, filter_text: str = ""):
        """
        Rebuild the available-parts tree, excluding already-selected parts.

        Clears the tree and re-populates it from ``self.parts_by_group``.
        Parts that are already in the selected table are excluded.
        If ``filter_text`` is non-empty, only parts whose number or
        description contain the filter string (case-insensitive) are shown.
        Category header items are only shown if they have at least one
        visible child.

        Args:
            filter_text (str): Optional search string. Connected to the
                filter QLineEdit's ``textChanged`` signal.
        """
        self.ui.treeWidget.clear()
        filter_text = filter_text.lower().strip()

        for group_name, parts in self.parts_by_group.items():
            group_item = QTreeWidgetItem([group_name])
            group_item.setFlags(Qt.ItemIsEnabled)

            font = group_item.font(0)
            font.setBold(True)
            group_item.setFont(0, font)

            has_visible_children = False

            for part in parts:
                if self._is_already_selected(part["number"]):
                    continue

                if filter_text:
                    if (filter_text not in part["number"].lower()
                            and filter_text not in part["description"].lower()):
                        continue

                part_item = QTreeWidgetItem([part["number"], part["description"]])
                part_item.setData(0, Qt.UserRole, part)
                group_item.addChild(part_item)
                has_visible_children = True

            if has_visible_children:
                self.ui.treeWidget.addTopLevelItem(group_item)
                group_item.setExpanded(True)

    # ── Transfer Logic ────────────────────────────────────────────────────────

    def _add_parts(self):
        """
        Move all currently selected tree items to the selected-parts table.

        Iterates over the tree's selected items, skips group header items
        (which have no parent), and calls ``_add_to_selected_table()`` for
        each part item. After adding, refreshes the tree (to hide the
        newly selected parts) and updates the selected-parts counter label.
        """
        selected_items = self.ui.treeWidget.selectedItems()
        added_any = False

        for item in selected_items:
            if item.parent() is None:
                continue  # Skip group headers
            part = item.data(0, Qt.UserRole)
            self._add_to_selected_table(part)
            added_any = True

        if added_any:
            self._populate_available_tree(self.ui.filterLineEdit.text())
            self._update_count()

    def _add_to_selected_table(self, part: dict):
        """
        Insert a single part into the selected-parts table.

        Looks up the authoritative description from ``self.parts_by_number``
        (the CSV is the source of truth, not any passed-in description).
        Determines the correct row insertion position by comparing the
        part's ``order_index`` against the order indices of existing rows,
        so the table always reflects the CSV order.

        A ``QSpinBox`` (range 1–99) is placed in the Qty column.

        Args:
            part (dict): A part dict with at least a ``"number"`` key.
                Optionally ``"description"`` and ``"quantity"`` (defaults
                to 1 if missing).

        Note:
            If ``part["number"]`` is already in the table, this method
            returns immediately to prevent duplicates.
        """
        part_number = part["number"]

        if self._is_already_selected(part_number):
            return

        # Ensure we always have a description from CSV lookup (authoritative)
        if part_number in self.parts_by_number:
            description = self.parts_by_number[part_number]["description"]
        else:
            description = part.get("description", "")

        quantity = int(part.get("quantity", 1))

        # Decide insertion row based on parts_order_index
        new_order = self.order_index.get(part_number, 10 ** 12)  # unknowns go last

        insert_at = self.ui.tableWidget.rowCount()  # default append
        for row in range(self.ui.tableWidget.rowCount()):
            existing_pn = self.ui.tableWidget.item(row, 0).text()
            existing_order = self.order_index.get(existing_pn, 10 ** 12)
            if new_order < existing_order:
                insert_at = row
                break

        self.ui.tableWidget.insertRow(insert_at)
        self.ui.tableWidget.setItem(insert_at, 0, QTableWidgetItem(part_number))
        self.ui.tableWidget.setItem(insert_at, 1, QTableWidgetItem(description))

        spinbox = QSpinBox()
        spinbox.setRange(1, 99)
        spinbox.setValue(quantity)
        self.ui.tableWidget.setCellWidget(insert_at, 2, spinbox)

    def _remove_parts(self):
        """
        Remove all currently selected table rows and restore them to the tree.

        Rows are removed in descending index order to avoid index shifting
        during deletion. After removal, the tree is refreshed (to show the
        newly unselected parts again) and the counter label is updated.
        """
        selected_rows = sorted(
            set(item.row() for item in self.ui.tableWidget.selectedItems()),
            reverse=True
        )

        for row in selected_rows:
            self.ui.tableWidget.removeRow(row)

        self._populate_available_tree(self.ui.filterLineEdit.text())
        self._update_count()

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _is_already_selected(self, part_number: str) -> bool:
        """
        Check whether a part is already present in the selected-parts table.

        Args:
            part_number (str): The part number to check.

        Returns:
            bool: ``True`` if the part number exists in column 0 of any
                row in the selected table; ``False`` otherwise.
        """
        for row in range(self.ui.tableWidget.rowCount()):
            if self.ui.tableWidget.item(row, 0).text() == part_number:
                return True
        return False

    def _update_count(self):
        """
        Update the "Selected: N part(s)" label below the table.

        Called after any add or remove operation.
        """
        count = self.ui.tableWidget.rowCount()
        self.ui.numberOfPartsLabel.setText(f"Selected:  {count} part(s)")

    # ── Public API ────────────────────────────────────────────────────────────

    def get_selected_parts(self) -> list[dict]:
        """
        Return the current selected-parts list as a list of dicts.

        Reads all rows from the selected-parts table and returns them
        sorted by ``self.order_index`` (i.e. in catalogue CSV order).
        Descriptions are always taken from the CSV lookup, not from the
        table cells, to ensure data integrity.

        Returns:
            Each dict has keys:
                - ``"number"`` (str): Part number.
                - ``"description"`` (str): Description from the CSV.
                - ``"quantity"`` (int): Quantity from the QSpinBox.
        """
        result = []
        for row in range(self.ui.tableWidget.rowCount()):
            part_number = self.ui.tableWidget.item(row, 0).text()
            # prefer CSV lookup description
            description = self.parts_by_number.get(part_number, {}).get(
                "description",
                self.ui.tableWidget.item(row, 1).text()
            )

            spinbox = self.ui.tableWidget.cellWidget(row, 2)
            quantity = spinbox.value() if spinbox else 1

            result.append({"number": part_number, "description": description, "quantity": quantity})

        # enforce order
        result.sort(key=lambda p: self.order_index.get(p["number"], 10 ** 12))
        return result

    def set_selected_parts(self, selected_parts: list[dict]):
        """
        Pre-populate the selected-parts table from an existing parts list.

        Used when the dialog is opened from an existing selection (either
        from the preview table or from a loaded report). Clears the table
        first, then adds each part in catalogue CSV order.

        Args:
            selected_parts (list[dict]): A list of part dicts, each with
                at least a ``"number"`` key. ``"quantity"`` defaults to 1
                if not present. Descriptions are looked up from the CSV
                and are not read from the input dicts.
        """
        self.ui.tableWidget.setRowCount(0)

        # Sort incoming list by tree order
        selected_parts_sorted = sorted(
            selected_parts,
            key=lambda p: self.order_index.get(p["number"], 10 ** 12)
        )

        for p in selected_parts_sorted:
            # Use CSV as lookup for description; keep saved qty
            pn = p["number"]
            qty = int(p.get("quantity", 1))
            desc = self.parts_by_number.get(pn, {}).get("description", p.get("description", ""))

            self._add_to_selected_table({"number": pn, "description": desc, "quantity": qty})

        self._update_count()
        self._populate_available_tree(self.ui.filterLineEdit.text())



# ── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = QApplication(sys.argv)

    CSV_PATH = "parts/iv4_compact_parts.csv"  # ← Point this to your CSV file

    parts = load_parts_from_csv(CSV_PATH)
    dialog = PartsSelectionDialog(parts)

    if dialog.exec() == QDialog.Accepted:
        selected = dialog.get_selected_parts()
        print(f"\n{'='*65}")
        print(f"  {'Part Number':<15} {'Description':<40} {'Qty':>4}")
        print(f"{'='*65}")
        for part in selected:
            print(f"  {part['number']:<15} {part['description']:<40} {part['quantity']:>4}")
        print(f"{'='*65}")
        print(f"  Total parts selected: {len(selected)}")
    else:
        print("Dialog cancelled.")

    sys.exit(0)