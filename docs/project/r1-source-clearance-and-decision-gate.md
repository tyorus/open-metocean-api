# R1 — Source Clearance and Maintainer Decision Gate

**Document type:** Private maintainer decision pack (research / review / documentation only)  
**Date:** 2026-12-02  
**Phase:** R1 (after Phase 0.1)  
**Publication:** Excluded from the Zensical public site  
**Authorization:** Does **not** authorize R2+ implementation, dataset downloads, dependency adds, or ADR status changes  

Evidence labels: **Verified**, **Provider claim**, **Engineering recommendation**, **UNVERIFIED**, **Assumption**, **Recommendation** (advisory until owner adopts).

---

## Gate outcome (summary)

| Area | Outcome |
|---|---|
| UHSLC SEA observations | **Licensing cleared** for free use/redistribution with mandatory non-legal / no-warranty warnings (**Verified**) |
| EOT20 constituents | **CC BY 4.0** recorded in **DataCite rightsList** for DOI `10.17882/79489` (SEANOE client) (**Verified**); SEANOE HTML “Licence” field still empty (**Verified**) |
| GOT package notices | **Not inspected** — package README lives inside downloadable tarballs; dataset download is out of R1 boundaries → residual blocker for GOT-first path |
| NOAA CO-OPS | **Cleared** as U.S. public-domain-style reference adapter; not SEA primary (**Verified**) |
| Proposed ADRs 0006/0007/0010/0012 | Still **Proposed** — owner must explicitly accept/reject (statuses **not** changed here) |

### Final gate status

**READY FOR OWNER APPROVAL**

Ready for owner decisions on: (1) Proposed ADRs, (2) first vertical-slice track, (3) acceptance of DataCite CC BY 4.0 as EOT20 clearance despite empty SEANOE HTML field, (4) whether GOT package inspection (download for license read-only) is authorized as a follow-on micro-task before any GOT ingest.

Not ready to start R2 coding until those owner decisions are explicit.

---

## 1. ADR maintainer decision register

Statuses below are **as currently recorded** in `docs/adr/`. This register does **not** change them.

### 1.1 Accepted ADRs (reaffirmation only)

| ADR | Title | Status | Decision (summary) | Technical implications | Dependencies | Conflicts | Recommended maintainer decision |
|---|---|---|---|---|---|---|---|
| 0001 | Modular monolith | Accepted | Single deployable modular monolith | Package boundaries; defer microservices | — | None with Proposed set | **Keep Accepted** |
| 0002 | Python and FastAPI | Accepted | Python 3.12+ / FastAPI / Pydantic v2 | Scaffold already matches | — | None | **Keep Accepted** |
| 0003 | Provider-adapter pattern | Accepted | Upstream I/O behind adapters/ports | License gates at adapter/config | — | Aligns with 0010 | **Keep Accepted** |
| 0004 | `/api/v1` namespace | Accepted | Versioned API + unversioned `/health` | First slice routes under `/api/v1` | — | None | **Keep Accepted** |
| 0005 | Indonesia/SEA geographic priority | Accepted | SEA focus; no hard-coded region lock | Curate SEA fixtures/subsets | — | None with global models | **Keep Accepted** |
| 0008 | Strict $0 initial operating cost | Accepted | No paid APIs/infra/PAYG/trials | Constrains first slice design | — | Constrains 0007 cloud options | **Keep Accepted** |
| 0009 | Domain vs billing separation | Accepted | No billing in scientific domain | Monsun concerns stay outside core | — | None | **Keep Accepted** |
| 0011 | Product-kind honesty | Accepted | Distinct product kinds / vertical refs | Track A ≠ Track B responses | — | None | **Keep Accepted** |

### 1.2 Proposed ADRs (owner gate required)

#### ADR 0006 — Scientific array stack (Xarray / NumPy; NetCDF / Zarr)

| Field | Content |
|---|---|
| Status | **Proposed** |
| Decision | When grid/model processing starts: NumPy + Xarray; NetCDF (+ Zarr when needed); Dask only if justified |
| Implications | Adds scientific deps only when processing work begins; Track B needs this stack |
| Dependencies | Enables 0012; pairs with 0007 (arrays on disk, metadata in DB) |
| Conflicts / inconsistencies | Earlier “later” wording reconciled in Phase 0.1 as deferred **implementation**, not rejection |
| **Recommendation** | **Accept** before Track B coding; optional to accept before Track A if A uses Parquet/CSV only |

#### ADR 0007 — PostgreSQL for catalog and metadata

| Field | Content |
|---|---|
| Status | **Proposed** |
| Decision | When persistence starts: PostgreSQL for catalog/stations/ingest/provenance; PostGIS only if needed |
| Implications | Local Postgres OK under $0; arrays stay on filesystem |
| Dependencies | Compatible with 0008, 0012 |
| Conflicts | Prior “defer SQL until justified” — Phase 0.1 argues catalog is justified before bulk serving |
| **Recommendation** | **Accept** for R4; for first demo, allow **file-backed catalog** interim if owner wants zero Postgres until R4 (**Assumption**: interim is temporary) |

#### ADR 0010 — Prefer direct datasets over pure API proxying

| Field | Content |
|---|---|
| Status | **Proposed** |
| Decision | Prefer acquiring/processing open datasets; HTTP adapters OK for API-native sources (e.g. NOAA) |
| Implications | UHSLC ERDDAP extract + local store fits; EOT20/GOT NetCDF fits; Open-Meteo free API not core path |
| Dependencies | Aligns with 0003, 0008, 0012 |
| Conflicts | None material |
| **Recommendation** | **Accept** |

#### ADR 0012 — Initial storage and processing for $0 environments

| Field | Content |
|---|---|
| Status | **Proposed** |
| Decision | Local FS; NetCDF/Zarr/Parquet; Postgres catalog when persistence starts; lazy Xarray; SEA subsets; on-demand compute; no dual full global mirrors |
| Implications | Defines R3–R5 shape under $0 |
| Dependencies | Assumes 0006–0008, 0010 |
| Conflicts | None if 0006/0007 accepted together |
| **Recommendation** | **Accept** together with 0006 and 0007 |

### 1.3 Cross-ADR notes

- **0006 + 0007 + 0012** form one storage/processing cluster; accepting one without the others creates ambiguity.  
- **0010** does not forbid NOAA HTTP for a reference adapter.  
- **0008** forbids paid cloud Postgres and paid APIs for the initial path.  
- No ADR grants Monsun redistribution rights.

---

## 2. Source clearance evidence report

Access date for R1 primary fetches: **2026-12-02**.

### 2.1 UHSLC (JASL Research Quality / Fast Delivery)

| Item | Evidence |
|---|---|
| Access | Free ERDDAP / OPeNDAP / station pages; no API key (**Verified**) |
| License text (RQ hourly) | `license` attribute on `global_hourly_rqds`: data may be used and redistributed for free; **not intended for legal use**; no warranty (**Verified**, UHSLC ERDDAP `.das`, 2026-12-02) |
| Citation | Caldwell et al. / NCEI Accession 0019568 DOI `10.7289/V5V40S7W` (**Verified**, UHSLC datainfo) |
| SEA stations | Indonesia examples include Jakarta (161), Surabaya (160), Benoa (163), Cilacap (162), Ambon (133), Padang (107), Bitung (33), Sabang (123), plus others; also Singapore / Philippines stations in same RQ stream (**Verified**, UHSLC station pages + ERDDAP subset / JASL table) |
| Format | Hourly/daily NetCDF / CSV / `.dat`; `sea_level` in **millimeters**; `reference_datum` field present (**Verified**, `.das`) |
| Classification | Class **2**-like open redistribution with mandatory disclaimers |
| Commercial redistribution via OSS API | Allowed by stated ERDDAP license text, with non-legal / no-warranty warnings (**Verified** text; not legal advice) |
| Blockers | Must surface “not for legal/navigation use” on every response; datum is station-specific (`station zero` etc.) — do not invent chart datum |

### 2.2 EOT20 (SEANOE DOI 10.17882/79489)

| Item | Evidence |
|---|---|
| Landing page | https://www.seanoe.org/data/00683/79489/ — open-access NetCDF ~2 GB; **Licence HTML section empty** (**Verified**, 2026-12-02) |
| DataCite DOI metadata | `rightsList`: **Creative Commons Attribution 4.0 International**; `rightsUri` `https://creativecommons.org/licenses/by/4.0/legalcode`; `rightsIdentifier` `cc-by-4.0`; client `euvi.seanoe` (**Verified**, `https://api.datacite.org/dois/10.17882/79489`, 2026-12-02) |
| Paper | ESSD article under CC BY 4.0; points data DOI to SEANOE (**Verified**, paper PDF / landing) |
| Deed | CC BY 4.0 legal code permits reproduce/Share and Adapted Material worldwide, including commercial use, with attribution (**Verified**, creativecommons.org legalcode) |
| Classification | Class **2 Open data** under DataCite-registered CC BY 4.0 |
| Residual | Human-visible SEANOE “Licence” UI still blank — cosmetic/process risk, not contradictory metadata |
| **Recommendation** | Treat EOT20 as **license-cleared for Track B** if owner accepts DataCite rightsList as authoritative publisher metadata |

### 2.3 GOT (NASA GSFC)

| Item | Evidence |
|---|---|
| Distribution | Public tar.gz models listed on https://earth.gsfc.nasa.gov/geo/data/ocean-tide-models (GOT4.8, GOT4.10c, GOT5.5, GOT5.5D, GOT5.6) with associated readme/software (**Verified**, page text) |
| NASA ESDIS guidance | NASA-sponsored ESDIS content generally not copyrighted / often CC0 unless marked; acknowledge NASA; no endorsement (**Verified**, Earthdata data-use guidance, 2026-12-02) |
| Package README / in-tarball notices | **Not inspected** — R1 forbids dataset download; no separate published README URL found with license text (**UNVERIFIED** package-specific) |
| Classification | Provisionally Class **2** under NASA norms; **package notice confirmation outstanding** |
| Blockers | Cannot clear GOT-first path until package notices are read (requires owner-authorized download-for-inspection or published README mirror) |

### 2.4 NOAA CO-OPS

| Item | Evidence |
|---|---|
| Access | Public HTTPS Data API / Metadata API; no key for typical public products (**Verified**) |
| Reuse | NOS disclaimer: information on government servers is in the **public domain** unless annotated otherwise; may be used freely; do not modify then present as official government material; attribution requested (**Verified**, tidesandcurrents disclaimers, 2026-12-02) |
| Coverage | Primarily U.S. / affiliated — **not** Indonesia primary (**Verified**) |
| Role | Reference adapter / contract tests / product-kind examples |
| Classification | Class **2** |

### 2.5 Explicit non-candidates for first commercial-redistribution E2E

| Source | Why excluded now |
|---|---|
| Open-Meteo free API | Non-commercial SaaS terms |
| IOC SLSMF | Non-commercial policy |
| TPXO | NC free / paid commercial |
| FES unmodified grid mirror | CNES authorization required for bulk raw redistribution |
| Indonesian national direct APIs | UNVERIFIED redistribution contracts |

---

## 3. UHSLC / EOT20 / GOT / NOAA comparison

| Criterion | A UHSLC | B EOT20 | C GOT | D NOAA CO-OPS |
|---|---|---|---|---|
| Licensing / redistribution | Cleared (free redistribute; not legal) | CC BY 4.0 via DataCite; HTML blank | NASA norms; **package UNVERIFIED** | Public domain norms |
| Commercial-use conditions | Allowed by license text + disclaimers | Allowed under CC BY 4.0 + attribution | Likely OK if unmarked NASA data | Allowed; no false “official NOS” presentation |
| Indonesia / SEA coverage | **Strong** station set | Lat coverage yes; coastal skill TBD | Global; coastal skill TBD | **Weak** (non-SEA) |
| Downloadable availability | Yes (ERDDAP/FTP) | Yes (SEANOE open access) | Yes (GSFC tars) | Live HTTPS API |
| Format / structure | Station time series mm; NetCDF/CSV | 1/8° NetCDF constituents (~2 GB) | Tar grids / NetCDF variants | JSON/XML API products |
| Acquisition complexity | Low–medium (subset by station) | Medium (2 GB once; then subset) | Medium (multi-file tar) | Low (HTTP) |
| Processing complexity | Low (normalize units/datum/provenance) | High (interpolate + harmonic synthesis) | High (same family) | Low–medium |
| Scientific validation | Continuity/QC flags; compare nearby stations | Compare predictions vs UHSLC residuals carefully (different product kinds) | Same | Gold-standard U.S. tests |
| Storage ($0) | Small for curated SEA set | ~2 GB global or SEA subset extract | Model-dependent hundreds of MB–GB | Optional cache only |
| API complexity | Medium (stations + series) | Higher (prediction params + provenance) | Higher | Medium (good reference) |
| Testing feasibility | High with fixtures | Medium (synthetic constituents fixtures first) | Medium | High |
| First E2E demo suitability | **Best for Track A** | **Best cleared Track B candidate** | Blocked until package notice | Best **reference**, not SEA demo |

---

## 4. First vertical slice recommendation

### Recommendation (**Engineering recommendation**)

1. **First end-to-end public scientific demo (Track A):** curated **UHSLC Research Quality hourly** observations for a small Indonesia/SEA station set (e.g. Jakarta, Surabaya, Benoa, Singapore Keppel/Tanjong Pagar, Manila), served as `product_kind=observation` with UHSLC license warnings and Caldwell citation.  
2. **Parallel / immediate-next harmonic path (Track B):** **EOT20** point harmonic predictions after owner accepts DataCite CC BY 4.0 clearance; keep product kind `harmonic_prediction` strictly separate from observations.  
3. **NOAA CO-OPS:** implement as **non-SEA reference adapter** for adapter-pattern tests (optional same milestone or immediately after UHSLC).  
4. **GOT:** do **not** select as first harmonic source until package README/license notice is inspected under an owner-authorized micro-task.

### Why UHSLC first

- License text is explicit and primary.  
- SEA stations exist and are enumerable without inferring coverage.  
- Avoids harmonic-synthesis dependency and ADR 0006 urgency for the first demo.  
- Exercises provenance, product-kind honesty, SEA priority, and adapter pattern under $0.  
- Long-term reuse: observation path remains needed even after harmonics ship.

### Why not EOT20-only first

- Higher processing complexity and dependency on array stack ADR acceptance.  
- Still a residual UI blank on SEANOE (mitigated by DataCite).  
- Predictions without local observation validation invite over-claiming coastal skill.

### Effort vs reuse

| Track | Relative effort to first demo | Long-term reuse |
|---|---|---|
| A Observations (UHSLC) | Lower | High (always needed) |
| B Harmonic (EOT20) | Higher | High (core tide prediction) |
| GOT-first | Blocked | High after clearance |
| NOAA-only | Lowest | Medium (tests); low SEA product value |

---

## 5. Track A — Observational data (specification)

**Source → Acquisition → Validation → Normalization → Storage → API**

### Minimal required functionality

- List curated SEA UHSLC stations (static allow-list initially).  
- Return hourly `water_level_observed` series for one station + time window.  
- Attach provenance, attribution, license URL/text, warnings (`not for legal/navigation use`).  
- Refuse mixing with harmonic predictions in one series.

### Data structures (canonical)

- Station: `uhslc_id`, name, country, lat/lon WGS84, `reference_datum` as provided, gloss/ssc ids if present.  
- Series: `product_kind=observation`, variable `water_level_observed`, unit `m` (convert from mm), UTC times, nullable gaps, quality if present.  
- Provenance: provider=`uhslc`, dataset=`global_hourly_rqds` (or FD if used), retrieval timestamp, license summary, citation DOI.

### Provider adapter responsibilities

- ERDDAP query/subset for allow-listed stations only.  
- Unit conversion mm→m.  
- Map native fields → domain; never invent chart datum.  
- Enforce license warning strings.

### Processing workflow

1. Acquire station metadata + windowed hourly series.  
2. Validate range, monotonic time, fill values.  
3. Normalize to canonical series envelope.  
4. Persist optional local Parquet/NetCDF extract + catalog row (when persistence authorized).  
5. Serve via API.

### Storage ($0)

- Local filesystem extracts for curated stations (MB-scale).  
- Catalog: file JSON initially **or** local PostgreSQL if ADR 0007 accepted.  
- No cloud object storage.

### Proposed endpoints (design; not implemented)

- `GET /api/v1/stations` (UHSLC curated subset)  
- `GET /api/v1/sea-level/observations?station_id=&start=&end=`  
- Existing health routes unchanged  

### Scientific test cases

- Jakarta / Benoa series converts to metres and UTC.  
- Response includes non-legal warning and Caldwell citation.  
- Incompatible request combining observation + harmonic in one series is rejected.  
- Unknown station id → 404.

### Acceptance criteria

- One SEA station returns labeled observation series with complete provenance.  
- No live claim of navigation/legal grade.  
- Works offline from local fixtures in CI (mocked/fixture mode).  
- $0 local-only.

---

## 6. Track B — Harmonic tidal prediction (specification)

**Source → Acquisition → Constituent Processing → Harmonic Prediction → Validation → API**

### Minimal required functionality

- Load EOT20 ocean-tide constituents (after clearance acceptance).  
- Extract nearest / interpolated constituents at a lat/lon in SEA.  
- Synthesize `tidal_elevation` time series for a UTC window.  
- Return `product_kind=harmonic_prediction` with model name, constituent list, vertical reference honesty (`msl_model` / unknown — **not** chart datum), CC BY attribution + DOI.

### Data structures

- Constituent set: name, amplitude, phase, phase convention if known.  
- Prediction series: `tidal_elevation`, unit `m`, UTC, provenance to EOT20 DOI + paper.  
- Explicit warnings: coastal skill limited; not navigation; not total water level / surge.

### Provider adapter responsibilities

- Read NetCDF atlases; select ocean (not corrupted old version).  
- Spatial interpolation policy documented (nearest vs bilinear).  
- License/attribution enforcement (CC BY 4.0).

### Processing workflow

1. Acquire EOT20 final open-access package (only after owner authorizes download in R2/R3).  
2. Optional SEA subset / point extract cache.  
3. Harmonic synthesis for request window.  
4. Validate amplitude sanity vs literature ranges; optional compare to UHSLC **only as residual analysis**, never as identity of product kinds.  
5. Serve predictions.

### Storage ($0)

- Keep single global NetCDF or derived SEA point cache on local disk (~2 GB worst case).  
- Do not dual-mirror FES+EOT20.  
- Catalog entries for model version + checksum.

### Proposed endpoints (design; not implemented)

- `GET /api/v1/datasets` (include `eot20`)  
- `GET /api/v1/tides/predictions?lat=&lon=&start=&end=`  
- Optional later: `GET /api/v1/tides/constituents?lat=&lon=`

### Scientific test cases

- Known deep-ocean point yields finite M2-dominated series.  
- Response product_kind is `harmonic_prediction`, not `observation`.  
- Attribution includes SEANOE DOI + CC BY 4.0 notice.  
- Chart-datum request without authority data → explicit unsupported / unknown.

### Acceptance criteria

- Point prediction for one SEA coastal city with full provenance.  
- ADR 0006/0011 respected.  
- Fixture-based unit tests without network in CI.  
- $0 local-only.

### Dependencies to accept before Track B coding

- Owner accepts EOT20 DataCite CC BY 4.0 clearance.  
- Owner accepts ADR **0006** (and preferably **0012**).  
- Harmonic synthesis library choice deferred to R2/R5 authorization (may be internal implementation or an OSS library — license compatibility with AGPL must be reviewed then).

---

## 7. Cost and infrastructure revalidation ($0)

| Item | R1 assessment |
|---|---|
| UHSLC ERDDAP | Free |
| EOT20 SEANOE download | Free open access |
| GOT GSFC download | Free (when authorized) |
| NOAA CO-OPS API | Free |
| Local disk for SEA extracts / one tide model | Compatible |
| Local PostgreSQL | Compatible if ADR 0007 accepted |
| CI / GitHub Pages docs | Existing free tier |
| Paid APIs, PAYG cloud, paid DB, paid trials | **Forbidden** under ADR 0008 |
| Preemptive multi-region cloud | **Not introduced** |

**Recommendation:** Develop with local venv + optional local Postgres; fixture mode for CI; no new infrastructure services in R1–R3 beyond what ADR 0007 requires locally.

---

## 8. Revised R1 acceptance checklist

| # | Criterion | Status |
|---|---|---|
| 1 | ADRs 0001–0012 reviewed into decision register | **Done** (this doc) |
| 2 | Proposed ADRs 0006/0007/0010/0012 left unchanged pending owner | **Done** |
| 3 | UHSLC license + SEA station evidence captured from primary sources | **Done** |
| 4 | EOT20 CC version/deed captured from authoritative metadata | **Done** (DataCite CC BY 4.0); SEANOE HTML still empty |
| 5 | GOT package license notices inspected | **Not done** (download boundary) |
| 6 | NOAA CO-OPS reuse terms captured | **Done** |
| 7 | Track A and Track B specs written | **Done** |
| 8 | First vertical slice recommendation written | **Done** |
| 9 | $0 revalidated | **Done** |
| 10 | No application code / deps / downloads / ADR status flips | **Done** |
| 11 | Private maintainer doc; no Monsun redistribution grant | **Done** |
| 12 | Owner explicit approvals recorded | **Pending** |

---

## 9. Outstanding licensing and technical blockers

1. **GOT in-package README/license** — blocked without authorized inspection download.  
2. **SEANOE HTML Licence field empty** — mitigated by DataCite; owner should formally accept DataCite as sufficient.  
3. **Harmonic synthesis implementation license** (future) — AGPL compatibility review when choosing libraries.  
4. **UHSLC datum** — station zero / local references; chart datum not available → API must not invent it.  
5. **Indonesian national agency redistribution** — still UNVERIFIED; out of first slice.  
6. **Proposed ADRs** — not binding for implementation until accepted.  
7. **Persistence choice for first demo** — Postgres now vs file catalog interim.

---

## 10. Explicit owner decisions required

Reply with decisions on each item (Approve / Reject / Defer + notes):

| ID | Decision |
|---|---|
| D1 | ADR **0006** (Xarray/NumPy/NetCDF/Zarr) — Accept / Reject / Defer |
| D2 | ADR **0007** (PostgreSQL catalog) — Accept / Reject / Defer; if Defer, allow file catalog for first demo? |
| D3 | ADR **0010** (prefer direct datasets) — Accept / Reject / Defer |
| D4 | ADR **0012** ($0 storage/processing) — Accept / Reject / Defer |
| D5 | First E2E track — **Track A UHSLC** / Track B EOT20 / both sequenced A→B / other |
| D6 | Accept **DataCite CC BY 4.0** as EOT20 clearance despite empty SEANOE HTML Licence field? Yes / No |
| D7 | Authorize a **GOT package license-inspection download** (readme only; no ingest yet)? Yes / No |
| D8 | Include **NOAA CO-OPS** reference adapter in the first coding authorization? Yes / No / Later |
| D9 | Authorize **R2** coding after D1–D8? Yes / No (required before any implementation) |

---

## 11. Governance / documentation notes

- Software: AGPL-3.0-or-later (repository `LICENSE`).  
- Documentation: CC BY 4.0 policy preserved for public docs.  
- Datasets: retain provider licenses; this pack does **not** grant Monsun.io commercial redistribution rights.  
- Hosted service terms: separate; out of scope here.  
- Public reusable science/provider pages were **not** rewritten in this R1 pass; update `licensing-and-redistribution.md` only after owner accepts D6 (recommended follow-on docs chore).

---

## 12. Stop condition

**READY FOR OWNER APPROVAL**

Awaiting explicit owner responses to **D1–D9**. Do not start R2 or download datasets until authorized.
