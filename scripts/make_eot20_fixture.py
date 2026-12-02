"""Create a tiny EOT20-like ocean_tides fixture for offline CI tests."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import xarray as xr

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tests" / "fixtures" / "eot20" / "ocean_tides"

# Small SEA-ish grid: 3x3 at 0.125 deg around Singapore Strait water.
LATS = np.array([1.0, 1.125, 1.25], dtype=np.float64)
LONS = np.array([103.75, 103.875, 104.0], dtype=np.float64)

# Wet mask: leave corner (0,0) as land (amp=phase=0).
WET = np.array(
    [
        [False, True, True],
        [True, True, True],
        [True, True, True],
    ],
    dtype=bool,
)

# Constituent amplitudes (cm) / phases (deg) on wet cells.
CONS = {
    "M2": (45.0, 120.0),
    "S2": (20.0, 80.0),
    "K1": (15.0, 40.0),
    "O1": (10.0, 20.0),
    "N2": (8.0, 100.0),
    "K2": (5.0, 70.0),
    "P1": (5.0, 35.0),
    "Q1": (2.0, 15.0),
    "2N2": (1.5, 95.0),
    "J1": (1.0, 25.0),
    "M4": (1.0, 200.0),
    "MF": (0.5, 10.0),
    "MM": (0.4, 5.0),
    "S1": (0.3, 0.0),
    "T2": (0.5, 75.0),
    "SA": (2.0, 180.0),
    "SSA": (1.0, 90.0),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (amp_cm, phase_deg) in CONS.items():
        amp = np.zeros((LATS.size, LONS.size), dtype=np.float32)
        phase = np.zeros((LATS.size, LONS.size), dtype=np.float32)
        amp[WET] = amp_cm
        phase[WET] = phase_deg
        real = amp * np.cos(np.radians(phase))
        imag = amp * np.sin(np.radians(phase))
        ds = xr.Dataset(
            data_vars={
                "amplitude": (("lat", "lon"), amp),
                "phase": (("lat", "lon"), phase),
                "real": (("lat", "lon"), real.astype(np.float32)),
                "imag": (("lat", "lon"), imag.astype(np.float32)),
            },
            coords={"lat": LATS, "lon": LONS},
            attrs={
                "title": "Synthetic EOT20-like fixture for Open Metocean API CI",
                "institution": "Open Metocean API test fixture (not DGFI-TUM)",
                "comment": "Not real EOT20 data. Structure mirrors SEANOE EOT20 ocean tides.",
                "fixture": "true",
            },
        )
        ds["amplitude"].attrs["units"] = "cm"
        ds["phase"].attrs["units"] = "degrees"
        ds.to_netcdf(OUT / f"{name}_ocean_eot20.nc")
    print(f"Wrote {len(CONS)} fixture files to {OUT}")


if __name__ == "__main__":
    main()
