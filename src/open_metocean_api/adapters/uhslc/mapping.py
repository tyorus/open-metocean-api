"""Map UHSLC ERDDAP native payloads into canonical domain types."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from open_metocean_api.adapters.uhslc.stations import UhslcStationSpec
from open_metocean_api.domain.models.metocean import (
    Coordinates,
    DataPoint,
    Provenance,
    TimeSeries,
    VariableQuantity,
)

UHSLC_PROVIDER_ID = "uhslc"
UHSLC_DATASET_ID = "global_hourly_rqds"
UHSLC_SOURCE_URL = "https://uhslc.soest.hawaii.edu/erddap/tabledap/global_hourly_rqds"
UHSLC_CITATION = (
    "Caldwell, P. C., M. A. Merrifield, P. R. Thompson (2015), "
    "Sea level measured by tide gauges from global oceans — the Joint Archive for "
    "Sea Level holdings (NCEI Accession 0019568), Version 5.5, "
    "NOAA National Centers for Environmental Information, Dataset, "
    "doi:10.7289/V5V40S7W."
)
UHSLC_LICENSE_SUMMARY = (
    "The data may be used and redistributed for free but is not intended for legal "
    "use, since it may contain inaccuracies. No warranty."
)
UHSLC_LICENSE_URL = "https://uhslc.soest.hawaii.edu/erddap/info/global_hourly_rqds/index.html"
UHSLC_WARNINGS = [
    "UHSLC data is not intended for legal use and may contain inaccuracies.",
    "No warranty of merchantability or fitness for a particular purpose.",
    "Not suitable for navigation. Station reference datum is preserved as provided "
    "and is not a chart datum invention by Open Metocean API.",
    "Observations are water_level_observed only; they are not harmonic predictions, "
    "storm surge, or absolute sea level products.",
]

_MM_TO_M = 0.001
_FILL_VALUE_MM = -32767


def mm_to_metres(value_mm: float | int | None) -> float | None:
    """Convert UHSLC millimetre sea_level to metres; preserve missing."""
    if value_mm is None:
        return None
    as_float = float(value_mm)
    if as_float == _FILL_VALUE_MM:
        return None
    return as_float * _MM_TO_M


def parse_uhslc_time(value: str | datetime) -> datetime:
    """Normalize UHSLC time strings to timezone-aware UTC."""
    if isinstance(value, datetime):
        if value.tzinfo is None:
            return value.replace(tzinfo=UTC)
        return value.astimezone(UTC)
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def map_quality(raw: Any) -> str:
    """Map UHSLC integer quality to a coarse canonical label.

    Research Quality streams commonly carry quality level 4 after level-2 QC.
    Unknown/missing map to ``unknown``.
    """
    if raw is None:
        return "unknown"
    try:
        level = int(raw)
    except (TypeError, ValueError):
        return "unknown"
    if level >= 4:
        return "verified"
    if level >= 2:
        return "preliminary"
    if level >= 1:
        return "raw"
    return "unknown"


def build_observation_series(
    station: UhslcStationSpec,
    rows: list[dict[str, Any]],
    *,
    reference_datum: str | None,
    retrieved_at: datetime,
    is_synthetic: bool = False,
) -> TimeSeries:
    """Build a canonical observation TimeSeries from ERDDAP table rows."""
    points: list[DataPoint] = []
    for row in rows:
        native_value = row.get("sea_level")
        points.append(
            DataPoint(
                time=parse_uhslc_time(row["time"]),
                value=mm_to_metres(native_value),
                quality=map_quality(row.get("quality")),  # type: ignore[arg-type]
            )
        )

    vertical_reference = reference_datum or "unknown"
    return TimeSeries(
        location=Coordinates(latitude=station.latitude, longitude=station.longitude),
        variable=VariableQuantity(
            code="water_level_observed",
            unit="m",
            description="In-situ tide-gauge water level (converted from UHSLC millimetres).",
        ),
        product_kind="observation",
        vertical_reference=vertical_reference,
        points=points,
        provenance=Provenance(
            provider_id=UHSLC_PROVIDER_ID,
            dataset_id=UHSLC_DATASET_ID,
            native_variable="sea_level",
            source_url=UHSLC_SOURCE_URL,
            attribution=UHSLC_CITATION,
            retrieved_at=retrieved_at,
            license_name="UHSLC ERDDAP redistribution terms",
            license_url=UHSLC_LICENSE_URL,
            license_summary=UHSLC_LICENSE_SUMMARY,
            is_synthetic=is_synthetic,
        ),
        warnings=list(UHSLC_WARNINGS),
    )
