# Indonesia and Southeast Asia coverage

**Document type:** Research summary for design  
**Research access date:** 2026-12-02  
**Claim boundary:** This page does **not** claim complete national or regional coverage.

Geographic interest begins with Indonesia and Southeast Asia; the architecture remains globally extensible ([ADR 0005](../adr/0005-geographic-priority-indonesia-sea.md)).

## Summary

| Need | Available today (open / accessible) | Gaps |
|---|---|---|
| Astronomical tide prediction | Global harmonic models covering SEA latitudes (EOT20, FES, GOT, …) | Coastal skill unvalidated; chart-datum products generally absent |
| Historical water levels | UHSLC / PSMSL stations where present; CMEMS in-situ products | Incomplete station density; uneven continuity |
| Near-real-time gauges | IOC SLSMF including BMKG and other Indonesian providers | Non-commercial IOC policy; raw/not science-QC |
| Gridded sea level | CMEMS / AVISO / NASA global products | Coastal altimetry limitations; registration for some |
| Official Indonesian API | Research portals and IOC feeds | **No verified redistributable production API** for wholesale proxying |

## Tidal models covering Indonesia

| Model | SEA latitudes | Coastal notes | License posture |
|---|---|---|---|
| EOT20 | Yes (~66°S–66°N) | 1/8°; needs coastal validation | CC-BY candidate (confirm deed) |
| FES2022 | Global; coastal extrapolated grids | ~1/30°; better coastal packing | AVISO restricted redistribution |
| GOT5.x / GOT4.x | Global | Often coarser nearshore | NASA open norms |
| TPXO atlases | Global/regional | Useful scientifically | Non-commercial free |
| DTU / HAMTIDE | Global | Alternatives | NC / UNVERIFIED |

**Engineering recommendation:** Prefer license-cleared offline harmonic prediction (EOT20/GOT after gates) over proxying commercial-restricted SaaS for Indonesia points.

## Tide gauge stations

### Global repositories with SEA content

- **UHSLC** — hourly/daily RQ and FD series; includes stations across the Pacific and Southeast Asia (exact Indonesian station count varies by release; query ERDDAP/catalogue rather than hard-coding).  
- **PSMSL** — monthly/annual means; Indonesian and SEA coastlines appear where national agencies supply data; not high-frequency tide curves.  
- **IOC SLSMF** — NRT raw series; Indonesian agencies listed include BMKG, BIG (Geospatial Agency), and Ministry of Maritime Affairs and Fisheries contacts on the facility site (accessed 2026-12-02). IOC news (2025-08-22) notes additional BMKG real-time stations.

### National authoritative sources

| Agency | Role | Access note | Redistribution |
|---|---|---|---|
| BMKG | Meteorology/climatology/geophysics; tsunami & sea level | IOC SLSMF; open-data portal (ODIS) | IOC path NC; portal rights **UNVERIFIED** for tide API wholesale use |
| BIG | Geospatial / tides observations & predictions (research track) | Portals / products TBD per primary docs | **UNVERIFIED** |
| Pushidrosal | Hydrographic authority / tide tables | Official products | **UNVERIFIED** |

Do not invent adapters that claim official Indonesian agency support without primary API documentation and license clearance.

## Historical sea-level observations

- Long climate means: **PSMSL** (where stations exist).  
- Hourly scientific series: **UHSLC RQ**.  
- Faster but less QC’d: **UHSLC FD**.  
- Gridded altimetry climate: **CMEMS** multi-year / reprocessed sea level (global includes SEA).

Continuity and datum stability vary by station; quality flags and documentation files must be preserved.

## Satellite altimetry

- Global SLA/ADT products from **CMEMS** and **AVISO+** cover Indonesian seas.  
- Coastal altimetry remains scientifically challenging (land contamination, tides, DAC). Do not claim harbor-grade levels from gridded altimetry alone.  
- Along-track products may help research but increase processing complexity.

## Regional gaps (honest)

1. **Chart-datum / LAT-referenced tides** for Indonesian ports — not provided by global MSL harmonic models or Open-Meteo `sea_level_height_msl`.  
2. **Dense, license-cleared NRT national API** — missing for redistributable commercial use.  
3. **Validated high-resolution coastal tide atlas** dedicated to Indonesian archipelago under open redistribution — not identified as cleared in this pass.  
4. **Vertical land motion** and national geoid ties — required for absolute sea level; not packaged here.  
5. **Spatial resolution** of 1/8°–1/30° models is often **insufficient** for narrow straits, estuaries, and harbor approaches without local validation.

## Potential alternatives for an initial useful footprint

**Engineering recommendation** for a smallest useful Indonesia/SEA demo (pending maintainer licensing gates):

1. Point **harmonic predictions** from a cleared constituent model (EOT20 or GOT) for selected coastal cities.  
2. **UHSLC** historical hourly series for a small curated station set in Indonesia/SEA.  
3. Optional **CMEMS** SLA time series at offshore points for context (distinct product kind).  
4. Explicit warnings: not for navigation; vertical reference stated; provenance mandatory.

Avoid integrating every global dataset before one end-to-end path works.

## Related documents

- [Source inventory](source-inventory.md)  
- [Licensing and redistribution](licensing-and-redistribution.md)  
- [Provider catalog](provider-catalog.md)  
- [Scientific data model](scientific-data-model.md)
