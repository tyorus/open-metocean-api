# Provider catalog

**Document type:** Research summary for design  
**Research access date:** 2026-05-01  
**Integration status:** No provider adapters are implemented in this repository

This catalog summarizes researched upstream sources. Listing a provider here does **not** mean it is integrated, redistributable for every use case, or selected for production.

**Rule:** Do not integrate a provider when licensing or technical suitability for the intended use is unresolved.

## Comparison matrix

| Criterion | Open-Meteo | EOT20 | NOAA CO-OPS | FES2022 | TPXO |
|---|---|---|---|---|---|
| Data type | Marine fields incl. sea level height MSL with tides, waves, SST, currents | Harmonic tidal constituents | Station observations and predictions | Tide elevations + loading; currents restricted | Global tide elevations and transports/currents |
| Geographic coverage | Global (model-dependent) | ~66°S–66°N (higher latitudes filled per publication notes) | Primarily U.S. stations | Global | Global |
| Resolution | Sea level/currents ~0.08° (SMOC); waves vary | 1/8° | Station point | ~1/30° products (per AVISO) | 1/6° or 1/30° atlas (version-dependent) |
| Temporal characteristics | Hourly (limited 15-min regions); multi-day forecasts; some historical | Constituents; offline prediction | Instrument intervals; API window limits | Constituents; prediction software | Constituents; prediction software |
| Access method | HTTPS JSON API | NetCDF (SEANOE) | HTTPS JSON APIs | Registered AVISO access | Registration then download |
| License / terms (summary) | API data CC BY 4.0; free hosted API non-commercial; server source AGPLv3 | Authoritative SEANOE licence **unresolved** in research fetch; do not assume CC-BY from mirrors | U.S. gov public domain unless annotated; attribution requested | AVISO license; elevations ≠ currents; bulk unmodified redistribution restricted without CNES auth | Non-commercial free with registration; commercial via ModEM |
| Commercial use | Free API: no | Unresolved | Generally yes for public-domain material | Elevations under AVISO terms with caveats; currents restricted | Requires commercial license |
| Indonesia suitability | Usable globally; coastal skill limited; not chart datum | Covers Indonesian latitudes; needs coastal validation | Not a primary Indonesia source | Potentially useful; registration + license review | Scientifically useful; commercial friction |
| Design role (proposal) | Candidate first live HTTP adapter | Harmonic candidate if license confirmed | Reference / testing | Later evaluation | Later evaluation if commercially acceptable |

## Notes by provider

### Open-Meteo Marine

- Sources: https://open-meteo.com/en/docs/marine-weather-api , license/terms/pricing pages (accessed 2026-05-01)
- `sea_level_height_msl`: height above global MSL including tides; **not** LAT/chart datum; coastal accuracy limited; not for navigation per upstream docs
- Free hosted API is non-commercial and rate-limited; commercial hosted use requires paid plans; self-hosting the AGPL server is a separate path

### EOT20

- DOI: https://doi.org/10.17882/79489 ; paper https://doi.org/10.5194/essd-13-3869-2021
- 17 constituents; NetCDF; 1/8°
- **Unresolved:** authoritative license text on SEANOE must be confirmed before integration

### NOAA CO-OPS

- https://api.tidesandcurrents.noaa.gov/api/prod/ and metadata API
- Useful for adapter testing and reference comparisons; not an Indonesian tide network

### FES2022

- AVISO product pages and license materials (accessed 2026-05-01)
- Elevations/loading vs currents differ; registration required
- Serving unmodified grids via a public API may require CNES authorization under AVISO redistribution conditions

### TPXO

- https://www.tpxo.net/ — academic/non-commercial free with registration; commercial licensing via ModEM

### Indonesian sources (research track)

Institutions and products identified from primary/secondary materials include BIG (tide observations / online predictions), Pushidrosal (hydrographic authority / tide tables), and BMKG stations shared via IOC facilities. **No verified public redistributable production API contract** suitable for automatic proxying was established in the 2026-05-01 research pass. Do not invent adapters claiming official support without primary documentation.

## Redistribution checklist (per provider)

Before enabling public redistribution of upstream-derived responses, confirm for the intended use:

- API proxying permitted?
- Caching permitted?
- Derived products distributable?
- Commercial redistribution permitted?
- Attribution required?
- Separate commercial agreement needed?
