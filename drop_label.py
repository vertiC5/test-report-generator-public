from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt, QEvent, Signal
from PySide6.QtGui import QPixmap

class DropLabel(QLabel):
    """
    A QLabel subclass that accepts file drag-and-drop.

    Provides a drop target for image files (or other specified types).
    When a valid file is dropped, the ``file_dropped`` signal is emitted
    with the local file path as a string. Visual feedback (a hover style)
    is shown while a valid file is being dragged over the label.

    This widget is used in 3 places:
    - The Mounting tab image preview area.
    - Each ImagePage in the Results tab.
    - The "Attach .pptx" field in DatabaseCommitDialog.

    Signals:
        file_dropped (str): Emitted when a valid file is successfully
        dropped. The argument is the absolute local file path.

    Args:
        parent (QWidget, optional): Parent widget.
        accepted_extensions (list[str], optional): List of file extensions
            to accept,e.g. `['.png', '.jpg', '.jpeg']`. If ``None``,
            defaults to common image formats. The ``.pptx``-only
            dialog passes ``['.pptx']``.

    Example:
        >>> label = DropLabel(accepted_extensions=['.png', '.jpg'])
        >>> label.file_dropped.connect(my_handler)
    """

    file_dropped = Signal(str)  # Emits the dropped file path

    # Default and hover styles
    _STYLE_DEFAULT = """
        QLabel {
            border: 2px dashed #636363;
            border-radius: 8px;
        }
    """
    _STYLE_HOVER = """
        QLabel {
            border: 2px dashed #636363;
            border-radius: 8px;
            background-color: ##9c9c9c;
        }
    """

    def __init__(self, parent=None, accepted_extensions: list[str] = None):
        """
        Args:
            accepted_extensions: List of accepted file extensions e.g. ['.png', '.jpg']
                                  If None, all files are accepted.
            parent: Parent widget.
        """
        super().__init__(parent)
        self.accepted_extensions = (
            [ext.lower() for ext in accepted_extensions]
            if accepted_extensions
            else ['.png', '.jpg', '.jpeg', '.bmp', ".webp", ".tiff", ".tif"]
        )
        self.setAcceptDrops(True)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet(self._STYLE_DEFAULT)

    # ── Drag & Drop Events ──────────────────────────────────────
    def clear(self):
        self.setStyleSheet(self._STYLE_DEFAULT)
        self.setText("Drag & Drop Image Here")

    def dragEnterEvent(self, event):
        if self._is_valid_drop(event):
            event.acceptProposedAction()
            self.setStyleSheet(self._STYLE_HOVER)
        else:
            event.ignore()

    def dragMoveEvent(self, event):
        if self._is_valid_drop(event):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self, event):
        self.setStyleSheet(self._STYLE_DEFAULT)

    def dropEvent(self, event):
        if self._is_valid_drop(event):
            event.acceptProposedAction()
            self.setStyleSheet(self._STYLE_DEFAULT)
            path = event.mimeData().urls()[0].toLocalFile()
            self.file_dropped.emit(path)
        else:
            event.ignore()

    # ── Helpers ─────────────────────────────────────────────────

    def _is_valid_drop(self, event) -> bool:
        """
        Check whether the dragged content is an accepted file type.

        Args:
            event: A Qt drag event (QDragEnterEvent or QDragMoveEvent).

        Returns:
            bool: ``True`` if the event carries at least one URL whose
                extension matches ``self.accepted_extensions``
                (case-insensitive). ``False`` otherwise.
        """
        if not event.mimeData().hasUrls():
            return False
        if self.accepted_extensions is None:
            return True
        path = event.mimeData().urls()[0].toLocalFile()
        return any(path.lower().endswith(ext) for ext in self.accepted_extensions)