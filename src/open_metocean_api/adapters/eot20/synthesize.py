"""Harmonic synthesis for extracted EOT20 constituents via pyTMD.

Dependency: pyTMD (MIT License) — compatible with AGPL-3.0-or-later as a
dynamically linked dependency. Complex harmonic convention matches pyTMD's
FES-netcdf reader used for EOT20:

    hc = amplitude_m * exp(-1j * radians(phase_deg))

Astronomical/nodal arguments use ``corrections='FES'`` (FES-style), which is
the appropriate branch for FES-netcdf / EOT20 in pyTMD.
"""

from __future__ import annotations

from datetime import UTC, datetime

import numpy as np
import xarray as xr

from open_metocean_api.adapters.eot20.extract import SpatialExtraction
from open_metocean_api.core.exceptions import AppError

# pyTMD.predict.time_series expects days relative to 1992-01-01T00:00:00
_TIDE_EPOCH = datetime(1992, 1, 1, tzinfo=UTC)


def _to_tide_days(times: list[datetime]) -> np.ndarray:
    out = []
    for t in times:
        if t.tzinfo is None:
            raise AppError(
                "invalid_time",
                "prediction times must be timezone-aware UTC",
                status_code=400,
            )
        t_utc = t.astimezone(UTC)
        out.append((t_utc - _TIDE_EPOCH).total_seconds() / 86400.0)
    return np.asarray(out, dtype=float)


def build_harmonic_dataset(extraction: SpatialExtraction) -> xr.Dataset:
    """Build a 1×1 pyTMD-compatible Dataset of complex constituents in metres."""
    data_vars = {}
    for cons in extraction.constituents:
        hc = cons.amplitude_m * np.exp(-1j * np.radians(cons.phase_deg))
        da = xr.DataArray(
            np.array([[hc]], dtype=np.complex128),
            dims=("y", "x"),
            coords={
                "y": [extraction.selected_latitude],
                "x": [extraction.selected_longitude],
            },
            name=cons.name.lower(),
            attrs={"units": "m"},
        )
        data_vars[cons.name.lower()] = da
    ds = xr.Dataset(data_vars)
    ds.attrs["group"] = "z"
    ds.attrs["lineage"] = "open_metocean_eot20_point_extraction"
    return ds


def synthesize_elevation_metres(
    extraction: SpatialExtraction,
    times: list[datetime],
) -> list[float]:
    """Return tidal elevation (metres) for each UTC timestamp."""
    if not times:
        return []
    import pyTMD.predict as predict

    ds = build_harmonic_dataset(extraction)
    t_days = _to_tide_days(times)
    # FES corrections: use astronomical arguments branch (not OTIS omega form).
    pred = predict.time_series(t_days, ds, corrections="FES")
    values = np.atleast_1d(np.asarray(pred.values, dtype=float)).ravel()
    if values.size != len(times):
        raise AppError(
            "synthesis_error",
            "pyTMD prediction length mismatch",
            status_code=500,
            details={"expected": len(times), "got": int(values.size)},
        )
    return [float(v) for v in values]
