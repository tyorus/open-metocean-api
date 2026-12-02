# EOT20 acquisition and prediction workflow (Track B)

**Document type:** Implemented local workflow  
**Implementation status:** Present for local EOT20 ocean-tide constituents and harmonic predictions

Track B adds `product_kind=harmonic_prediction` using the **final** EOT20 ocean-tide atlases (DOI [10.17882/79489](https://doi.org/10.17882/79489)). It does **not** mix predictions with UHSLC observations.

## License and attribution

- DataCite `rightsList`: Creative Commons Attribution 4.0 International (`cc-by-4.0`)
- SEANOE JSON-LD also lists `license: https://creativecommons.org/licenses/by/4.0/`
- A blank SEANOE HTML “Licence” field does **not** override DataCite rights metadata
- Cite Hart-Davis et al. (2021) SEANOE DOI and the ESSD paper DOI `10.5194/essd-13-3869-2021`

## Dataset identity

| Item | Value |
|---|---|
| Release | Final EOT20 open-access package (`85762.zip` on SEANOE) |
| Download | https://www.seanoe.org/data/00683/79489/data/85762.zip |
| Constituents | 2N2, J1, K1, K2, M2, M4, MF, MM, N2, O1, P1, Q1, S1, S2, SA, SSA, T2 |
| Grid | 1/8°; variables `lon`, `lat`, `amplitude`, `phase` (+ real/imag) |
| Native amplitude unit | centimetres (convert to metres for API) |
| Phase | degrees; complex form `amp * exp(-1j * radians(phase))` (pyTMD FES-netcdf) |

Use the **final** open-access package only. The pre-2021-07 “old version” is documented as corrupted and must not be used.

## Local pipeline

```text
SEANOE 85762.zip
  → extract ocean_tides/*.nc
  → SEA bbox subset (default lat[-15,25], lon[90,145])
  → catalog metadata + checksums
  → GET /api/v1/tides/predictions (local read / synthesis only)
```

API requests **do not** download EOT20.

### Commands

```bash
# Resumable download (large ~2 GB)
python scripts/download_eot20.py

# Extract + SEA subset + catalog
open-metocean prepare-eot20

# Offline CI / local smoke without the global zip
open-metocean prepare-eot20 --from-fixture
```

Environment: `EOT20_DIR` (default `data/eot20/sea`).

## Spatial extraction

Method: **nearest valid wet grid cell** (M2 amp/phase not both zero; finite values).

- Invalid lat/lon → `400 invalid_coordinates`
- Outside EOT20 domain ±66° → `422 out_of_domain`
- No wet cell within `75 km` → `422 no_wet_cell_nearby` (no silent distant substitute)
- Response includes selected cell coordinates, distance, and method name

No land-crossing interpolation in Track B.

## Harmonic synthesis

- Dependency: **pyTMD** (MIT License; AGPL-compatible dependency)
- Call: `pyTMD.predict.time_series(..., corrections="FES")`
- Complex harmonics built with the documented FES-netcdf/EOT20 convention above
- Output: `tidal_elevation` in metres, UTC timestamps

## Vertical reference

EOT20 does not define a chart datum. API `reference_datum` is a qualified model reference stating that predictions are **not** LAT/MLLW/chart datum and not for navigation.

## Product separation

| Product | Kind | Variable |
|---|---|---|
| UHSLC (R2-A) | `observation` | `water_level_observed` |
| EOT20 (Track B) | `harmonic_prediction` | `tidal_elevation` |

## Out of scope

GOT ingest, FES/TPXO acquisition, NOAA adapter, deployment, billing.
