"""Nearest valid wet-cell spatial extraction for EOT20 grids."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from open_metocean_api.adapters.eot20.constants import (
    DEFAULT_MAX_CELL_DISTANCE_KM,
    EOT20_CONSTITUENTS,
    EOT20_LAT_MAX,
    EOT20_LAT_MIN,
    EXTRACTION_METHOD,
)
from open_metocean_api.adapters.eot20.grid import is_wet_cell, open_constituent
from open_metocean_api.core.exceptions import AppError


@dataclass(frozen=True, slots=True)
class ExtractedConstituent:
    name: str
    amplitude_m: float
    phase_deg: float


@dataclass(frozen=True, slots=True)
class SpatialExtraction:
    requested_latitude: float
    requested_longitude: float
    selected_latitude: float
    selected_longitude: float
    distance_km: float
    method: str
    constituents: tuple[ExtractedConstituent, ...]


def _haversine_km_vec(
    lat1: float,
    lon1: float,
    lat2: np.ndarray,
    lon2: np.ndarray,
) -> np.ndarray:
    r = 6371.0
    p1 = np.radians(lat1)
    p2 = np.radians(lat2)
    dphi = np.radians(lat2 - lat1)
    dlmb = np.radians(lon2 - lon1)
    a = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dlmb / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))


def validate_request_coordinates(latitude: float, longitude: float) -> None:
    if not (-90.0 <= latitude <= 90.0 and -180.0 <= longitude <= 180.0):
        raise AppError(
            "invalid_coordinates",
            "latitude must be in [-90, 90] and longitude in [-180, 180]",
            status_code=400,
        )
    if latitude < EOT20_LAT_MIN or latitude > EOT20_LAT_MAX:
        raise AppError(
            "out_of_domain",
            (
                f"latitude {latitude} is outside EOT20 analysis domain "
                f"[{EOT20_LAT_MIN}, {EOT20_LAT_MAX}]"
            ),
            status_code=422,
            details={"lat_min": EOT20_LAT_MIN, "lat_max": EOT20_LAT_MAX},
        )


def _amplitude_to_metres(value: float, units: str | None) -> float:
    units_l = (units or "cm").lower()
    if "mm" in units_l:
        return value * 0.001
    if units_l in {"m", "meter", "metre", "meters", "metres"}:
        return value
    # Documented EOT20 native unit is centimetres (ESSD figures; pyTMD database).
    return value * 0.01


def extract_nearest_wet_cell(
    ocean_dir: Path,
    latitude: float,
    longitude: float,
    *,
    max_distance_km: float = DEFAULT_MAX_CELL_DISTANCE_KM,
    constituents: tuple[str, ...] = EOT20_CONSTITUENTS,
) -> SpatialExtraction:
    """Select nearest wet grid cell using M2 mask; refuse distant substitutions."""
    validate_request_coordinates(latitude, longitude)
    if "M2" not in constituents:
        raise AppError("configuration_error", "M2 required for wet-cell mask", status_code=500)

    with open_constituent(ocean_dir, "M2") as ds:
        lats = ds["lat"].values.astype(float)
        lons = ds["lon"].values.astype(float)
        amp = ds["amplitude"].values.astype(float)
        phase = ds["phase"].values.astype(float)

    wet = np.isfinite(amp) & np.isfinite(phase) & ~((amp == 0.0) & (phase == 0.0))
    if not np.any(wet):
        raise AppError(
            "data_unavailable",
            "No wet EOT20 cells in loaded grid",
            status_code=404,
        )

    lon2d, lat2d = np.meshgrid(lons, lats)
    dist = np.full(amp.shape, np.inf, dtype=float)
    dist[wet] = _haversine_km_vec(latitude, longitude, lat2d[wet], lon2d[wet])

    flat = int(np.argmin(dist))
    i, j = np.unravel_index(flat, dist.shape)
    best_km = float(dist[i, j])
    if not np.isfinite(best_km) or best_km > max_distance_km:
        raise AppError(
            "no_wet_cell_nearby",
            (
                f"No valid wet EOT20 grid cell within {max_distance_km} km of "
                f"({latitude}, {longitude}); nearest was {best_km:.1f} km"
            ),
            status_code=422,
            details={
                "requested_latitude": latitude,
                "requested_longitude": longitude,
                "nearest_distance_km": best_km if np.isfinite(best_km) else None,
                "max_distance_km": max_distance_km,
                "method": EXTRACTION_METHOD,
            },
        )

    selected_lat = float(lats[i])
    selected_lon = float(lons[j])
    extracted: list[ExtractedConstituent] = []
    for name in constituents:
        with open_constituent(ocean_dir, name) as cds:
            a_native = float(cds["amplitude"].values[i, j])
            p_deg = float(cds["phase"].values[i, j])
            units = cds["amplitude"].attrs.get("units")
        if not is_wet_cell(a_native, p_deg):
            extracted.append(ExtractedConstituent(name=name, amplitude_m=0.0, phase_deg=0.0))
            continue
        extracted.append(
            ExtractedConstituent(
                name=name,
                amplitude_m=_amplitude_to_metres(a_native, units),
                phase_deg=p_deg,
            )
        )

    return SpatialExtraction(
        requested_latitude=latitude,
        requested_longitude=longitude,
        selected_latitude=selected_lat,
        selected_longitude=selected_lon,
        distance_km=best_km,
        method=EXTRACTION_METHOD,
        constituents=tuple(extracted),
    )
