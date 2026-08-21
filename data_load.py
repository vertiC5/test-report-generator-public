import json
from data_classes import ReportData, SEData, CompanyData, ApplicationData, IVModelData, MountingData, ImageEntryData, \
    SummaryData


def load_json(file_path) -> ReportData:
    """
        Load a saved ``ReportData`` object from a standalone ``.json`` file.

        This is an alternative loading path to ``customXML_data.extract_custom_xml()``.
        It is used when the user selects a ``.json`` file directly in the
        Load dialog, rather than a ``.pptx``.

        The JSON file is expected to have been produced either by the
        database upload script (which writes it alongside the ``.pptx``) or by
        a previous session's metadata extraction.

        Args:
            file_path (str): Absolute path to the ``.json`` file.

        Returns:
            ReportData: A fully populated ``ReportData`` dataclass instance
                reconstructed from the JSON data.

        Raises:
            FileNotFoundError: If the file does not exist.
            json.JSONDecodeError: If the file is not valid JSON.
            KeyError: If expected top-level keys (``"se"``, ``"company"``, etc.)
                are missing from the JSON.

        Note:
            When loading from a ``.json``, the ``prs`` argument passed to
            ``MainWindow.fill_data_from_load()`` will be ``None``, so result
            images cannot be re-extracted from a presentation object. The
            GUI will fall back to loading images from their original file paths
            stored in ``ImageEntryData.image_path``.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)  # Parses JSON file → Python dict

    return ReportData(
        se=SEData(**data["se"]),
        company=CompanyData(**data["company"]),
        application=ApplicationData(**data["application"]),
        iv_model=IVModelData(**data["iv_model"]),
        mounting=MountingData(**data["mounting"]),
        results=[ImageEntryData(**r) for r in data["results"]],  # List of Result objects
        summary=SummaryData(**data["summary"])
    )