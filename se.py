import csv
from exe import resource_path

def get_se_shortname(path=resource_path("se.csv"), encoding="utf-8-sig"):
    """
   Return a list of all SE short names from the SE CSV file.

   This list is used to populate the SE dropdown in the Basic Info tab.
   The CSV is re-read each time this function is called, so changes to
   the CSV take effect after restarting the application.

   Args:
       path (str): Absolute path to the SE CSV file. Defaults to the
           bundled ``se.csv`` resolved via ``resource_path()``.
       encoding (str): File encoding. ``"utf-8-sig"`` is used to
           handle BOM characters that Excel may insert when saving CSVs.

   Returns:
       list[str]: All values from the ``shortname`` column, in the
           order they appear in the CSV.

   Example:
       >>> names = get_se_shortname()
       >>> # ["Jason", "Jackson", "Arthur", ...]
   """
    shortname_list = []
    with open(path, newline="", encoding=encoding) as f:
        reader = csv.DictReader(f)
        for row in reader:
            shortname_list.append(row.get("shortname"))
        return  shortname_list

def get_se_data(nickname, path=resource_path("se.csv"), encoding="utf-8-sig"):
    """
    Look up a single SE's full contact details by their short name.

    Called when the user selects an SE from the dropdown. The returned
    dict is used to populate the display labels and to build
    ``SEData`` for the report.

    Args:
        nickname (str): The SE's short name (the value from the dropdown),
            e.g. ``"Jason"``.
        path (str): Absolute path to the SE CSV file.
        encoding (str): File encoding (``"utf-8-sig"`` to handle Excel BOM).

    Returns:
        dict | str: A ``csv.DictReader`` row dict with keys
            ``shortname``, ``name``, ``position``, ``mobile``, ``email``
            if the SE is found; otherwise the string
            `"Person Not Found"`.

    Example:
        >>> info = get_se_data("Jason")
        >>> print(info["name"])   # "Jason Yau"
    """
    with open(path, newline="", encoding=encoding) as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("shortname") == nickname:
                return row
        return "Person Not Found"
