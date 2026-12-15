# Provider catalog

**Document type:** Research summary for design  
**Research access date:** 2026-12-02 (revised; prior pass 2026-05-01)  
**Integration status:** UHSLC Research Quality hourly observations are integrated for an R2-A SEA allow-list only. Other providers remain research candidates.

This catalog is the **short comparison entry point**. Full per-dataset records: [source inventory](source-inventory.md). Licensing classes and blockers: [licensing and redistribution](licensing-and-redistribution.md). Regional focus: [Indonesia and Southeast Asia coverage](indonesia-southeast-asia-coverage.md). Acquisition workflow: `open-metocean acquire-uhslc` (guide: `docs/development/uhslc-acquisition.md` in the repository).

Listing a provider here does **not** mean every dataset is approved for redistribution or production use.

**Rule:** Do not integrate a provider when licensing or technical suitability for the intended use is unresolved.

## Comparison matrix (selected candidates)

| Criterion | Open-Meteo | EOT20 | NOAA CO-OPS | FES2022 | TPXO | UHSLC | CMEMS SSH |
|---|---|---|---|---|---|---|---|
| Data type | Marine fields incl. sea level height MSL | Harmonic constituents | Station obs/predictions | Elevations + loading; currents restricted | Elevations + transports | Hourly/daily gauges | Gridded SLA/ADT/SSH products |
| Coverage | Global | ~66°S–66°N | Primarily U.S. | Global | Global | Global network | Global (+ regional seas) |
| Resolution | ~0.08° sea level (SMOC) | 1/8° | Station | ~1/30° | Atlas-dependent | Station | Product-dependent |
| Temporal | Forecast/historical API | Constituents | Instrument / API windows | Constituents | Constituents | Hourly/daily | Hours–months per product |
| Access | HTTPS JSON | NetCDF SEANOE | HTTPS JSON | Registered AVISO | Registration | ERDDAP/OPeNDAP | Catalogue + account |
| License summary | Data CC BY 4.0; **free API NC**; server AGPL | CC-BY per SEANOE metadata harvest; confirm deed | U.S. public information norms | AVISO: commercial OK; **no bulk raw mirror** without CNES | NC free; commercial paid | Free redistribute; not legal use | Free licence; credit/DOIs |
| Commercial use | Free API: no | Likely under CC-BY if confirmed | Generally yes | Elevations yes with caveats | Paid license | Yes per ERDDAP text | Yes with credit |
| Indonesia/SEA | Global; coastal limits; not chart datum | Covers latitudes; validate coast | Not primary | Useful; registration | Useful; NC friction | SEA stations present | Global includes SEA |
| Design role | NC prototype / self-host | Harmonic candidate | Adapter reference | Later; derived not raw mirror | Later if licensed | Observation candidate | Gridded product candidate |

Additional models and networks (GOT, DTU, HAMTIDE, PSMSL, IOC SLSMF, GEBCO, Indonesian agencies) are documented in the [source inventory](source-inventory.md).

## Notes by provider (delta since 2026-05-01)

### Open-Meteo Marine

- Terms/license re-checked 2026-12-02: free API non-commercial + rate limits; data CC BY 4.0; server AGPLv3.  
- `sea_level_height_msl`: height above global MSL including tides; **not** LAT/chart datum; coastal accuracy limited; not for navigation.

### EOT20

- DOI https://doi.org/10.17882/79489 ; open-access NetCDF (~2 GB).  
- Owner-accepted clearance (R2-A gate, 2026-12-02): DataCite `rightsList` **CC BY 4.0** for DOI `10.17882/79489`. SEANOE HTML Licence field may still appear empty; SEANOE JSON-LD also lists CC BY 4.0.  
- **Track B integrated:** local ocean-tide constituents + `GET /api/v1/tides/predictions` (acquisition guide: `docs/development/eot20-acquisition.md` in the repository).

### NOAA CO-OPS

- https://api.tidesandcurrents.noaa.gov/api/prod/ — public-domain U.S. products (disclaimers accessed 2026-12-15); **license-cleared for a future adapter**, not Indonesia primary; adapter not implemented yet.

### FES2022

- AVISO License Issue 20 (Aug 2026) plain language: commercial use with credit; **do not re-host unmodified files at scale** without CNES approval. Currents restricted. Registration required. PyFES prediction code under GPL (software ≠ data).

### TPXO

- https://www.tpxo.net/ — academic/non-commercial free with registration; commercial path separate.

### UHSLC / CMEMS (added emphasis)

- UHSLC: **R2-A integrated** for curated SEA RQ hourly stations (Jakarta, Surabaya, Benoa, Cilacap, Singapore Keppel/Tanjong Pagar). Free redistribute; not legal/nav use (acquisition guide: `docs/development/uhslc-acquisition.md` in the repository).  
- CMEMS: open licence with mandatory credits; free account ([inventory](source-inventory.md#c1-copernicus-marine-cmems-sea-level-products)). Not integrated.

### Indonesian sources (research track)

BMKG, BIG, Pushidrosal and related agencies appear via portals and IOC SLSMF. IOC policy forbids commercial use of facility data. **No verified public redistributable production API contract** for automatic proxying was established (reaffirmed 2026-12-02). See [Indonesia and SEA coverage](indonesia-southeast-asia-coverage.md).

## Redistribution checklist

Before enabling public redistribution of upstream-derived responses, complete the checklist in [licensing and redistribution](licensing-and-redistribution.md).
