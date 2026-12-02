"""Offline UHSLC client fixture parsing tests."""

from pathlib import Path

from open_metocean_api.adapters.uhslc.client import UhslcErddapClient
from open_metocean_api.adapters.uhslc.stations import get_allowed_station

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "uhslc" / "jakarta_rq_sample.json"


def test_load_fixture_maps_jakarta_series() -> None:
    station = get_allowed_station("uhslc-161")
    assert station is not None
    client = UhslcErddapClient()
    series = client.load_fixture(FIXTURE, station)
    assert series.product_kind == "observation"
    assert series.vertical_reference == "station datum"
    # Duplicate timestamp in fixture is dropped by parser.
    assert len(series.points) == 5
    assert series.points[0].value == 1.456
    assert series.points[2].value is None  # fill value
    assert series.points[3].value is None  # null
    assert series.points[4].quality == "preliminary"
    assert series.provenance.is_synthetic is True
