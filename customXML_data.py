import os
from data_classes import ReportData, SEData, CompanyData, ApplicationData, IVModelData, MountingData, ImageEntryData, \
    SummaryData

import zipfile, shutil, json, re, uuid
from dataclasses import asdict
KEYENCE_SCHEMA_URI = "http://keyence.com/report/v1"  # <-- stable identity

REL_CUSTOM_XML       = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml"
REL_CUSTOM_XML_PROPS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps"
CT_XML       = "application/xml"
CT_XML_PROPS = "application/vnd.openxmlformats-officedocument.customXmlProperties+xml"
PPTX_RELS_PATH = "ppt/_rels/presentation.xml.rels"

# ---------------------------------------------------------------------------
# Helpers: build XML parts
# ---------------------------------------------------------------------------

def _build_item_xml(json_str: str) -> str:
    """
    Wrap a JSON string inside the Keyence custom XML container element.

    The JSON content is HTML-escaped (``&``, ``<``, ``>``) before being
    embedded, because it must be stored as text content inside an XML
    element. The wrapping ``<keyenceReport>`` element carries the Keyence
    schema URI as its namespace, which acts as the unique identity tag
    used to locate this data later.

    Args:
        json_str (str): The serialized ``ReportData`` as a JSON string.

    Returns:
        str: A complete XML document string suitable for writing as
            ``customXml/item{n}.xml`` inside the .pptx ZIP archive.
    """
    escaped = json_str.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        f'<keyenceReport xmlns="{KEYENCE_SCHEMA_URI}">\n'
        f'{escaped}\n'
        '</keyenceReport>'
    )

def _build_item_props_xml(item_id: str) -> str:
    """
    Build the ``itemProps{n}.xml`` file content for the custom XML part.

    This file is required by the Open XML standard. It declares the
    schema URI (``KEYENCE_SCHEMA_URI``) that this custom XML item
    belongs to. This URI is what ``_find_keyence_item_number()`` searches
    for when locating the embedded data.

    Args:
        item_id (str): A UUID string (uppercase, with braces) used as
            the ``ds:itemID`` attribute (e.g.
            ``"{A1B2C3D4-E5F6-...}"``).

    Returns:
        str: A complete XML document string suitable for writing as
            ``customXml/itemProps{n}.xml`` inside the .pptx ZIP archive.
    """
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<ds:datastoreItem'
        f' ds:itemID="{{{item_id}}}"'
        ' xmlns:ds="http://schemas.openxmlformats.org/officeDocument/2006/customXml">'
        '<ds:schemaRefs>'
        f'<ds:schemaRef ds:uri="{KEYENCE_SCHEMA_URI}"/>'
        '</ds:schemaRefs>'
        '</ds:datastoreItem>'
    )


def _build_item_rels_xml(props_filename: str) -> str:
    """
    Build the ``_rels/item{n}.xml.rels`` file that links the custom XML
    item to its properties file.

    This relationship file is required by the Open XML format to formally
    associate the data item with its metadata descriptor. Without it,
    Microsoft PowerPoint may discard the custom XML part when the file
    is re-saved.

    Args:
        props_filename (str): The filename of the properties file to
            link to (e.g. ``"itemProps2.xml"``).

    Returns:
        str: A complete XML relationships document string suitable for
            writing as ``customXml/_rels/item{n}.xml.rels``.
    """
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="rId1" Type="{REL_CUSTOM_XML_PROPS}"'
        f' Target="{props_filename}"/>'
        '</Relationships>'
    )


# ---------------------------------------------------------------------------
# Helpers: scan existing ZIP
# ---------------------------------------------------------------------------

def _find_keyence_item_number(zin: zipfile.ZipFile) -> int | None:
    """
        Search the .pptx ZIP archive for an existing Keyence custom XML item.

        Iterates over all ``customXml/itemProps{n}.xml`` files inside the
        archive, reading each one to check whether it contains the
        ``KEYENCE_SCHEMA_URI`` string. This URI is used as the unique
        identity tag that distinguishes Keyence-generated metadata from any
        other custom XML that may be present in the file.

        Args:
            zin (zipfile.ZipFile): An open ZipFile object for the .pptx.

        Returns:
            int | None: The item number ``n`` if Keyence metadata is found
                (e.g. ``2`` for ``customXml/item2.xml``); ``None`` if no
                Keyence metadata exists in the file.
        """
    for name in zin.namelist():
        m = re.match(r'customXml/itemProps(\d+)\.xml$', name)
        if m:
            content = zin.read(name).decode('utf-8')
            if KEYENCE_SCHEMA_URI in content:
                return int(m.group(1))
    return None


def _next_item_number(zin: zipfile.ZipFile) -> int:
    """
    Find the lowest unused item number for a new custom XML part.

    Scans all ``customXml/item{n}.xml`` entries in the archive and
    returns the smallest positive integer not yet in use. This avoids
    collisions with any existing custom XML parts.

    Args:
        zin (zipfile.ZipFile): An open ZipFile object for the .pptx.

    Returns:
        int: The next available item number (starts at 1).
    """
    used = {
        int(m.group(1))
        for name in zin.namelist()
        if (m := re.match(r'customXml/item(\d+)\.xml$', name))
    }
    n = 1
    while n in used:
        n += 1
    return n


# ---------------------------------------------------------------------------
# Helpers: patch XML registries
# ---------------------------------------------------------------------------

def _patch_content_types(content: str, n: int) -> str:
    """
    Register the new custom XML parts in ``[Content_Types].xml``.

    The ``[Content_Types].xml`` file acts as the MIME-type registry for
    the entire .pptx package. Any file added to the package must have
    an entry here or PowerPoint will either ignore it or display a
    file-repair warning.

    This function adds two ``<Override>`` entries (one for the data XML
    and one for the properties XML) if the Keyence schema URI is not
    already registered.

    Args:
        content (str): The current text content of ``[Content_Types].xml``.
        n (int): The item number being registered (e.g. ``2``).

    Returns:
        str: The updated XML content with the new entries inserted
            before the closing ``</Types>`` tag. Returns the input
            unchanged if the Keyence URI is already registered.
    """
    if KEYENCE_SCHEMA_URI in content:       # already registered
        return content
    injection = (
        f'  <Override PartName="/customXml/item{n}.xml"'
        f' ContentType="{CT_XML}"/>\n'
        f'  <Override PartName="/customXml/itemProps{n}.xml"'
        f' ContentType="{CT_XML_PROPS}"/>\n'
    )
    return content.replace('</Types>', injection + '</Types>')


def _patch_presentation_rels(content: str, n: int) -> str:
    """
    Declare the new custom XML item as a relationship of the presentation.

    The ``ppt/_rels/presentation.xml.rels`` file lists all resources
    that the presentation relates to. Without an entry here, the custom
    XML data will be silently dropped when the file is opened and
    re-saved in PowerPoint.

    Args:
        content (str): The current text of ``ppt/_rels/presentation.xml.rels``.
        n (int): The item number being registered.

    Returns:
        str: The updated relationships XML with a new ``<Relationship>``
            element inserted before the closing ``</Relationships>`` tag.
            Returns the input unchanged if ``item{n}.xml`` is already
            referenced.
    """
    if f'item{n}.xml' in content:
        return content
    existing_ids = re.findall(r'Id="rId(\d+)"', content)
    next_id = max((int(i) for i in existing_ids), default=0) + 1
    rel = (
        f'<Relationship Id="rId{next_id}"'
        f' Type="{REL_CUSTOM_XML}"'
        f' Target="../customXml/item{n}.xml"/>'
    )
    return content.replace('</Relationships>', rel + '</Relationships>')


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def inject_custom_xml(data: ReportData, pptx_path: str, output_path: str) -> None:
    """
    Embed all ``ReportData`` as hidden JSON inside a .pptx file.

    This is the final step of the report generation pipeline. All form
    data entered by the engineer is serialised to JSON, wrapped in an
    XML container tagged with the Keyence schema URI, and injected into
    the .pptx ZIP archive. Three internal registry files are also patched
    to formally declare the new content part, ensuring the file opens
    cleanly in PowerPoint and the metadata survives subsequent edits.

    If Keyence metadata already exists in the file (e.g. re-generating
    an updated version of the same report), the existing slot is reused
    and overwritten rather than creating a duplicate.

    The original file at ``pptx_path`` is **never modified**. All work is
    done in a ``.tmp`` file which is then moved to ``output_path``.

    Args:
        data (ReportData): The fully populated ``ReportData`` dataclass
            to embed.
        pptx_path (str): Path to the source .pptx (the temp file produced
            by the generation pipeline).
        output_path (str): Destination path for the final .pptx with
            embedded metadata (the user's chosen output folder).

    Note:
        This function must be called **after** ``prs.save()`` has already
        written the completed presentation to ``pptx_path``. The
        ``inject_custom_xml`` step operates on the saved file, not on the
        in-memory ``Presentation`` object.
    """
    json_str = json.dumps(asdict(data), indent=2)
    tmp_path = pptx_path + ".tmp"

    with zipfile.ZipFile(pptx_path, "r") as zin:
        # Reuse existing slot if we already injected before, else pick a new one
        existing_n = _find_keyence_item_number(zin)
        n          = existing_n if existing_n is not None else _next_item_number(zin)

        item_path  = f"customXml/item{n}.xml"
        props_path = f"customXml/itemProps{n}.xml"
        rels_path  = f"customXml/_rels/item{n}.xml.rels"
        skip       = {item_path, props_path, rels_path}

        item_id        = str(uuid.uuid4()).upper()
        item_xml       = _build_item_xml(json_str)
        item_props_xml = _build_item_props_xml(item_id)
        item_rels_xml  = _build_item_rels_xml(f"itemProps{n}.xml")

        with zipfile.ZipFile(tmp_path, "w", zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                if info.filename in skip:
                    continue

                raw = zin.read(info.filename)

                if info.filename == "[Content_Types].xml":
                    raw = _patch_content_types(raw.decode("utf-8"), n).encode("utf-8")

                elif info.filename == PPTX_RELS_PATH:
                    raw = _patch_presentation_rels(raw.decode("utf-8"), n).encode("utf-8")

                zout.writestr(info, raw)


            zout.writestr(item_path,  item_xml)
            zout.writestr(props_path, item_props_xml)
            zout.writestr(rels_path,  item_rels_xml)
            print("Hidden Data Committed")

    output_dir = os.path.dirname(output_path)
    os.makedirs(output_dir, exist_ok=True)

    shutil.move(tmp_path, output_path)


def extract_custom_xml(pptx_path: str) -> ReportData:
    """
    Extract and deserialize the hidden ``ReportData`` from a .pptx file.

    Reverses the process of ``inject_custom_xml()``. Opens the .pptx
    archive, finds the custom XML item tagged with ``KEYENCE_SCHEMA_URI``,
    strips the XML wrapper to recover the raw JSON string, unescapes
    HTML entities (``&amp;``, ``&lt;``, ``&gt;``), and reconstructs the
    full ``ReportData`` dataclass.

    Used in two places:
    1. ``MainWindow.load_pptx_json()`` — to reload a previously generated report back into the GUI for editing.
    2. ``DatabaseCommitDialog._on_commit()`` — to validate that a .pptx contains Keyence metadata before allowing database upload.

    Args:
        pptx_path (str): Absolute path to the .pptx file.

    Returns:
        The extracted and deserialised ``ReportData`` dataclass object.

    Raises:
        ValueError: If no Keyence custom XML is found in the file
            (i.e. the .pptx was not produced by this application).
        AttributeError: If the ``<keyenceReport>`` tag cannot be found
            in the located custom XML item (malformed embedding).
    """

    with zipfile.ZipFile(pptx_path, "r") as zin:
        n = _find_keyence_item_number(zin)
        if n is None:
            raise ValueError("No Keyence custom XML found in this file.")
        raw = zin.read(f"customXml/item{n}.xml").decode("utf-8")

    inner = re.search(
        r'<keyenceReport[^>]*>(.*?)</keyenceReport>', raw, re.DOTALL
    ).group(1)

    json_str = inner.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    data = json.loads(json_str)

    return ReportData(
        se=SEData(**data["se"]),
        company=CompanyData(**data["company"]),
        application=ApplicationData(**data["application"]),
        iv_model=IVModelData(**data["iv_model"]),
        mounting=MountingData(**data["mounting"]),
        results=[ImageEntryData(**r) for r in data["results"]],
        summary=SummaryData(**data["summary"])
    )