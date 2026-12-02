"""EOT20 identity, licensing, and scientific constants.

Evidence sources (access 2026-12-02 unless noted):
- DataCite DOI 10.17882/79489 rightsList CC BY 4.0
- SEANOE landing + JSON-LD license https://creativecommons.org/licenses/by/4.0/
- Hart-Davis et al., ESSD 13, 3869–3884, 2021 (doi:10.5194/essd-13-3869-2021)
- SEANOE note: variables lon, lat, amplitude, phase, real, imag
- pyTMD FES-netcdf reader convention for EOT20: amp * exp(-1j * radians(phase))
"""

from __future__ import annotations

EOT20_PROVIDER_ID = "eot20"
EOT20_DATASET_ID = "eot20-ocean-tides"
EOT20_MODEL_VERSION = "EOT20"
EOT20_DOI = "10.17882/79489"
EOT20_SOURCE_URL = "https://www.seanoe.org/data/00683/79489/"
EOT20_DOWNLOAD_URL = "https://www.seanoe.org/data/00683/79489/data/85762.zip"
EOT20_PAPER_DOI = "10.5194/essd-13-3869-2021"
EOT20_LICENSE_NAME = "Creative Commons Attribution 4.0 International"
EOT20_LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/legalcode"
EOT20_LICENSE_SPDX = "CC-BY-4.0"

# Seventeen ocean-tide constituents listed by DataCite/SEANOE abstract.
EOT20_CONSTITUENTS: tuple[str, ...] = (
    "2N2",
    "J1",
    "K1",
    "K2",
    "M2",
    "M4",
    "MF",
    "MM",
    "N2",
    "O1",
    "P1",
    "Q1",
    "S1",
    "S2",
    "SA",
    "SSA",
    "T2",
)

EOT20_GRID_RESOLUTION_DEG = 0.125
EOT20_NATIVE_AMP_UNIT = "cm"
EOT20_CANONICAL_ELEVATION_UNIT = "m"
EOT20_PHASE_UNIT = "degrees"
# Domain of EOT20 residual analysis; higher latitudes filled by FES2014b in the product.
EOT20_LAT_MIN = -66.0
EOT20_LAT_MAX = 66.0

# Initial SEA operational subset (inclusive bbox used for subset generation).
SEA_SUBSET_LAT_MIN = -15.0
SEA_SUBSET_LAT_MAX = 25.0
SEA_SUBSET_LON_MIN = 90.0
SEA_SUBSET_LON_MAX = 145.0

# Nearest wet-cell policy: refuse distant silent substitutions.
DEFAULT_MAX_CELL_DISTANCE_KM = 75.0
EXTRACTION_METHOD = "nearest_valid_wet_grid_cell"

EOT20_ATTRIBUTION = (
    "Hart-Davis, M., Piccioni, G., Dettmering, D., Schwatke, C., Passaro, M., "
    "Seitz, F. (2021). EOT20 - A global Empirical Ocean Tide model from "
    f"multi-mission satellite altimetry. SEANOE. https://doi.org/{EOT20_DOI}. "
    "Also Hart-Davis et al. (2021), Earth Syst. Sci. Data, 13, 3869–3884, "
    f"https://doi.org/{EOT20_PAPER_DOI}."
)

EOT20_VERTICAL_REFERENCE = (
    "model_ocean_tide_undocumented_chart_datum: EOT20 provides ocean-tide "
    "amplitudes/phases from altimetry residual analysis relative to the "
    "model construction (FES2014b + residuals). It is not a chart datum "
    "(LAT/MLLW/etc.). Treated as a qualified model reference, not absolute "
    "or navigational water level."
)

EOT20_WARNINGS = [
    "product_kind=harmonic_prediction only; not UHSLC observations, storm surge, "
    "wave setup, or total water level.",
    "Not for navigation or legal use. No chart-datum equivalence is claimed.",
    "Coastal skill is limited by 1/8° altimetry-derived grids; nearest wet-cell "
    "extraction may be several kilometres from the requested point.",
    "SA and SSA include gravitational and meteorological seasonal signals "
    "(Hart-Davis et al., 2021); interpret with caution.",
    "Predictions are synthesised from local EOT20 constituents using pyTMD "
    "(MIT) nodal/astronomical arguments with FES-style corrections; "
    "independent gauge validation is not claimed beyond automated tests.",
]
