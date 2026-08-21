from dataclasses import dataclass, field
# ── Dataclasses ────────────────────────────────────────────────────────────────
@dataclass
class SEData:
    """
    Contact information for a KEYENCE Sales Engineer (SE).

    This data is read from ``se.csv`` when the user selects an SE from
    the dropdown in the Basic Info tab. It is embedded in the report
    and displayed on the title and contact slides.

    Attributes:
        se_short (str): The SE's short name / nickname used in the
            dropdown (e.g. `Jason`).
        name (str): Full display name (e.g. `Jason Yau`).
        position (str): Job title (e.g. `Consulting Sales Engineer`).
        mobile (str): Mobile phone number.
        email (str): Work email address.
    """
    se_short: str = ""
    name:     str = ""
    position: str = ""
    mobile:   str = ""
    email:    str = ""

@dataclass
class CompanyData:
    """
    Customer company information entered in the Basic Info tab.

    Attributes:
        fullname (str): The company's full legal name in uppercase
            (e.g. `ABC TECH SDN BHD`).
        shortname (str): A short identifier used in the report filename
            (e.g. `ABC TECH`).
        industry (str): The industry category selected from the dropdown
            (e.g. ``Automotive``, ``Electronics``).
    """
    fullname:  str = ""
    shortname: str = ""
    industry:  str = ""

@dataclass
class ApplicationData:
    """
    Describes the vision sensor application being tested.

    This data populates the Application Requirement slide and the
    Summary slide of the generated report.

    Attributes:
        app_full (str): Full description of the application — what
            needs to be detected and why.
        add_req (str): Any additional constraints imposed by the
            customer (e.g. minimum FOV, mounting height restrictions).
            Left empty if not applicable.
        app_title (str): Short title for the report
            (e.g. `"Detect Wire Trimming"`). Used in the filename.
        app_product (str): The customer's product being tested
            (e.g. `"Electronics Component"`).
        tools (list[str]): The IV sensor tool(s) used during testing
            (e.g. `["AI Identify", "Color Prohibit"]`). Each tool
            name must match a slide layout name in the .pptx template
            so the correct introduction slide can be inserted.
        date (str): The date the report was generated, formatted as
            ``DD/MM/YYYY``.
        """
    app_full:    str        = ""
    add_req:     str        = ""
    app_title: str        = ""
    app_product: str        = ""
    tools:       list[str]  = field(default_factory=list)
    date:        str        = ""

@dataclass
class IVModelData:
    """
   Describes the IV vision sensor configuration used in the test.

   This data drives template selection, parts list population,
   the catalogue slide shape deletion, and the summary slide.

   Attributes:
       iv_type (str): The model type, either `Compact Type` or
        `Integrated Type`.
       iv_gen (str): The IV series generation: ``"IV4"``, ``"IV3"``,
           or ``"IV2"``.
       iv_model (str): The specific model number selected
           (e.g. ``"IV4-G500CA"``).
       iv_attachment (str): The attachment selected from the dropdown,
           or an empty string if no attachment is used
           (e.g. `External Lighting`).
       iv_polarizer (str): The polarizer option selected, or empty
           if no polarizer is used (e.g. `Sensor Head Polarizer`).
       iv_attach_disp_names (list[str]): Display names of all
           attachment parts (from the ``"Attachment"`` category in
           the parts CSV). Used on the Summary slide.
       iv_parts (list): The selected parts list. Each element is a
           dict with keys ``"number"``, ``"description"``, and
           ``"quantity"``.
       """
    iv_type:       str = ""
    iv_gen:        str = ""
    iv_model:      str = ""
    iv_attachment: str = ""
    iv_polarizer:  str = ""
    iv_attach_disp_names: list[str] = field(default_factory=list)
    iv_parts:      list = field(default_factory=list)

@dataclass
class MountingData:
    """
    Describes the physical mounting configuration of the IV sensor.

    Used to populate the Mounting Method slide and to calculate the
    Field of View via ``calculate_fov.get_fov()``.

    Attributes:
        orientation (str): The sensor head mounting orientation.
            Either ``"Vertical"`` or ``"Horizontal"``.
        distance_surface (int): The distance in mm from the sensor
            lens to the inspection surface. Used for FOV calculation.
            A value of 0 means no distance was specified, and the
            FOV / Estimate FOV slides will be removed.
        bg_color (str): The background colour or material of the
            inspection surface (e.g. ``"White"``, ``"Green"``).
        image_path (str): Absolute path to the mounting photo image
            file. An empty string means no image was attached.
        zoom (str): The digital zoom setting used during testing.
            One of ``"None"``, ``"2x"``, or ``"4x"``.
        """
    orientation:      str = ""
    distance_surface: int = 0
    bg_color:         str = ""
    image_path:       str = ""
    zoom:             str = ""

@dataclass
class ImageEntryData:
    """
    Data for a single testing result image entry in the Results tab.

    Each ``ImageEntryData`` instance corresponds to one "Testing Results"
    slide in the generated report.

    Attributes:
        image_path (str): Absolute path to the result image file on
            the local machine.
        image_name (str): The filename of the image (e.g.
            ``"Picture2.jpg"``). This is set as the alt text of the
            inserted image in the .pptx so it can be identified and
            extracted later.
        title (str): The slide title for this result entry. Must be
            unique across all entries (e.g. ``"OK"``, ``"NG"``).
            Also used as the filename when extracting images for the
            database.
        desc (str): A short description shown below the image on the
            slide (e.g. `Wires completely trimmed`).
        db_upload (str): Controls which SharePoint image gallery list
            this image is uploaded to. One of ``"OK"``, ``"NG"``, or
            ``""`` (do not upload).
        """
    image_path: str = ""
    image_name: str = ""
    title:      str = ""
    desc:       str = ""
    db_upload:  str = ""

@dataclass
class SummaryData:
    """
    The final verdict and limitation statements for the test report.

    Populates the Summary slide of the generated report.

    Attributes:
        verdict (str): A concise statement of the test outcome
        limitation (list[str]): Up to five limitation or additional
            information lines. Each is numbered and printed on the
            Summary slide. Empty lines are excluded.
    """
    verdict: str = ""
    limitation: list[str] = field(default_factory=list)

@dataclass
class ReportData:
    """
    Top-level container for all data associated with a single test report.

    This is the central data structure of the application. It is:
    - Built by ``MainWindow.collect_data()`` from all GUI inputs.
    - Passed to ``pptx_func`` functions to populate the PowerPoint template.
    - Serialised to JSON and embedded inside the .pptx by
      ``customXML_data.inject_custom_xml()``.
    - Deserialised back from JSON by ``customXML_data.extract_custom_xml()``
      or ``data_load.load_json()`` when reloading a saved report.

    Attributes:
        se (SEData): Sales engineer contact information.
        company (CompanyData): Customer company details.
        application (ApplicationData): Application description and tools.
        iv_model (IVModelData): Sensor model, attachments, and parts list.
        mounting (MountingData): Mounting configuration and photo.
        results (list[ImageEntryData]): All testing result image entries.
        summary (SummaryData): Verdict and limitations.
    """
    se:          SEData          = field(default_factory=SEData)
    company:     CompanyData     = field(default_factory=CompanyData)
    application: ApplicationData = field(default_factory=ApplicationData)
    iv_model:    IVModelData     = field(default_factory=IVModelData)
    mounting:    MountingData    = field(default_factory=MountingData)
    results: list[ImageEntryData] = field(default_factory=list)
    summary:     SummaryData     = field(default_factory=SummaryData)
# ──────────────────────────────────────────────────────────────────────────────
