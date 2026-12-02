"""Allow-list station metadata tests."""

from open_metocean_api.adapters.uhslc.stations import (
    ALLOWED_UHSLC_STATIONS,
    get_allowed_station,
    list_allowed_stations,
)


def test_allow_list_contains_required_sea_stations() -> None:
    expected = {
        "uhslc-161": (161, "Jakarta"),
        "uhslc-160": (160, "Surabaya"),
        "uhslc-163": (163, "Benoa"),
        "uhslc-162": (162, "Cilacap"),
        "uhslc-327": (327, "Keppel Harbour"),
        "uhslc-699": (699, "Tanjong Pagar"),
    }
    for station_id, (uhslc_id, name) in expected.items():
        spec = get_allowed_station(station_id)
        assert spec is not None
        assert spec.uhslc_id == uhslc_id
        assert spec.name == name
        assert -90 <= spec.latitude <= 90
        assert -180 <= spec.longitude <= 180


def test_list_allowed_stations_sorted_and_complete() -> None:
    listed = list_allowed_stations()
    assert len(listed) == len(ALLOWED_UHSLC_STATIONS)
    assert [s.station_id for s in listed] == sorted(ALLOWED_UHSLC_STATIONS)


def test_unknown_station_returns_none() -> None:
    assert get_allowed_station("uhslc-99999") is None
