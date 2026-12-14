# Implementation roadmap

**Document type:** Design proposal / planning  
**Status:** Technical sequence for maintainer review — **does not authorize** the next implementation phase by itself

This roadmap is dependency-aware. Public wording uses **maintainer authorization** and **licensing-verification gates** (not commercial product strategy). Related research: [source inventory](../data/source-inventory.md), [licensing](../data/licensing-and-redistribution.md), [ADRs](../adr/README.md).

## Guiding principle

Ship the **smallest useful end-to-end scientific workflow** before integrating every global dataset.

**Owner decisions (2026-12-02):** Track A (UHSLC) then Track B (EOT20). Both Track A and Track B are **implemented** locally. NOAA adapter deferred. GOT ingest not authorized (GOT4.8 README inspected only; GOT5.x uncleared).

**Owner decision (2026-12-14):** Accept ADR 0013 — Parquet/file-based catalog supersedes ADR 0007 (PostgreSQL catalog). No database server required for the local $0 path.

---

## Phase R1 — Source discovery and licensing verification

| Item | Detail |
|---|---|
| Scope | Maintain inventory/matrix; confirm SEANOE CC deed for EOT20; package notices for GOT; decide first cleared source |
| Deliverables | Updated inventory access dates; written gate outcomes |
| Dependencies | None |
| Acceptance | Each candidate has class 1–6 or UNVERIFIED with evidence URL + date |
| Testing | Documentation-review checklist |
| Complexity | Low–medium |
| Infra | $0 research only |
| Licensing blockers | EOT20 deed confirmation; Indonesian national UNVERIFIED; FES raw mirror; TPXO NC; IOC NC |
| Maintainer gate | Approve first integration target |

## Phase R2 — Minimal API foundation

| Item | Detail |
|---|---|
| Scope | Extend scaffold toward dataset/tide or observation routes returning `501` or fixture-backed shapes; keep health green |
| Deliverables | Proposed schemas in code stubs **only after authorization**; OpenAPI sketches |
| Dependencies | R1 gate for which route family is first |
| Acceptance | Versioned routes documented; no false “live data” claims |
| Testing | Contract tests for health + stub status codes |
| Complexity | Low |
| Infra | Local only |
| Licensing blockers | None if stubs/fixtures synthetic |
| Maintainer gate | Authorize coding beyond docs |

## Phase R3 — Initial provider integration

| Item | Detail |
|---|---|
| Scope | First real adapter (cleared source from R1) |
| Deliverables | Adapter + fixtures + provenance/attribution |
| Dependencies | R1 clearance; R2 schemas |
| Acceptance | One location/station returns scientifically labeled series |
| Testing | Unit + mocked integration; no live CI abuse |
| Complexity | Medium |
| Infra | $0; optional free upstream accounts |
| Licensing blockers | Fail closed if clearance incomplete |
| Maintainer gate | Approve adapter merge |

## Phase R4 — Data acquisition and storage

| Item | Detail |
|---|---|
| Scope | Download/subset pipeline; checksums; catalog tables (Parquet per ADR 0013); SEA-focused storage layout |
| Deliverables | Ingest tooling docs + local schema |
| Dependencies | R3; ADR 0007/0012 |
| Acceptance | Re-run ingest is idempotent; versions recorded |
| Testing | Checksum and catalog state tests |
| Complexity | Medium–high |
| Infra | Local disk (Parquet catalog; no DB server) |
| Licensing blockers | No ingest of UNVERIFIED commercial-redistribution sources into public serve path |
| Maintainer gate | Approve on-disk dataset retention policy |

## Phase R5 — Scientific processing and harmonization

| Item | Detail |
|---|---|
| Scope | Lazy Xarray extract; harmonic synthesis; unit/vertical metadata; product kinds |
| Deliverables | Processing module + validation notes |
| Dependencies | R4 arrays on disk |
| Acceptance | Product kinds cannot be silently mixed; provenance complete |
| Testing | Scientific unit tests with fixtures |
| Complexity | High |
| Infra | $0 local |
| Licensing blockers | Prediction software licenses (e.g. PyFES GPL) separate from data |
| Maintainer gate | Approve methods for public responses |

## Phase R6 — API expansion and performance

| Item | Detail |
|---|---|
| Scope | Stations, nearest-station, sea-level products; caching; window limits |
| Deliverables | Expanded `/api/v1` surface |
| Dependencies | R5 |
| Acceptance | Conventions doc matches behavior; load stays within memory budgets |
| Testing | Contract + performance smoke on SEA samples |
| Complexity | Medium–high |
| Infra | Still $0 |
| Licensing blockers | Per-endpoint license class |
| Maintainer gate | Approve public enablement per dataset |

## Phase R7 — Regional coverage expansion

| Item | Detail |
|---|---|
| Scope | More SEA stations; optional second harmonic model; document gaps honestly |
| Deliverables | Updated SEA coverage page with evidence |
| Dependencies | R6 |
| Acceptance | No “complete coverage” claims without inventory |
| Testing | Station fixture completeness checks |
| Complexity | Medium |
| Infra | Disk growth monitored |
| Licensing blockers | National data still UNVERIFIED until cleared |
| Maintainer gate | Prioritize which countries/stations |

## Phase R8 — Advanced products and external integrations

| Item | Detail |
|---|---|
| Scope | Trends, MSS, reanalysis extracts, optional self-hosted forecast stacks; external commercial composition **outside** domain |
| Deliverables | Product docs + adapters |
| Dependencies | R6–R7; possible new ADRs |
| Acceptance | Product kinds remain honest; $0 or newly authorized budget |
| Testing | Per-product scientific tests |
| Complexity | High |
| Infra | May require new cost authorization |
| Licensing blockers | AVISO bulk rules; NC sources; paid APIs |
| Maintainer gate | Explicit cost + license authorization |

---

## Explicit non-goals of the current documentation phase

- Implementing application code for R2–R8  
- Downloading production datasets  
- Approving any UNVERIFIED source  
- Starting R2 without maintainer authorization  

## Related

- Phase 0.1 completion report (`phase-01-completion-report.md`, excluded from published site)  
- [Storage and processing](../architecture/storage-and-processing.md)
