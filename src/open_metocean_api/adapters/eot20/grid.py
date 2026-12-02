"""Load and subset EOT20 ocean-tide NetCDF constituent grids."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import numpy as np
import xarray as xr

from open_metocean_api.adapters.eot20.constants import (
    EOT20_CONSTITUENTS,
    EOT20_GRID_RESOLUTION_DEG,
    EOT20_LAT_MAX,
    EOT20_LAT_MIN,
    EOT20_NATIVE_AMP_UNIT,
    EOT20_PHASE_UNIT,
    SEA_SUBSET_LAT_MAX,
    SEA_SUBSET_LAT_MIN,
    SEA_SUBSET_LON_MAX,
    SEA_SUBSET_LON_MIN,
)


@dataclass(frozen=True, slots=True)
class ConstituentFileInfo:
    constituent: str
    path: Path
    amplitude_units: str | None
    phase_units: str | None
    lat_min: float
    lat_max: float
    lon_min: float
    lon_max: float
    n_lat: int
    n_lon: int
    attrs: dict[str, Any]


def constituent_filename(constituent: str) -> str:
    return f"{constituent}_ocean_eot20.nc"


def resolve_ocean_tides_dir(model_root: Path) -> Path:
    """Locate directory containing ``*_ocean_eot20.nc`` files."""
    candidates = [
        model_root,
        model_root / "ocean_tides",
        model_root / "EOT20" / "ocean_tides",
    ]
    for path in candidates:
        if path.is_dir() and any(path.glob("*_ocean_eot20.nc")):
            return path
    raise FileNotFoundError(
        f"No EOT20 ocean_tides NetCDF files under {model_root}. "
        "Expected files like M2_ocean_eot20.nc."
    )


def inspect_constituent_file(path: Path) -> ConstituentFileInfo:
    with xr.open_dataset(path) as ds:
        required = {"lon", "lat", "amplitude", "phase"}
        missing = required - set(ds.variables)
        if missing:
            raise ValueError(f"{path.name} missing variables: {sorted(missing)}")
        cons = path.name.split("_")[0]
        lat = ds["lat"].values
        lon = ds["lon"].values
        return ConstituentFileInfo(
            constituent=cons,
            path=path,
            amplitude_units=ds["amplitude"].attrs.get("units"),
            phase_units=ds["phase"].attrs.get("units"),
            lat_min=float(np.nanmin(lat)),
            lat_max=float(np.nanmax(lat)),
            lon_min=float(np.nanmin(lon)),
            lon_max=float(np.nanmax(lon)),
            n_lat=int(lat.size),
            n_lon=int(lon.size),
            attrs={k: str(v) for k, v in ds.attrs.items()},
        )


def list_available_constituents(ocean_dir: Path) -> list[str]:
    found: list[str] = []
    for name in EOT20_CONSTITUENTS:
        path = ocean_dir / constituent_filename(name)
        if path.exists():
            found.append(name)
    return found


def open_constituent(ocean_dir: Path, constituent: str) -> xr.Dataset:
    path = ocean_dir / constituent_filename(constituent)
    if not path.exists():
        raise FileNotFoundError(path)
    ds = xr.open_dataset(path)
    for key in ("lon", "lat", "amplitude", "phase"):
        if key not in ds:
            ds.close()
            raise ValueError(f"{path.name} missing {key}")
    return ds


def is_wet_cell(amplitude: float, phase: float) -> bool:
    """EOT20/FES-netcdf convention: invalid/land where amp and phase are both zero or non-finite."""
    if not np.isfinite(amplitude) or not np.isfinite(phase):
        return False
    return not (amplitude == 0.0 and phase == 0.0)


def subset_dataset(
    ds: xr.Dataset,
    *,
    lat_min: float,
    lat_max: float,
    lon_min: float,
    lon_max: float,
) -> xr.Dataset:
    lat_ascending = float(ds.lat[0]) <= float(ds.lat[-1])
    lon_ascending = float(ds.lon[0]) <= float(ds.lon[-1])
    lat_slice = slice(lat_min, lat_max) if lat_ascending else slice(lat_max, lat_min)
    lon_slice = slice(lon_min, lon_max) if lon_ascending else slice(lon_max, lon_min)
    return ds.sel(lat=lat_slice, lon=lon_slice)


def write_sea_subset(
    source_ocean_dir: Path,
    dest_ocean_dir: Path,
    *,
    lat_min: float = SEA_SUBSET_LAT_MIN,
    lat_max: float = SEA_SUBSET_LAT_MAX,
    lon_min: float = SEA_SUBSET_LON_MIN,
    lon_max: float = SEA_SUBSET_LON_MAX,
    constituents: tuple[str, ...] = EOT20_CONSTITUENTS,
) -> dict[str, Any]:
    """Crop each constituent NetCDF to the SEA bbox; preserve variables/attrs."""
    dest_ocean_dir.mkdir(parents=True, exist_ok=True)
    file_checksums: dict[str, str] = {}
    inventory: list[dict[str, Any]] = []
    for cons in constituents:
        src = source_ocean_dir / constituent_filename(cons)
        if not src.exists():
            raise FileNotFoundError(f"Missing constituent file: {src}")
        with open_constituent(source_ocean_dir, cons) as ds:
            cropped = subset_dataset(
                ds, lat_min=lat_min, lat_max=lat_max, lon_min=lon_min, lon_max=lon_max
            )
            # Keep amplitude/phase/real/imag when present.
            keep_vars = [v for v in ("amplitude", "phase", "real", "imag") if v in cropped]
            out = cropped[keep_vars]
            out.attrs.update(ds.attrs)
            out.attrs["open_metocean_subset"] = "sea_v1"
            out.attrs["subset_lat_min"] = lat_min
            out.attrs["subset_lat_max"] = lat_max
            out.attrs["subset_lon_min"] = lon_min
            out.attrs["subset_lon_max"] = lon_max
            dest = dest_ocean_dir / constituent_filename(cons)
            out.to_netcdf(dest)
        digest = hashlib.sha256(dest.read_bytes()).hexdigest()
        file_checksums[cons] = digest
        info = inspect_constituent_file(dest)
        inventory.append(
            {
                "constituent": cons,
                "path": str(dest),
                "sha256": digest,
                "amplitude_units": info.amplitude_units,
                "phase_units": info.phase_units,
                "lat_min": info.lat_min,
                "lat_max": info.lat_max,
                "lon_min": info.lon_min,
                "lon_max": info.lon_max,
                "n_lat": info.n_lat,
                "n_lon": info.n_lon,
            }
        )
    manifest = {
        "created_at": datetime.now(UTC).isoformat(),
        "source_ocean_dir": str(source_ocean_dir),
        "dest_ocean_dir": str(dest_ocean_dir),
        "bbox": {
            "lat_min": lat_min,
            "lat_max": lat_max,
            "lon_min": lon_min,
            "lon_max": lon_max,
        },
        "grid_resolution_deg": EOT20_GRID_RESOLUTION_DEG,
        "model_lat_domain": [EOT20_LAT_MIN, EOT20_LAT_MAX],
        "native_amplitude_unit": EOT20_NATIVE_AMP_UNIT,
        "phase_unit": EOT20_PHASE_UNIT,
        "extraction_method_for_api": "nearest_valid_wet_grid_cell",
        "constituents": inventory,
        "file_checksums_sha256": file_checksums,
    }
    manifest_path = dest_ocean_dir.parent / "sea_subset_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    manifest["manifest_path"] = str(manifest_path)
    manifest["manifest_sha256"] = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
    return manifest
