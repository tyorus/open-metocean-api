# Phase 0.1 completion report — Open Tides & Sea-Level Ecosystem and Processing Strategy

**Document type:** Research and architecture completion report  
**Date:** 2026-12-02  
**Scope:** Documentation, research, and architecture only  
**Publication:** Excluded from the Zensical public site (maintainer review artifact)  
**Authorization:** This report does **not** authorize implementation phases R2–R8

Evidence labels: **Verified**, **Provider claim**, **Engineering recommendation**, **UNVERIFIED**, **Assumption**.

---

## 1. Executive summary

Phase 0.1 expanded the repository from a five-provider research sketch into a broader tides/sea-level **source inventory**, **licensing matrix**, **Indonesia/SEA coverage** assessment, **storage/processing architecture**, deepened **scientific data model** and **API proposals**, reintroduced **ADRs**, and published a **technical roadmap**.

Key verified outcomes:

- **Open-Meteo** free API remains **non-commercial**; data CC BY 4.0; server AGPL (**Verified**, 2026-12-02).  
- **FES2022** elevations usable commercially under AVISO License Issue 20 with attribution, but **bulk unmodified redistribution** via public API/portal requires CNES authorization (**Verified**).  
- **TPXO** remains non-commercial free / commercial paid (**Verified**).  
- **IOC SLSMF** forbids commercial use (**Verified**).  
- **CMEMS** and **GEBCO** offer strong open redistribution paths with attribution (**Verified**).  
- **UHSLC** permits free redistribution with legal-use disclaimer (**Verified**).  
- **EOT20** is open-access on SEANOE; CC-BY appears in harvested metadata, but SEANOE HTML Licence field was empty in fetch → **confirm deed** before calling commercially cleared (**Verified** open access; **residual confirmation** on licence deed).

**Engineering recommendation:** First useful E2E after maintainer gates = SEA-focused **UHSLC observations** and/or **EOT20/GOT harmonic predictions**, not TPXO/IOC commercial redistribution, not Open-Meteo free API for commercial hosts, and not FES raw grid mirroring.

No application code, dependencies, downloads, or deploys were performed in this phase.

---

## 2. Complete source inventory

See [`docs/data/source-inventory.md`](../data/source-inventory.md).

Categories covered: harmonic models (EOT20, FES, TPXO, GOT, DTU, HAMTIDE), gauges (PSMSL, UHSLC, IOC, NOAA, Indonesian agencies), altimetry (CMEMS, AVISO+, NASA), reanalysis/climate (CMEMS-focused), supporting (GEBCO, geoid/VLM/DEM/pressure placeholders), plus Open-Meteo as HTTP SaaS.

---

## 3. Licensing and redistribution assessment

See [`docs/data/licensing-and-redistribution.md`](../data/licensing-and-redistribution.md).

| Source | Verdict (2026-12-02) |
|---|---|
| EOT20 | Open-data candidate (CC-BY harvest); confirm SEANOE deed |
| GOT | Open under NASA norms; confirm package notice |
| UHSLC | Redistributable free; not legal/nav |
| NOAA CO-OPS | Public information norms |
| CMEMS | Open licence + credits + free account |
| GEBCO | Public domain + acknowledgement; not navigation |
| FES2022 elevations | Commercial OK; no unauthorized bulk raw mirror |
| FES2022 currents | Non-commercial / limited |
| Open-Meteo free API | Non-commercial SaaS |
| TPXO / DTU NC | Non-commercial barriers |
| IOC SLSMF | Non-commercial |
| Indonesian national direct | **UNVERIFIED** |

---

## 4. Indonesia and Southeast Asia coverage assessment

See [`docs/data/indonesia-southeast-asia-coverage.md`](../data/indonesia-southeast-asia-coverage.md).

Global models cover Indonesian latitudes; coastal chart-datum products and a license-cleared national redistributable API were **not** established. IOC carries BMKG and other Indonesian NRT stations under NC policy. Do not claim complete coverage.

---

## 5. Proposed data engineering architecture

See [`docs/architecture/storage-and-processing.md`](../architecture/storage-and-processing.md).

Provider adapters → acquisition (resume, checksum, version) → lazy Xarray processing → PostgreSQL catalog + NetCDF/Zarr/Parquet arrays → FastAPI `/api/v1`.

---

## 6. Scientific data harmonization strategy

See [`docs/data/scientific-data-model.md`](../data/scientific-data-model.md) and [ADR 0011](../adr/0011-product-kind-honesty.md).

Distinct product kinds for observations, harmonic predictions, SLA, absolute sea level, MSS, trends, reanalysis, forecasts. UTC; WGS84; explicit vertical references; provenance + license fields mandatory.

---

## 7. Storage and processing recommendations

| Topic | Recommendation |
|---|---|
| Memory | Lazy open; subset before materialize |
| Dask | Only when justified |
| Disk | SEA subsets; avoid dual full global mirrors |
| Compute | On-demand first; precompute later with evidence |
| Catalog | PostgreSQL when persistence starts ([ADR 0007](../adr/0007-postgresql-catalog.md)) |

---

## 8. Proposed unified API design

See [`docs/api/overview.md`](../api/overview.md) and [`docs/api/conventions.md`](../api/conventions.md).

Proposed: health, datasets, tides/predictions, sea-level/observations, sea-level/products, stations, nearest-station — all proposals except implemented health.

---

## 9. Cost and infrastructure assessment ($0)

| Item | Assessment |
|---|---|
| Docs/CI on GitHub free tier | Compatible |
| Local Postgres + disk | Compatible |
| Free upstream accounts (CMEMS, etc.) | Compatible if truly free |
| Open-Meteo paid API / TPXO commercial / paid cloud | **Out of scope** without new authorization |
| FES registration | Free account OK; redistribution rules still bind |

---

## 10. Revised implementation roadmap

See [`docs/project/implementation-roadmap.md`](implementation-roadmap.md) phases R1–R8. Next technical step after maintainer review is **R1 gate completion** (confirm EOT20 deed / pick first cleared source), then **explicit authorization** before R2 coding.

---

## 11. ADRs created or modified

Created under [`docs/adr/`](../adr/README.md): 0001–0012 (none previously in committed tree).  
**Accepted:** 0001–0005, 0008–0009, 0011.  
**Proposed:** 0006, 0007, 0010, 0012.

Conflicts reconciled: deferred persistence/array wording vs intended PostgreSQL/Xarray/NetCDF/Zarr — documented as deferred **implementation**, not rejection.

---

## 12. Unresolved questions and licensing blockers

1. EOT20 exact Creative Commons deed URL/version on SEANOE UI  
2. Indonesian BIG/Pushidrosal/BMKG redistribution contracts for non-IOC paths  
3. HAMTIDE commercial redistribution terms beyond “unrestricted access”  
4. Whether CNES would authorize any public derived-API pattern for FES (ask before assuming)  
5. PSMSL commercial use — contact PI per mirror metadata  
6. Package-specific GOT readme restrictions if any  
7. Maintainer choice of first integration target (UHSLC vs EOT20 vs GOT vs NOAA reference)

---

## 13. Documentation changes

| Path | Change |
|---|---|
| `docs/data/source-inventory.md` | Created |
| `docs/data/licensing-and-redistribution.md` | Created |
| `docs/data/indonesia-southeast-asia-coverage.md` | Created |
| `docs/data/provider-catalog.md` | Updated |
| `docs/data/scientific-data-model.md` | Expanded |
| `docs/architecture/storage-and-processing.md` | Created |
| `docs/architecture/overview.md`, `core-engine.md` | Cross-links / stack notes |
| `docs/processing/overview.md` | Cross-links |
| `docs/api/overview.md`, `conventions.md` | Expanded |
| `docs/getting-started/overview.md` | Intended stack reconciled |
| `docs/adr/*` | Created |
| `docs/project/implementation-roadmap.md` | Created |
| `docs/project/phase-01-completion-report.md` | Created (site-excluded) |
| `docs/index.md`, `zensical.toml`, `README.md`, `docs/development/testing.md` | Updated in closing pass |

Preserved: AGENTS.md, `.agents/skills/`, CONTRIBUTING AI disclosure, Cursor-optional stance. Private `docs/analysis.md` unchanged in purpose (still excluded).

---

## 14. Testing and validation performed

| Check | Result |
|---|---|
| Application/unit tests run for new features | N/A (no code changes intended) |
| Primary-source fetches for key licenses | Performed 2026-12-02 (SEANOE, Open-Meteo terms/license, AVISO FES + plain-language license, TPXO, CMEMS licence, GEBCO terms, GSFC GOT, IOC disclaimer, UHSLC/PSMSL secondary+primary pages) |
| Documentation-review skill checklist | Performed in closing pass |
| Dataset downloads | **Not** performed (boundary) |

---

## 15. Explicit recommendations for the next phase

1. Maintainer confirms or rejects Proposed ADRs 0006, 0007, 0010, 0012.  
2. Complete EOT20 SEANOE licence deed confirmation (R1).  
3. Select first cleared integration target; authorize **R2** coding explicitly.  
4. Do **not** enable Open-Meteo free API, IOC SLSMF, or TPXO for commercial redistribution paths.  
5. Do **not** mirror FES unmodified grids publicly without CNES authorization.  
6. Keep Monsun commercial concerns out of public scientific docs.

**Stop.** Awaiting owner/maintainer review and explicit authorization before implementation.
