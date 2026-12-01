"""Unit tests for domain model validation."""

from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from open_metocean_api.domain.models.metocean import (
    Coordinates,
    DataPoint,
    Provenance,
    TimeSeries,
    VariableQuantity,
)


def test_coordinates_accept_valid_point() -> None:
    coords = Coordinates(latitude=-6.2, longitude=106.8)
    assert coords.horizontal_datum == "WGS84"


@pytest.mark.parametrize(
    ("latitude", "longitude"),
    [
        (91, 0),
        (-91, 0),
        (0, 181),
        (0, -181),
    ],
)
def test_coordinates_reject_out_of_range(latitude: float, longitude: float) -> None:
    with pytest.raises(ValidationError):
        Coordinates(latitude=latitude, longitude=longitude)


def test_data_point_requires_timezone_aware_utc() -> None:
    with pytest.raises(ValidationError):
        DataPoint(time=datetime(2026, 5, 1, 0, 0, 0), value=1.0)


def test_data_point_allows_missing_value() -> None:
    point = DataPoint(time=datetime(2026, 5, 1, tzinfo=UTC), value=None)
    assert point.value is None


def test_time_series_preserves_synthetic_provenance() -> None:
    series = TimeSeries(
        location=Coordinates(latitude=0, longitude=0),
        variable=VariableQuantity(code="sea_level", unit="m"),
        product_kind="synthetic",
        vertical_reference=None,
        points=[DataPoint(time=datetime(2026, 5, 1, tzinfo=UTC), value=0.1)],
        provenance=Provenance(provider_id="test_double", is_synthetic=True),
        warnings=["Synthetic fixture for unit tests only."],
    )
    assert series.provenance.is_synthetic is True
    assert series.points[0].value == 0.1
