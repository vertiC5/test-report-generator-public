import re
import numpy as np
from exe import resource_path

CSV_PATH = resource_path('fov_data.csv')

def interpolator(distance, h_col, v_col, zoom: int, data):
    """
    Perform linear interpolation on the FOV data table for a given distance.

    Reads pre-loaded FOV data (a NumPy array from ``fov_data.csv``),
    filters out zero/NaN rows, collapses duplicate distances, and uses
    ``numpy.interp`` to interpolate both the horizontal (H) and vertical (V)
    FOV values at the requested mounting distance. The result is divided
    by the zoom factor.

    Args:
        distance (int | float): The mounting distance in mm for which
            to calculate the FOV.
        h_col (int): Column index in ``data`` for the H FOV values of
            the relevant model.
        v_col (int): Column index in ``data`` for the V FOV values.
        zoom (int): Digital zoom multiplier (1 = no zoom, 2 = 2x, 4 = 4x).
            The raw interpolated value is divided by this factor.
        data (numpy.ndarray): The full FOV data array loaded from
            ``fov_data.csv``, with headers already stripped.

    Returns:
        tuple[float, float]: A ``(h_val, v_val)`` tuple where both values
            are the interpolated FOV in mm, rounded to one decimal place,
            and divided by the zoom factor.

    Raises:
        ValueError: If ``data`` contains no rows, or if after filtering
            zeros and NaNs fewer than two valid data points remain for
            interpolation.

    Note:
        ``numpy.interp`` clamps out-of-range distances to the nearest
        boundary value (i.e. no extrapolation beyond the table's range).
    """
    # if file had only header or is empty, guard
    if data.size == 0:
        raise ValueError("CSV contains no data rows.")

    # ensure 2D shape when single row read
    if data.ndim == 1:
        data = data[np.newaxis, :]

    dist = data[:, 0]
    h = data[:, h_col]
    v = data[:, v_col]

    # build mask: keep rows where none of the three values is zero and none is NaN
    mask = (~(dist == 0)) & (~(h == 0)) & (~(v == 0)) & (~np.isnan(dist)) & (~np.isnan(h)) & (~np.isnan(v))

    dist = dist[mask]
    h = h[mask]
    v = v[mask]

    # need at least two points to interpolate
    if dist.size < 2:
        raise ValueError("Not enough valid data points to interpolate after filtering zeros/NaNs.")

    # sort by distance (np.interp expects x to be increasing)
    order = np.argsort(dist)
    dist = dist[order]
    h = h[order]
    v = v[order]

    # collapse duplicate distances by averaging their h and v values
    unique_dist, inv = np.unique(dist, return_inverse=True)
    if unique_dist.size != dist.size:
        h = np.bincount(inv, weights=h) / np.bincount(inv)
        v = np.bincount(inv, weights=v) / np.bincount(inv)
        dist = unique_dist

    # perform interpolation
    h_interp = np.interp(distance, dist, h)
    v_interp = np.interp(distance, dist, v)

    # format / scale and return
    h_val = round(float(h_interp), 1) / zoom
    v_val = round(float(v_interp), 1) / zoom

    return h_val, v_val

def get_fov(model: str, distance: int, zoom_data, magnifying: bool):
    """
    Calculate the estimated Field of View for an IV sensor at a given
    mounting distance and zoom setting.

    This is the main public entry point for FOV calculations. It:
    1. Reads headers from ``fov_data.csv`` to locate the correct columns.
    2. Loads the numeric data into a NumPy array.
    3. Determines the IV generation (IV2, IV3, or IV4) from the model string.
    4. Selects the correct H/V column pair (either magnifying-lens columns
    or standard model columns).
    5. Delegates to ``interpolator()`` for the actual calculation.

    Args:
        model (str): The full IV model number (e.g. ``"IV4-G500CA"``).
            Used to determine the generation and the numeric sensor code
            (e.g. ``500`` from ``IV4-G500CA``).
        distance (int): Mounting distance in mm (e.g. ``150``).
        zoom_data (int): Digital zoom multiplier (1, 2, or 4). This
            comes from the Mounting tab's zoom dropdown selection.
        magnifying (bool): ``True`` if a Magnifying Lens attachment is
            in use. When ``True``, the ``IV4-MAG`` (or ``IV2-MAG``)
            columns are used instead of the model-specific columns.

    Returns:
        tuple[float, float]: ``(h_fov, v_fov)`` in mm.

    Raises:
        ValueError: If the model string does not contain a recognised
            IV generation identifier (``"iv2"``, ``"iv3"``, or ``"iv4"``).
        KeyError: If no matching H/V column is found in the CSV header
            for the given model number.

    Example:
        >>> h, v = get_fov("IV4-G500CA", 150, 1, False)
        >>> print(f"H={h}mm, V={v}mm")   # H=62.0mm, V=46.0mm
    """

    # Read headers directly from CSV first row
    with open(CSV_PATH, "r") as f:
        headers = f.readline().strip().split(",")

    fov_data = np.genfromtxt(CSV_PATH, delimiter=',', skip_header=1, dtype=float)

    gen = None

    if "iv4" in model.lower() or "iv3" in model.lower():
        gen = "IV4"
    elif "iv2" in model.lower():
        gen = "IV2"
    else:
        raise ValueError(f"Unrecognized model series in: {model}")

    num = re.search(r'\d{3,}', model)

    if magnifying:
        h_col = _get_col_idx(f"{gen}-MAG-H", headers)
        v_col = _get_col_idx(f"{gen}-MAG-V", headers)
    elif num:
        h_col = _get_col_idx(f"{gen}-{num.group()}-H", headers)
        v_col = _get_col_idx(f"{gen}-{num.group()}-V", headers)
    else:
        raise KeyError(f"No FOV column found for model: {model}")

    return interpolator(distance, h_col, v_col, zoom_data, fov_data)

def _get_col_idx(col_name: str, headers: list) -> int:
    """
        Find the index of a named column in the CSV header list.

        A simple helper used by ``get_fov()`` to locate the H and V
        FOV columns for a given model.

        Args:
            col_name (str): The exact column header string to find
                (e.g. ``"IV4-G500-H"``).
            headers (list[str]): The list of column header strings read
                from the first line of ``fov_data.csv``.

        Returns:
            int: The zero-based column index.

        Raises:
            ValueError: If ``col_name`` is not found in ``headers``.
                The error message includes the full list of available headers
                to aid debugging.
    """
    if col_name not in headers:
        raise ValueError(f"Column '{col_name}' not found. Available: {headers}")
    return headers.index(col_name)