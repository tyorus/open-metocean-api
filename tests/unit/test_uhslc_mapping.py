"""Unit tests for UHSLC mapping and normalization."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from open_metocean_api.adapters.uhslc.mapping import (
    UHSLC_LICENSE_SUMMARY,
    UHSLC_WARNINGS,
    build_observation_series,
    map_quality,
    mm_to_metres,
    parse_uhslc_time,
)
from open_metocean_api.adapters.uhslc.stations import get_allowed_station


def test_mm_to_metres_conversion() -> None:
    assert mm_to_metres(1456) == pytest.approx(1.456)
    assert mm_to_metres(0) == 0.0
    assert mm_to_metres(None) is None
    assert mm_to_metres(-32767) is None


def test_parse_uhslc_time_to_utc() -> None:
    assert parse_uhslc_time("2020-01-01T00:00:00Z") == datetime(2020, 1, 1, tzinfo=UTC)
    naive = datetime(2020, 1, 1, 1, 0, 0)
    assert parse_uhslc_time(naive) == datetime(2020, 1, 1, 1, 0, 0, tzinfo=UTC)


def test_map_quality_levels() -> None:
    assert map_quality(4) == "verified"
    assert map_quality(2) == "preliminary"
    assert map_quality(1) == "raw"
    assert map_quality(None) == "unknown"
    assert map_quality("x") == "unknown"


def test_build_observation_series_preserves_missing_and_provenance() -> None:
    station = get_allowed_station("uhslc-161")
    assert station is not None
    rows = [
        {"time": "2020-01-01T00:00:00Z", "sea_level": 1000, "quality": 4},
        {"time": "2020-01-01T01:00:00Z", "sea_level": -32767, "quality": 4},
        {"time": "2020-01-01T02:00:00Z", "sea_level": None, "quality": None},
    ]
    series = build_observation_series(
        station,
        rows,
        reference_datum="station datum",
        retrieved_at=datetime(2020, 1, 2, tzinfo=UTC),
        is_synthetic=True,
    )
    assert series.product_kind == "observation"
    assert series.variable.code == "water_level_observed"
    assert series.variable.unit == "m"
    assert series.vertical_reference == "station datum"
    assert series.points[0].value == 1.0
    assert series.points[1].value is None
    assert series.points[2].value is None
    assert series.points[2].quality == "unknown"
    assert series.provenance.provider_id == "uhslc"
    assert series.provenance.dataset_id == "global_hourly_rqds"
    assert series.provenance.license_summary == UHSLC_LICENSE_SUMMARY
    assert series.provenance.is_synthetic is True
    assert UHSLC_WARNINGS[0] in series.warnings
