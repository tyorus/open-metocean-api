"""EOT20 extraction and harmonic synthesis unit tests (fixture-backed)."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from open_metocean_api.adapters.eot20.extract import extract_nearest_wet_cell
from open_metocean_api.adapters.eot20.grid import inspect_constituent_file
from open_metocean_api.adapters.eot20.synthesize import synthesize_elevation_metres
from open_metocean_api.core.exceptions import AppError

FIXTURE_OCEAN = Path(__file__).resolve().parents[1] / "fixtures" / "eot20" / "ocean_tides"


def test_fixture_metadata_has_required_variables() -> None:
    info = inspect_constituent_file(FIXTURE_OCEAN / "M2_ocean_eot20.nc")
    assert info.constituent == "M2"
    assert info.amplitude_units == "cm"
    assert info.phase_units == "degrees"


def test_nearest_wet_cell_and_synthesis_reproducible() -> None:
    extraction = extract_nearest_wet_cell(FIXTURE_OCEAN, 1.13, 103.9)
    assert extraction.method == "nearest_valid_wet_grid_cell"
    assert extraction.distance_km < 75.0
    m2 = next(c for c in extraction.constituents if c.name == "M2")
    assert m2.amplitude_m == pytest.approx(0.45)
    times = [datetime(2020, 1, 1, tzinfo=UTC) + timedelta(hours=h) for h in range(6)]
    values_a = synthesize_elevation_metres(extraction, times)
    values_b = synthesize_elevation_metres(extraction, times)
    assert values_a == values_b
    assert all(isinstance(v, float) for v in values_a)


def test_land_cell_request_finds_nearby_wet() -> None:
    # Request near land corner (1.0, 103.75) which is dry in fixture; should snap to wet neighbour.
    extraction = extract_nearest_wet_cell(FIXTURE_OCEAN, 1.0, 103.75, max_distance_km=50)
    assert extraction.distance_km > 0
    assert (extraction.selected_latitude, extraction.selected_longitude) != (1.0, 103.75)


def test_out_of_domain_latitude() -> None:
    with pytest.raises(AppError) as exc:
        extract_nearest_wet_cell(FIXTURE_OCEAN, 80.0, 100.0)
    assert exc.value.code == "out_of_domain"


def test_invalid_coordinates() -> None:
    with pytest.raises(AppError) as exc:
        extract_nearest_wet_cell(FIXTURE_OCEAN, 91.0, 0.0)
    assert exc.value.code == "invalid_coordinates"
