# R2-A Owner Review — UHSLC Observational Integration

**Document type:** Private owner audit (read-only)  
**Review date:** 2026-12-02  
**Reviewed artifact:** R2-A implementation + `docs/project/r2a-completion-report.md`  
**Method:** Code/fixture/test inspection; local filesystem check for acquired data; UHSLC ERDDAP distinct metadata fetch for allow-listed IDs; GOT4.8 inspection cache check. No code changes, no migrations, no new acquisition, no deploy, no Track B.

---

## Executive conclusion

**ACCEPT WITH NON-BLOCKING NOTES**

R2-A delivers the approved Track A infrastructure (allow-list → UHSLC adapter → normalize → Parquet + catalog → local API) within scope. Station IDs match UHSLC. Scientific conversion and licensing warnings are largely correct. End-to-end demonstration evidence in this workspace is **fixture-only**; no local real UHSLC Parquet/catalog was found. Several provenance/storage gaps are non-blocking but should be remediated before treating responses as production-grade scientific archives.

---

## Findings

### F1 — UHSLC station ID verification (161, 160, 163, 162, 327, 699)

| Status | **PASS** (with coordinate notes) |
|---|---|

**Evidence**

Allow-list: `src/open_metocean_api/adapters/uhslc/stations.py` (`ALLOWED_UHSLC_STATIONS`).

Primary-source check (UHSLC ERDDAP `global_hourly_rqds` distinct metadata, 2026-12-02):

| ID | Allow-list name / country | Allow-list lat, lon | ERDDAP name | ERDDAP lat, lon | GLOSS (allow / ERDDAP) | Notes |
|---|---|---|---|---|---|---|
| 161 | Jakarta / Indonesia | -6.117, 106.850 | Jakarta | **-6.1167**, 106.85 | none / NaN | UHSLC station page shows LAT **-6.117**, LON **106.850** (matches allow-list; ERDDAP rounds lat) |
| 160 | Surabaya / Indonesia | -7.2083, 112.725 | Surabaya | -7.2083, 112.725 | 292 / 292 | Exact match |
| 163 | Benoa / Indonesia | -8.74643, 115.2099 | Benoa | -8.74643, 115.2099 **and** -8.745, 115.21 | 49 / 49 | Dual historical coordinates in RQ stream |
| 162 | Cilacap / Indonesia | -7.7517, 109.0167 | Cilacap | -7.7517, 109.0167 **and** -7.72649, 109.0236 | 291 / 291 | Dual historical coordinates in RQ stream |
| 327 | Keppel Harbour / Singapore | 1.2633, 103.8217 | Keppel Harbour | 1.2633, 103.8217 | 44 / 44 | Exact match |
| 699 | Tanjong Pagar / Singapore | 1.2617, 103.8533 | Tanjong Pagar | 1.2617, 103.8533 | 44 / 44 | Exact match |

**Impact / recommendation**

IDs and names are correct. Document dual-coordinate stations (163, 162) and prefer ERDDAP/page sources for serving coordinates after acquire rather than static allow-list alone. Jakarta lat rounding (−6.117 vs −6.1167) is immaterial at reported precision.

---

### F2 — Real UHSLC acquisition vs fixture-only E2E

| Status | **PASS** (characterization) — demonstrated E2E is fixture-only; live path unexercised here |
|---|---|

**Evidence**

1. No repository `data/` tree with Parquet observations (filesystem check 2026-12-02: `NO data/`).
2. No committed/runtime `.env` with `DATABASE_URL` / `DATA_DIR` in the workspace.
3. Integration E2E explicitly uses fixture:

```46:61:tests/integration/test_observations_api.py
def test_observations_end_to_end_from_fixture(
    ...
    service.acquire_station_window(
        "uhslc-161",
        ...
        fixture_path=FIXTURE,
    )
```

4. Fixture marks synthetic provenance: `UhslcErddapClient.load_fixture` → `is_synthetic=True` (`adapters/uhslc/client.py`).
5. Live path exists but was not evidenced locally: `fetch_observations` / CLI without `--fixture` (`application/observations.py`, `cli.py`).
6. Completion report §8 correctly states CI uses fixtures; §5 describes acquisition workflow as implemented capability, not a claim that live windows were stored in this tree.

**Impact / recommendation**

Do not treat R2-A as having populated a real SEA observation archive yet. Optional owner follow-on: one live acquire of a short Jakarta window with catalog/Parquet retained for scientific smoke evidence (out of scope for this audit).

---

### F3 — mm→m, fill value, UTC, quality mapping; raw preservation

| Status | **PASS** for conversion/UTC/fill; **FAIL** for preserving raw source values/flags in storage/API |
|---|---|

**Evidence — conversions (PASS)**

| Behaviour | Location | Evidence |
|---|---|---|
| mm → m (`×0.001`) | `mapping.mm_to_metres` | `1456 → 1.456` tested in `tests/unit/test_uhslc_mapping.py` |
| Fill −32767 → null | `mapping.mm_to_metres` | Fixture row + unit test |
| Null sea_level → null | `build_observation_series` | Unit + fixture tests |
| UTC normalization | `parse_uhslc_time` | `Z` and naive→UTC tests |
| Product kind / variable | `build_observation_series` | `observation` / `water_level_observed` / unit `m` |

**Evidence — raw preservation (FAIL vs R2-A “preserve original quality / source fields” intent)**

- Parquet schema stores only `time`, `value_m`, `quality` (canonical string) — `observations_parquet.py`.
- Native millimetre `sea_level` is not retained alongside metres.
- Native UHSLC quality **integer** is mapped away by `map_quality` (`4→verified`, `2→preliminary`, `1→raw`, else `unknown`) and not stored.
- API `ObservationPointResponse` exposes only mapped `quality: str` (`schemas/observations.py`).
- Coordinates in series come from allow-list/catalog station record, not ERDDAP row latitude/longitude.

**Impact / recommendation**

Canonical public values are scientifically usable, but provenance reconstruction of native mm/quality codes is impossible from stored Parquet alone. Non-blocking for R2-A acceptance if owner accepts coarse QC labels; remediate later by adding `sea_level_mm` and `quality_native` columns (or sidecar) if archival fidelity is required.

---

### F4 — Station-specific datum; no chart-datum invention

| Status | **PASS** |
|---|---|

**Evidence**

- ERDDAP `reference_datum` parsed in `client._parse_table_payload` and passed to `vertical_reference`.
- Fallback is literal `"unknown"`, not a chart datum (`mapping.build_observation_series`).
- Catalog stores `stations.reference_datum` on acquire (`ObservationService.acquire_station_window`).
- API returns `reference_datum` (`api/v1/observations.py`).
- Warnings explicitly deny chart-datum invention (`UHSLC_WARNINGS` in `mapping.py`; app description in `main.py`).
- Live ERDDAP metadata for these stations reports `reference_datum=station zero`. Fixture uses `"station datum"` (synthetic wording) — acceptable for fixture, not a live datum claim.

**Impact / recommendation**

None blocking. Prefer aligning fixture datum string with live `station zero` in a later cleanup to avoid confusion.

---

### F5 — Parquet / PostgreSQL consistency, checksums, re-acquire, failures

| Status | **PASS** (design/code); **NEEDS EVIDENCE** (no local operational catalog/Parquet to inspect) |
|---|---|

**Evidence — code**

| Topic | Evidence |
|---|---|
| Write path + SHA-256 | `ObservationParquetStore.write_series` computes checksum; `CatalogRepository.record_ingest_run` stores `storage_path`, `point_count`, `checksum_sha256`, `provenance_json`, `status="completed"` |
| Re-acquire same window | Unique constraint `uq_ingest_window`; upsert overwrites path/count/checksum/provenance (`repository.record_ingest_run`; tested in `test_catalog_repository.py`) |
| Missing file on serve | `storage_missing` AppError 500 if catalog path absent (`observations.py`) |
| Upstream failure | `UhslcUpstreamError` → `upstream_error` 502 |
| Checksum on read | **Not verified** when serving — checksum is write-only metadata |
| Failed ingest rows | No `status="failed"` recording path; failures raise before catalog write |

**Evidence — local runtime store**

- No `data/` Parquet files.
- No configured local Postgres metadata to audit ingest_runs.

**Impact / recommendation**

Design is coherent for R2-A. Non-blocking notes: verify checksum on read; optionally persist failed ingest attempts; run one live acquire to produce inspectable DB/Parquet consistency evidence.

---

### F6 — API validation and response metadata

| Status | **PASS** (with empty-window note) |
|---|---|

**Evidence**

| Case | Behaviour | Evidence |
|---|---|---|
| Unknown station | `404 station_not_found` | `test_get_station_unknown`; observations allow-list gate |
| No local data | `404 data_unavailable` | `test_observations_require_local_data` |
| Inverted time range | `400 invalid_time_range` | `test_invalid_time_range` |
| Naive timestamps | `400 invalid_time` | `_require_utc` |
| Happy path metadata | product_kind, variable, unit, provider/dataset, attribution, license_*, warnings, reference_datum | `test_observations_end_to_end_from_fixture` |
| Overlap but filtered empty | Returns **200** with `points=[]` if ingest windows overlap but no points in `[start,end]` | `get_observations` has no empty-points guard |
| `is_synthetic` | Present in provenance model/JSON; **not** exposed on `ObservationSeriesResponse` | schema vs `Provenance` |

**Impact / recommendation**

Non-blocking: decide whether empty filtered windows should be `404 data_unavailable` vs empty series; expose `is_synthetic` (or equivalent) so fixture-backed serves cannot be mistaken for live observations.

---

### F7 — Attribution, DOI, redistribution, warranty, non-navigation warnings

| Status | **PASS** |
|---|---|

**Evidence**

- Citation includes Caldwell et al. and DOI `10.7289/V5V40S7W` (`UHSLC_CITATION`).
- License summary mirrors free redistribution / not for legal use / no warranty (`UHSLC_LICENSE_SUMMARY`).
- `UHSLC_WARNINGS` covers legal use, warranty, navigation, and product-kind honesty.
- Dataset catalog upsert stores license + attribution (`CatalogRepository.upsert_uhslc_dataset`).
- API maps attribution, license_name/url/summary, warnings (`api/v1/observations.py`).
- Integration test asserts license_summary, attribution, and “legal use” warning presence.

**Impact / recommendation**

None blocking. Optional: surface license URL more prominently in public docs examples.

---

### F8 — GOT exclusion and GOT4.8 vs GOT5.x generalization

| Status | **PASS** |
|---|---|

**Evidence**

- No `adapters/got`, no GOT ingest modules under `src/`.
- Inspection cache contains only GOT4.8 tarball + extracted `GOT4.8/README` under `.cache/got-inspection/` (gitignored).
- Completion report §12 and §13 explicitly limit findings to GOT4.8 and state GOT5.x README was **not** separately inspected.
- Public licensing matrix cites GOT4.8 inspection date/findings and “not ingested” (`docs/data/licensing-and-redistribution.md`).
- No redistribution/serving of GOT grids.

**Impact / recommendation**

None. Do not treat GOT5.x as license-cleared from GOT4.8 README alone.

---

### F9 — R2-A scope compliance (no Track B, no deploy)

| Status | **PASS** |
|---|---|

**Evidence**

- No EOT20/NOAA adapter packages (`adapters/eot20`, `adapters/noaa` absent).
- Domain `harmonic_prediction` exists only as an allowed product-kind enum value, unused by UHSLC path.
- Completion report §14: not deployed; awaiting owner review before Track B.
- No deployment workflows/config introduced for production hosting in R2-A deliverables reviewed here.
- Authorized exclusions respected: no EOT20 download/prediction code, no GOT ingest, NOAA deferred.

**Impact / recommendation**

None.

---

## Cross-check vs completion report

| Report claim | Review assessment |
|---|---|
| Architecture Source→…→API | **PASS** — matches code |
| Allow-list stations | **PASS** — IDs/names verified |
| Parquet + Postgres catalog | **PASS** in code; **NEEDS EVIDENCE** for live local instance |
| API examples / metadata | **PASS** |
| Tests 28 passed | Not re-executed in this read-only audit (**NEEDS EVIDENCE** if owner requires fresh run); prior session reported 28 passed |
| GOT4.8 inspection only | **PASS** |
| Not deployed / stop before Track B | **PASS** |

---

## Summary table

| ID | Topic | Status |
|---|---|---|
| F1 | Station ID / metadata verification | PASS (coord notes) |
| F2 | Real vs fixture E2E | PASS — fixture-only demonstrated |
| F3 | Conversion / raw preservation | PASS conversion; FAIL raw mm/QC integer retention |
| F4 | Datum / no chart-datum invention | PASS |
| F5 | Storage/catalog/checksums | PASS design; NEEDS EVIDENCE operational store |
| F6 | API validation / metadata | PASS (empty-window / is_synthetic notes) |
| F7 | Attribution / warnings / license | PASS |
| F8 | GOT exclusion / no GOT5.x overclaim | PASS |
| F9 | Scope / no Track B / no deploy | PASS |

---

## Owner decision line

**ACCEPT WITH NON-BLOCKING NOTES**

Suggested owner notes (not implemented by this review):

1. Acknowledge E2E proof is fixture-based until a live acquire is recorded.
2. Decide whether native `sea_level` mm and UHSLC quality integers must be retained.
3. Expose synthetic/fixture provenance on the API.
4. Do not generalize GOT4.8 README findings to GOT5.x; keep GOT ingest unauthorized.

**Stop.** No remediation performed. Awaiting owner decision.
