# Licensing and redistribution matrix

**Document type:** Research summary for design  
**Research access date:** 2026-12-02 (owner R2-A updates); NOAA/GOT revisit 2026-12-15  
**Integration status:** UHSLC RQ hourly observations may be served locally/API for the R2-A allow-list with mandatory warnings. EOT20 harmonic predictions may be served from a local subset. Acceptance of evidence for UHSLC and EOT20 does **not** approve every inventory dataset.

This page is the authoritative **design-time** licensing matrix for tides and sea-level sources. Per-dataset detail lives in the [source inventory](source-inventory.md). The short [provider catalog](provider-catalog.md) summarizes candidates only.

## Classification scheme

| Class | Meaning |
|---|---|
| 1 | Open-source **software** |
| 2 | Open **data** (use/share/adapt including commercial under stated open terms) |
| 3 | Publicly accessible data with **restricted** licensing (e.g. no bulk mirror) |
| 4 | Free access with **non-commercial** conditions |
| 5 | Requires **registration** or authentication (orthogonal to 2–4/6) |
| 6 | **Paid** access required for the intended use |

A source may carry multiple classes (example: Open-Meteo free API = 4+5-or-none; data = 2; server = 1).

**Rule:** Never classify a dataset as commercially reusable without authoritative primary evidence. If unclear → **UNVERIFIED**.

## Matrix (summary)

| Source | Classes | Commercial reuse of data | Redistribute via public API | Attribution | Blocker notes |
|---|---|---|---|---|---|
| EOT20 (SEANOE) | 2 | Yes under CC BY 4.0 (DataCite rightsList; owner-accepted 2026-12-02) | Yes with attribution | DOI + paper | Track B local SEA subset / fixture serving; SEANOE HTML Licence may still be empty |
| GOT (NASA GSFC) | 2-like (NASA open distribution) | Generally yes under NASA open-data norms | Hold until package notice cleared | Acknowledge NASA / Ray | GOT4.8 README inspected 2026-12-02; GOT5.5/5.5D/5.6 listed on GSFC page 2026-12-15 but **package README not separately inspected** — **ingest still unauthorized** |
| UHSLC | 2-like | Redistribution allowed per ERDDAP license text | Yes (not for legal/nav use) | Caldwell et al. / NCEI DOI | **R2-A allow-list integrated**; not legal-grade |
| NOAA CO-OPS | 2 | Yes (public domain unless annotated otherwise) | Yes for public products with attribution | NOS attribution requested | Cleared for **future adapter** work 2026-12-15; U.S.-centric; not Indonesia primary |
| CMEMS | 2 + 5 | Yes under licence | Yes with credits/DOIs | Mandatory CMEMS credit | Free account; keep records |
| GEBCO | 2 (public domain + conditions) | Yes | Yes | Required acknowledgement | Not for navigation |
| FES2022 elevations | 3 + 5 | Yes (AVISO) | **Raw unmodified grids: no** without CNES auth; derived OK | CNES/AVISO + DOI | Prefer point extracts / derived products |
| FES2022 currents | 4 + 5 | No (NC / scientific on demand) | No | — | Not generally distributed |
| AVISO+ altimetry | 3 + 5 | Yes with conditions | No bulk unmodified mirror | Required | Same AVISO license family |
| Open-Meteo **data** | 2 | Yes (CC BY 4.0) | Yes with attribution | Required link | Distinct from SaaS terms |
| Open-Meteo **free API** | 4 | No | N/A (SaaS terms) | — | Rate limits; paid or self-host for commercial |
| Open-Meteo **server** | 1 | AGPLv3 self-host | N/A | AGPL obligations | $0 self-host possible |
| TPXO | 4 + 5 / 6 | Free NC only; commercial paid | NC only unless licensed | Egbert & Erofeeva 2002 | Commercial friction |
| DTU10 / DTU23 | 4 | Research / CC BY-NC | No for commercial | Provider citation | NC |
| HAMTIDE | UNVERIFIED (+ open access) | UNVERIFIED | UNVERIFIED | Acknowledge ICDC | Need license text |
| PSMSL | 3 | Contact PI before commercial (mirror metadata) | Caution | Required dataset + paper cite | Means only |
| IOC SLSMF | 4 (+ 5 for API) | **No** | No commercial | DOI 10.14284/482 | Contact originators for commercial |
| Indonesian national (BIG/Pushidrosal/BMKG direct) | UNVERIFIED | UNVERIFIED | UNVERIFIED | Agency-specific | No verified redistributable API contract |

## Revisits of prior Phase 0 questions

### EOT20

- **Previous:** SEANOE licence unresolved.  
- **2026-12-02:** Open access NetCDF confirmed on SEANOE. Licence UI field empty in fetch. DataCite `rightsList` records **CC BY 4.0** for DOI `10.17882/79489`.  
- **Owner acceptance (R2-A):** DataCite CC BY 4.0 clearance **accepted** for Track B planning.  
- **Status:** Cleared and **implemented in Track B** as local harmonic predictions with mandatory attribution.

### Open-Meteo

- **Confirmed:** Free hosted API is **non-commercial** with rate limits ([terms](https://open-meteo.com/en/terms)). API **data** under **CC BY 4.0** ([license](https://open-meteo.com/en/license)). Server **AGPLv3**.  
- **Implication:** Free API ≠ commercial redistribution path. Self-host or paid customer API for commercial SaaS. Under project **$0** constraint, only non-commercial prototyping or self-host AGPL path are in scope.

### FES / AVISO

- **Confirmed (plain-language Issue 20 + product page):** Elevations/loading usable commercially with attribution; **do not mass-republish unmodified originals** via portal/API/cloud without CNES approval. FES2022 currents NC / limited distribution. Registration required.  
- **Implication:** Integration designs must prefer **on-demand prediction / derived series**, not wholesale grid mirroring, unless CNES authorizes.

### TPXO

- **Confirmed:** Non-commercial free with registration; commercial use separate.  
- **Implication:** Not a default source for a commercially redistributing open API without paid license.

### Indonesian data

- **Confirmed:** BMKG and other agencies contribute NRT stations via IOC SLSMF (IOC policy: **non-commercial**). BMKG open-data portal exists (ODIS catalogue) but **does not** by itself prove redistributable tide API rights.  
- **Status:** **UNVERIFIED** for national product redistribution; fail closed.

### NOAA CO-OPS (2026-12-15)

- **Primary sources:** [CO-OPS disclaimers](https://tidesandcurrents.noaa.gov/disclaimers.html); [CO-OPS Data Retrieval API](https://api.tidesandcurrents.noaa.gov/api/prod/) (accessed 2026-12-15).  
- **Finding:** Information on government servers is in the **public domain** unless specifically annotated otherwise and may be used freely; NOS requests attribution when material is reproduced; do not modify content and present it as official government material; preliminary/raw products require caution.  
- **API notes:** Public HTTPS JSON/XML/CSV; no API key for typical public endpoints; per-request length limits apply.  
- **Gate outcome:** Class **2** for typical public products. **Adapter coding is license-cleared** as a U.S. reference/validation source. Not a primary Indonesia/SEA observation network.  
- **Status:** Cleared for implementation; **adapter not yet coded**.

### GOT 5.x (2026-12-15)

- **Listing:** GSFC [Ocean Tide Models](https://earth.gsfc.nasa.gov/geo/data/ocean-tide-models) currently lists GOT4.8, GOT4.10c, GOT5.5, GOT5.5D, GOT5.6 (accessed 2026-12-15).  
- **Hold:** GOT4.8 README inspection (2026-12-02) must **not** be generalized to GOT5.x. No GOT5.x package README was inspected in this revisit.  
- **Status:** **Ingest unauthorized** until a specific GOT5.x (or chosen package) README/notice is inspected and recorded.

## Redistribution checklist (mandatory before enabling a public response path)

For each dataset and intended use (learning / proxy / cache / commercial redistribute):

1. Is the **intended use** covered by the license class?  
2. Is **API proxying** of upstream HTTP allowed?  
3. Is **caching** allowed and for how long?  
4. Are **derived products** distributable?  
5. Is **commercial** redistribution allowed?  
6. Exact **attribution** text / DOI / link requirements?  
7. Is a **separate agreement** (CNES, ModEM, national agency, PSMSL PI) required?  
8. Are **vertical datum / navigation** disclaimers required?  
9. Access date of license verification recorded?

Fail closed if any item is UNVERIFIED for the intended use.

## Software vs data

| Layer | This project | Upstream |
|---|---|---|
| Open Metocean API code | AGPL-3.0-or-later | — |
| Upstream scientific data | — | Publisher terms (this matrix) |
| Upstream forecast SaaS | — | Distinct from data licence (Open-Meteo) |

AGPL on this repository **never** overrides upstream data restrictions.
