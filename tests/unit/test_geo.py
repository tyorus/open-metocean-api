"""Haversine helper tests."""

from open_metocean_api.application.geo import haversine_km


def test_haversine_same_point_is_zero() -> None:
    assert haversine_km(-6.117, 106.850, -6.117, 106.850) == 0.0


def test_haversine_jakarta_to_singapore_order_of_magnitude() -> None:
    # Rough coastal distance Jakarta–Singapore is ~880–950 km depending on points.
    distance = haversine_km(-6.117, 106.850, 1.2633, 103.8217)
    assert 800.0 < distance < 1000.0
