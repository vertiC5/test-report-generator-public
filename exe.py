import sys
import os
def resource_path(relative_path):
    """
    Resolve a relative path to an absolute path that works in both
    development and PyInstaller-bundled (.exe) environments.

    When the application is run as a plain .py script, paths are
    resolved relative to the directory containing this file.
    When bundled with PyInstaller, files are extracted to a
    temporary directory stored in ``sys._MEIPASS``, so paths must
    be resolved relative to that directory instead.

    All file I/O in this application should use this function rather
    than constructing paths manually, so that the built .exe works
    identically to the development script.

    Args:
        relative_path (str): A path relative to the application root,
            e.g. ``"se.csv"`` or ``"parts/iv4_compact_parts.csv"``.

    Returns:
        str: The absolute path to the requested resource.

    Example:
        >>> path = resource_path("se.csv")
        >>> with open(path, newline="") as f:
        >>> data = f.read()
    """
    if hasattr(sys, '_MEIPASS'):
        # Running as bundled .exe — points to _internal/
        base_path = sys._MEIPASS
    else:
        # Running as normal .py
        base_path = os.path.dirname(os.path.abspath(__file__)).replace('\n', '').replace('\r', '').replace('\t', '')
    return os.path.join(base_path, relative_path)