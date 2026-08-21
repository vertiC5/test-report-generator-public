# Attachments
import re
import csv
from exe import resource_path

csv_path = None

def parse_parts_data(parts_list):
    """
    Convert a list of part dictionaries into three newline-joined strings
    for insertion into the PowerPoint parts table.

    The parts table in the report has three columns: Part Number,
    Description, and Quantity. This function extracts each column as
    a single newline-separated string, which is then inserted into the
    corresponding placeholder in the template via text replacement.

    Args:
        parts_list (list[dict]): A list of part dictionaries, each with
            keys ``"number"`` (str), ``"description"`` (str), and
            ``"quantity"`` (int or str). This is the format stored in
            ``IVModelData.iv_parts``.

    Returns:
        tuple[str, str, str]: A three-element tuple:
            - ``pn_list`` — part numbers joined by newlines
            - ``desc_list`` — descriptions joined by newlines
            - ``qty_list`` — quantities (as strings) joined by newlines

    Raises:
        KeyError: If ``parts_list`` is not a list of dicts with the
            expected keys.

    Example:
        >>> parts = [{"number": "IV4-G500CA", "description": "Compact FOV Model", "quantity": 1}]
        >>> pn, desc, qty = parse_parts_data(parts)
        >>> print(pn)   # "IV4-G500CA"
    """
    if isinstance(parts_list, list) and all(isinstance(part, dict) for part in parts_list):
        print("PARSING: LIST DICT")
        pn_list = [part["number"] for part in parts_list]
        desc_list = [part["description"] for part in parts_list]
        qty_list = [str(part["quantity"]) for part in parts_list]
    else:
        raise KeyError("Parsing failed")

    pn_list = "\n".join(pn_list)
    desc_list = "\n".join(desc_list)
    qty_list = "\n".join(qty_list)

    return pn_list, desc_list, qty_list

def get_shape_index(parts_list):
    """
    Return the list of shape indices that must be deleted from the
    catalogue slide to reveal the selected parts.

    The catalogue slide (layout name ``"model config"``) shows a visual
    catalogue of all possible parts, with each part covered by a
    semi-transparent shape. Deleting a shape reveals the part beneath it.
    The shape index for each part is stored in the ``Index`` column of
    the parts CSV.

    This function accepts either a list of part dicts (advanced mode)
    or a list of part number strings (simple mode) and looks up the
    corresponding shape indices in the currently loaded CSV file.
    Comma-separated index values in the CSV (e.g. ``"5,6"``) are
    split and added individually to support parts that are covered
    by multiple shapes.

    Args:
        parts_list (list[dict] | list[str]): Either a list of part
            dicts (each with a ``"number"`` key) or a plain list of
            part number strings.

    Returns:
        list[int]: All shape indices (possibly with duplicates) that
            should be deleted. The caller is responsible for
            de-duplicating and sorting in descending order before
            deleting (to avoid index shifting).

    Raises:
        TypeError: If ``parts_list`` is neither a list of dicts nor a
            list of strings.
    """

    if isinstance(parts_list, list) and all(isinstance(part, dict) for part in parts_list):
        pn_list = [part["number"] for part in parts_list]

    #simple mode data is passed, all qty at 1
    elif isinstance(parts_list, list) and all(isinstance(part, str) for part in parts_list):
        pn_list = parts_list


    else:
        raise TypeError("Wrong data type. Should be list[dict] or list[str]")

    with open(resource_path(csv_path), newline="") as f:
        reader = csv.DictReader(f)
        index_lookup = {row["Part Number"]: row["Index"] for row in reader}
    index_list = []
    for pn in pn_list:
        val = index_lookup.get(pn, "")
        if val:
            index_list.extend(int(i) for i in val.split(","))

    return index_list

def get_all_attachment_list():
    """
        Return a list of display names for all parts in the ``"Attachment"``
        category of the currently loaded parts catalogue CSV.

        Used to populate the Attachment dropdown in the IV Model & Parts tab.
        The dropdown is filtered afterwards to remove polarizer items.

        Returns:
            list[str]: Display names of all attachment parts, in the order
                they appear in the CSV. May contain duplicates if the CSV
                has duplicate entries.
        """
    attachment_list = []
    with open(resource_path(csv_path), newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Category"] == "Attachment":
                attachment_list.append(row["Display Name"])
    return attachment_list

def get_head_list():
    """
    Return a list of sensor head model numbers from the currently loaded
    parts catalogue CSV.

    A head is identified as a sensor head if its part number starts with
    ``"IV"`` and ends with ``"CA"`` or ``"MA"``. This matches the naming
    convention for all IV color (CA) and monochrome (MA) sensor heads.

    The returned list is used to populate the "Choose Model" dropdown
    in the IV Model & Parts tab.

    Returns:
        list[str]: Part numbers for all sensor heads in the catalogue
            (e.g. ``["IV4-G400CA", "IV4-G500CA", "IV4-G600CA", ...]``).

    Note:
        The function checks ``"iv"`` in ``csv_path`` to ensure it only reads
        from IV-series catalogues. This guard is a legacy check and should
        always be true in normal usage.
    """

    head_list = []
    with open(resource_path(csv_path), newline="") as f:
        if "iv" in csv_path:
            reader = csv.DictReader(f)
            for row in reader:
                front_match = row["Part Number"].startswith("IV")
                back_match = row["Part Number"].endswith("CA") or (row["Part Number"].endswith("MA"))
                if front_match and back_match:
                    head_list.append(row["Part Number"])

    return head_list

def get_parts_display_name(pn_list):
    """
        Return the display names for a list of part numbers.

        Looks up each part number in the currently loaded catalogue CSV and
        returns the corresponding `"Display Name"` value. Used where a
        human-readable name is needed rather than the raw part number.

        Args:
            pn_list (list[str]): Part numbers to look up.

        Returns:
            list[str]: Display names for each part number found in the CSV.
                Parts not found in the CSV are silently skipped (no entry
                is added to the output list).
    """
    disp_name_list = []
    with open(resource_path(csv_path), newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Part Number"] in pn_list:
                disp_name_list.append(row["Display Name"])
    print(disp_name_list)
    return disp_name_list


def get_attachment_display_name(pn_list):
    """
        Return the display names for all parts in ``pn_list`` that belong
        to the ``"Attachment"`` category.

        Used by ``MainWindow.get_attachment_names()`` to build the attachment
        display name list that appears on the Summary slide
        (e.g. `"External Lighting Unit (for IV4-G500CA)"`).

        Args:
            pn_list (list[str]): Part numbers of the currently selected parts.

        Returns:
            list[str]: Display names of the subset of ``pn_list`` that are
                categorised as ``"Attachment"`` in the CSV.
        """
    attach_disp_name_list = []
    with open(resource_path(csv_path), newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Part Number"] in pn_list and row["Category"] == "Attachment":
                attach_disp_name_list.append(row["Display Name"])
    print(attach_disp_name_list)
    return attach_disp_name_list


def get_attachment_part_number(model_pn: str,
                               attachment: str,
                               polarizer: str):
    """
        Determine the correct accessory part numbers for a given sensor model,
        attachment, and polarizer combination.

        This function encodes the product attachment logic: given a sensor
        model number, it maps the selected attachment and polarizer names to
        their corresponding Keyence part numbers. The result is appended to
        the parts list.

        The model number is parsed with a regex to extract the IV generation
        (2, 3, or 4), the optional compact-type letter (``G``), the sensor
        resolution digits (e.g. ``500``), and the colour/monochrome suffix
        (``C`` for colour, ``M`` for monochrome).

        Args:
            model_pn (str): Full sensor model number (e.g. ``"IV4-G500CA"``).
            attachment (str): The selected attachment display name
                (e.g. `"External Lighting"`, `"Magnifying Lens"`,
                `"Small Dome"`, `"Large Dome"`). Empty string if none.
            polarizer (str): The selected polarizer display name
                (e.g. `"Sensor Head Polarizer"`,
                `"External Lighting Polarizer"`). Empty string if none.

        Returns:
            list[str]: Part numbers for the applicable attachment and
                polarizer accessories. Returns an empty list if no
                accessories are needed.

        Raises:
            KeyError: If ``model_pn`` does not match the expected IV model
                number format ``IV(d)-([A-Z])?(ddd)([A-Z])A``.

        Example:
            >>> get_attachment_part_number("IV4-G500CA", "External Lighting", "External Lighting Polarizer")
            ["IV4-LG5C", "OP-88646"]
        """
    print(f"{attachment} + {polarizer}")

    attachment_list = []

    match = re.match(r"IV(\d)-([A-Z])?(\d{3})([A-Z])A", model_pn)
    if match:
        gen, model_type, digits, letter = match.groups()
        print(f"gen: {gen}, model_type: {model_type}, digits: {digits}, letter: {letter}")
    else:
        raise KeyError("Invalid model_pn")

    # compact
    if model_type:
        # IV3 or IV4
        if gen in ("3", "4"):
            # add attachment
            if attachment == 'External Lighting':
                attachment_list.append(f"IV{gen}-L{model_type}{digits[0]}{letter}")
            elif attachment == 'Small Dome':
                attachment_list.append(f"IV2-GD05")
            elif attachment == 'Large Dome':
                attachment_list.append(f"IV2-GD10")
            elif attachment == 'Magnifying Lens':
                attachment_list.append("OP-88909")

            # get polarizer for external lighting
            if "external" in polarizer.lower():
                if letter == "C":
                    attachment_list.append("OP-88646")
                else:
                    attachment_list.append("OP-88647")
            # get polarizer for head only
            elif "head" in polarizer.lower():
                if letter == "C":
                    attachment_list.append("OP-88642")
                else:
                    attachment_list.append("OP-88643")

        # compact IV2
        elif gen == "2":
            if attachment == 'Small Dome':
                attachment_list.append(f"IV2-GD05")
            elif attachment == 'Large Dome':
                attachment_list.append(f"IV2-GD10")
            elif attachment == 'Magnifying Lens':
                attachment_list.append("OP-87902")

            if "head" in polarizer.lower():
                if digits in ["150", "500"]:
                    attachment_list.append("OP-87899")
                elif digits == "300":
                    attachment_list.append("OP-87900")
                elif digits == "600":
                    attachment_list.append("OP-87901")

    elif not model_type:
        if gen in "3" or gen in "4":
            print("smart triggered")
            # add attachment
            if attachment == 'External Lighting':
                attachment_list.append(f"IV{gen}-L{digits[0]}{letter}")
            elif attachment == 'Dome':
                attachment_list.append(f"IV3-GD10")

            # get polarizer for external lighting
            if "external" in polarizer.lower():
                if letter == "C":
                    attachment_list.append("OP-88644")
                else:
                    attachment_list.append("OP-88645")
            # get polarizer for head only
            elif "head" in polarizer.lower():
                if letter == "C":
                    attachment_list.append("OP-88640")
                else:
                    attachment_list.append("OP-88641")

    return attachment_list






