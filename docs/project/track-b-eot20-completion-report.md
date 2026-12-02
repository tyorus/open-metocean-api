# Track B Completion Report — EOT20 Harmonic Tide Predictions

**Document type:** Internal maintainer report (not public docs site)  
**Date:** 2026-12-02  
**Status:** Implementation complete for Track B code/tests/docs; await owner review  
**Deployment:** Not deployed

## 1. Implemented modules and architecture

```text
Local EOT20 ocean_tides NetCDF (SEA subset or fixture)
  → adapters/eot20 (inspect, nearest wet-cell extract, pyTMD synthesis)
  → PredictionService
  → GET /api/v1/tides/predictions
  → PostgreSQL datasets catalog (additive fields only)
```

R2-A UHSLC observation path unchanged (existing tests still pass).

Key modules:

- `adapters/eot20/{constants,grid,extract,synthesize}.py`
- `application/predictions.py`
- `api/v1/predictions.py`, `schemas/predictions.py`
- CLI: `prepare-eot20`, `predict-eot20`
- Scripts: `scripts/download_eot20.py`, `scripts/make_eot20_fixture.py`
- Alembic `20261202_0002` additive `datasets.*` columns

## 2. Exact EOT20 release and source evidence

| Item | Evidence |
|---|---|
| DOI | `10.17882/79489` |
| Landing | https://www.seanoe.org/data/00683/79489/ |
| Final package URL | https://www.seanoe.org/data/00683/79489/data/85762.zip |
| Rights | DataCite `rightsList` CC BY 4.0; SEANOE JSON-LD `license` CC BY 4.0 URL (2026-12-02) |
| Paper | Hart-Davis et al., ESSD 13, 3869–3884, 2021 (`10.5194/essd-13-3869-2021`) |
| Release choice | **Final** open-access EOT20 only (old pre-2021-07 package documented corrupted — not used) |
| Variables (publisher note) | `lon`, `lat`, `amplitude`, `phase`, `real`, `imag` |
| Constituents | 17 listed by DataCite/SEANOE abstract |

## 3. Acquisition and subset-generation details

| Step | Tooling |
|---|---|
| Download | `scripts/download_eot20.py` (HTTP Range resume) |
| Extract + SEA crop | `open-metocean prepare-eot20` → `write_sea_subset` |
| Offline install | `open-metocean prepare-eot20 --from-fixture` |

Default SEA bbox: lat `[-15, 25]`, lon `[90, 145]`.  
Manifest written to `sea_subset_manifest.json` with per-file SHA-256.

**Acquisition status at report time:** resumable download of `85762.zip` was in progress locally under `data/eot20/raw/` (large ~2.16 GiB SEANOE object; slow link). CI and automated tests use the EOT20-**structure** fixture under `tests/fixtures/eot20/ocean_tides/` (explicitly marked synthetic). Operator must finish `download_eot20.py` then `prepare-eot20` to materialise the real SEA subset before non-fixture serving.

## 4. Dataset size, storage, checksums

| Artifact | Notes |
|---|---|
| Source zip | ~2.16 GiB (`85762.zip`) |
| SEA subset | 17 NetCDF files cropped to SEA bbox (size depends on source; generated after extract) |
| Fixture | Tiny 3×3 grids × 17 constituents for CI |
| Checksums | Source zip SHA-256 sidecar on completed download; subset per-file SHA-256 in manifest |

## 5. Constituent inventory and conventions

Constituents: `2N2, J1, K1, K2, M2, M4, MF, MM, N2, O1, P1, Q1, S1, S2, SA, SSA, T2`.

- Amplitude native unit: **cm** → API **m**
- Phase: **degrees**
- Complex form (pyTMD FES-netcdf / EOT20): `amp * exp(-1j * radians(phase))`
- Wet cell: amp and phase not both zero; finite values
- SA/SSA include meteorological seasonal signals (paper caution) — surfaced in API warnings

## 6. Spatial extraction method and limitations

- Method name: `nearest_valid_wet_grid_cell`
- Mask from M2; max distance default **75 km**
- Returns requested vs selected coordinates and haversine distance
- Errors: invalid coords, out of ±66° domain, no nearby wet cell
- **No** bilinear interpolation; **no** land-crossing fill

Limitations: 1/8° coastal skill; selected cell may be kilometres from request; dual historical coordinates possible in other datasets (not applicable to static EOT20 grid cells).

## 7. Harmonic synthesis and dependency license

| Item | Choice |
|---|---|
| Library | **pyTMD** ≥2.2 (tested with 3.1.0) |
| License | **MIT** (compatible with AGPL-3.0-or-later as a dependency) |
| Call | `pyTMD.predict.time_series(t_days, ds, corrections="FES")` |
| Time base | Days relative to 1992-01-01T00:00:00 UTC (pyTMD convention) |
| Arrays | NumPy + Xarray; **no Dask/Zarr** |

## 8. Vertical-reference interpretation

EOT20 metadata/paper do not establish chart datum. API exposes a qualified model reference (`EOT20_VERTICAL_REFERENCE`) stating predictions are **not** chart datum / navigation water levels. No undocumented datum transform applied.

## 9. API contract and example

`GET /api/v1/tides/predictions?lat=1.13&lon=103.9&start=2020-01-01T00:00:00Z&end=2020-01-01T03:00:00Z`

Response includes: product_kind=`harmonic_prediction`, variable=`tidal_elevation`, unit=`m`, requested/selected coordinates, extraction_method, distance_km, points[], constituents[], DOI, attribution, license, warnings.

Does **not** call SEANOE at request time.

## 10. Catalog and provenance

Additive nullable columns on `datasets` (migration `20261202_0002`): `doi`, `version`, `storage_path`, `checksum_sha256`, `spatial_coverage`, `constituents_json`, `metadata_json`, `retrieved_at`.

`CatalogRepository.upsert_eot20_dataset` records EOT20 identity without changing UHSLC station/ingest_run semantics.

## 11. Tests, validation, limitations

```text
pytest → 36 passed (2026-12-02, local)
```

Coverage: metadata parse, wet-cell extract, land snap, out-of-domain, synthesis reproducibility, API contract, product-kind separation, OpenAPI path, invalid ranges. CI uses fixtures only.

**Independent scientific validation:** not claimed. Fixture predictions only prove implementation reproducibility with pyTMD, not skill vs gauges.

## 12. Actual operating cost

**$0** — local disk, free SEANOE download, free pyTMD/MIT + CC BY 4.0 data. No cloud, paid APIs, or trials.

## 13. Documentation and ADR changes

- Public: `docs/development/eot20-acquisition.md`, API overview, provider catalog, licensing, getting started, index, source inventory, ADR-0006 implementation note, roadmap
- Private: this report (Zensical-excluded)
- R2-A observation docs/behaviour left intact

## 14. Deployment

**No deployment occurred.**

## 15. Outstanding issues and recommendations

1. Finish `85762.zip` download and run `open-metocean prepare-eot20` to publish the real SEA subset checksums in catalog/manifest.  
2. Optional later: independent UHSLC residual comparison (different product kinds — analysis only).  
3. Optional: expose constituent list endpoint.  
4. Do **not** ingest GOT4.8/GOT5.x under this authorization.  
5. Owner review gate before any further phase.

**STOP — awaiting owner review.**
