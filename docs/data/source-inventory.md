# Source inventory — tides and sea level

**Document type:** Research summary for design  
**Research access date:** 2026-12-02  
**Integration status:** UHSLC RQ observations (R2-A allow-list) and EOT20 harmonic predictions (Track B local subset/fixture) are implemented. Other inventory rows remain research-only.

This inventory expands the short [provider catalog](provider-catalog.md). Listing a dataset does **not** mean it is approved, redistributable for every use case, or selected for production.

**Evidence labels:** **Verified** (primary documentation), **Provider claim**, **Engineering recommendation**, **UNVERIFIED** (authoritative evidence missing), **Assumption**.

**License classes** (see [licensing and redistribution](licensing-and-redistribution.md)):

1. Open-source software  
2. Open data  
3. Publicly accessible with restricted licensing  
4. Free-to-access with non-commercial conditions  
5. Registration or authentication required  
6. Paid access required  

---

## A. Tidal prediction and harmonic models

### A1. EOT20 (DGFI-TUM / SEANOE)

| Field | Value |
|---|---|
| Provider | DGFI-TUM; published on SEANOE |
| Purpose | Global empirical ocean tide amplitudes/phases from multi-mission altimetry |
| Category | Harmonic / constituent model |
| Coverage | ~66°S–66°N (FES2014b fill at higher latitudes per product description) |
| Spatial resolution | 1/8° |
| Temporal | Constituents (offline prediction); analysis period 1992–2019 |
| Update frequency | Static product release (2021) |
| Variables | 17 constituents: amplitudes, phases, real/imag; ocean and load tide atlases |
| Format | NetCDF (~2 GB) |
| Access | HTTPS download (open access) |
| Auth | None for final open-access package |
| Storage note | ~2 GB download; suitable for SEA subset after ingest |
| License summary | SEANOE landing page Licence field rendered empty on 2026-12-02 fetch. B2FIND harvest of SEANOE record lists **Rights: CC-BY**. Exact CC BY version deed on SEANOE UI should be confirmed before treating commercial redistribution as fully cleared. |
| Classification | **2 Open data** (CC-BY per harvested metadata) with residual confirmation step; do not treat as cleared solely from third-party attributions |
| Commercial use | Permitted under CC-BY **if** SEANOE rights are CC-BY; confirm deed URL |
| Attribution | Cite SEANOE DOI and ESSD paper |
| Indonesia/SEA | Covers Indonesian latitudes; coastal skill needs validation |
| Docs / DOI | https://doi.org/10.17882/79489 ; https://www.seanoe.org/data/00683/79489/ ; paper https://doi.org/10.5194/essd-13-3869-2021 |
| Design role | **Strong harmonic candidate** for offline prediction if license deed confirmed |

### A2. FES2022 / FES2014 (AVISO+ / CNES)

| Field | Value |
|---|---|
| Provider | CNES / LEGOS / NOVELTIS / CLS via AVISO+ |
| Purpose | Hydrodynamic tide model with altimeter/tide-gauge assimilation |
| Category | Harmonic / constituent model |
| Coverage | Global |
| Spatial resolution | FES2022 ~1/30°; FES2014 ~1/16° |
| Temporal | Constituents; prediction via PyFES / historical libs |
| Variables | Elevations + loading (34 waves for FES2022b); FES2014 also currents; FES2022 currents not generally distributed |
| Format | NetCDF 4 (xz archives); native FE grid also available |
| Access | Authenticated FTP/SFTP/TDS |
| Auth | Registration required |
| Storage | Elevations/load on order of hundreds of MB per archive; native grid ~3.7 GB |
| License | AVISO License Agreement (Issue 20, Aug 2026). Commercial use of elevations/loading allowed with attribution. **Bulk unmodified redistribution** via public portal/API/cloud **requires prior CNES authorization**. FES2022 currents non-commercial / on-demand scientific only. |
| Classification | **3 Restricted** + **5 Registration**; currents → **4 Non-commercial** |
| Indonesia/SEA | Global coastal extrapolation available; useful candidate with redistribution constraints |
| Docs | https://www.aviso.altimetry.fr/en/data/products/auxiliary-products/global-tide-fes.html ; plain-language license PDF; DOI 10.24400/527896/a01-2024.004 |
| Design role | Later evaluation; derived point predictions may be freer than serving raw grids |

### A3. TPXO (OSU / OTIS)

| Field | Value |
|---|---|
| Provider | Oregon State University TPXO / OTIS |
| Purpose | Global/regional barotropic tide elevations and transports |
| Category | Harmonic / constituent model |
| Coverage | Global (+ regional/local models) |
| Spatial resolution | Version-dependent (e.g. 1/6° or finer atlas products) |
| Variables | Bathymetry, elevations, linear transports; currents = transport/depth |
| Format | Binary / NetCDF; OTPS tools |
| Access | Download after registration for global models |
| Auth | Registration for global; older regional often freer |
| License | Academic/non-commercial free; **commercial use via separate commercial path** (site: COMMERCIAL USE) |
| Classification | **4 Non-commercial** (+ **5 Registration**); commercial → **6 Paid** |
| Indonesia/SEA | Scientifically useful; commercial friction for OSS commercial hosts |
| Docs | https://www.tpxo.net/ (accessed 2026-12-02) |
| Design role | Later / only if non-commercial use case or commercial license obtained |

### A4. GOT (NASA GSFC)

| Field | Value |
|---|---|
| Provider | NASA Goddard Space Flight Center |
| Purpose | Empirical altimetry-derived ocean tide models |
| Category | Harmonic / constituent model |
| Coverage | Global (model-dependent) |
| Spatial resolution | Model-dependent (GOT4.x / GOT5.x series) |
| Format | Tar archives with grids / NetCDF variants |
| Access | HTTPS download from GSFC Earth pages |
| Auth | None observed for published tar files |
| License | NASA ESDIS guidance: NASA-sponsored data generally not copyrighted / open; acknowledge NASA; no endorsement implication. Confirm per-package readme. |
| Classification | **2 Open data** (NASA norms) — confirm package-specific notices |
| Indonesia/SEA | Global coverage; coarser coastal grids may limit nearshore skill |
| Docs | https://earth.gsfc.nasa.gov/geo/data/ocean-tide-models ; NASA data use guidance (page lists GOT4.8 / 4.10c / 5.5 / 5.5D / 5.6 as of 2026-12-15) |
| Design role | Candidate harmonic source under $0 **after** chosen package README is inspected; **ingest hold** until then |

### A5. DTU tide models (DTU10 / DTU23)

| Field | Value |
|---|---|
| Provider | DTU Space |
| Purpose | Empirical global ocean tide models |
| Category | Harmonic / constituent model |
| Coverage | Global |
| Spatial resolution | DTU10 ~7.5′; DTU23 ~1/16° (provider description) |
| Access | Anonymous FTP (DTU10); DTU23 on data.dtu.dk |
| License | DTU10 readme: distributed for **research purposes**. DTU23 Figshare listing: **CC BY-NC 4.0**. |
| Classification | **4 Non-commercial** (research / NC) |
| Indonesia/SEA | Global; NC terms limit commercial API redistribution |
| Docs | ftp.space.dtu.dk/pub/DTU10/ ; https://data.dtu.dk/articles/dataset/DTU23_Global_Ocean_Tide_model_DTU23_OceanTide_/23828874 |
| Design role | Low priority while NC/research-only terms apply |

### A6. HAMTIDE (University of Hamburg ICDC)

| Field | Value |
|---|---|
| Provider | Universität Hamburg / ICDC |
| Purpose | Assimilative tide model (elevations + some current products) |
| Category | Harmonic / constituent model |
| Coverage | Global |
| Spatial resolution | 7.5′ |
| Format | NetCDF |
| Access | Unrestricted FTP / OPeNDAP (ICDC) |
| License | ICDC marks access **UNRESTRICTED**; full redistribution/commercial terms **UNVERIFIED** beyond access page |
| Classification | **5/UNVERIFIED** for commercial redistribution; access appears open |
| Docs | https://www.geo.uni-hamburg.de/en/service/icdc/data/ocean/hamtide.html |
| Design role | Research alternative; confirm license text before product use |

---

## B. Tide gauge and in-situ observations

### B1. PSMSL

| Field | Value |
|---|---|
| Provider | Permanent Service for Mean Sea Level |
| Purpose | Monthly/annual mean sea level from tide gauges |
| Category | In-situ means (not high-frequency tides) |
| Coverage | Global network |
| Temporal | Monthly / annual; long historical span |
| Format | Text / zip complete dataset |
| Access | HTTPS free download |
| License | Free of charge; citation required. PSMSL reports it does not enter licensing terms with suppliers. EMODnet ERDDAP mirror metadata states contact PI before **commercial use**. |
| Classification | **3 Restricted** for commercial (contact PI); open for scientific citation use |
| Indonesia/SEA | Includes Indonesian/SEA stations where supplied; not complete national coverage |
| Docs | https://psmsl.org/data/obtaining/ ; referencing https://psmsl.org/data/obtaining/reference.php |
| Design role | Climate/mean-level products; not a substitute for harmonic prediction |

### B2. UHSLC (JASL research quality + Fast Delivery)

| Field | Value |
|---|---|
| Provider | University of Hawaii Sea Level Center |
| Purpose | Hourly/daily quality-controlled and fast-delivery water levels |
| Category | In-situ time series |
| Coverage | Global (strong Pacific / GLOSS contribution) |
| Temporal | Hourly / daily; FD within weeks; RQ lagged |
| Format | NetCDF via ERDDAP / OPeNDAP / FTP |
| Access | HTTPS ERDDAP; no key for public datasets |
| License | ERDDAP: may be used and redistributed for free; **not intended for legal use**; no warranty |
| Classification | **2 Open data**-like redistribution statement; not navigation/legal grade |
| Indonesia/SEA | Multiple SEA stations; verify station list per release |
| Docs | https://uhslc.soest.hawaii.edu/datainfo/ ; ERDDAP info pages |
| Design role | Primary open observation candidate for SEA historical series |

### B3. IOC Sea Level Station Monitoring Facility (SLSMF)

| Field | Value |
|---|---|
| Provider | VLIZ / IOC-UNESCO |
| Purpose | Near-real-time raw sea-level monitoring (operational status) |
| Category | In-situ near-real-time (raw, not QC for science MSL) |
| Coverage | Global GLOSS / tsunami networks; includes Indonesian BMKG stations |
| Temporal | Typically 1-min samples; frequent updates |
| Access | Web UI; REST service (API-user registration); ERDDAP mirror exists |
| License / policy | Disclaimer: data **may not be used for any commercial purposes**; commercial users contact originators. DOI 10.14284/482 for citation. |
| Classification | **4 Non-commercial** (+ registration for API keys) |
| Indonesia/SEA | BMKG and other Indonesian agencies listed as providers (2025–2026 news) |
| Docs | https://www.ioc-sealevelmonitoring.org/ ; https://www.ioc-sealevelmonitoring.org/disclaimer.php |
| Design role | Useful for NRT monitoring prototypes under NC; not for commercial redistribution |

### B4. NOAA CO-OPS

| Field | Value |
|---|---|
| Provider | NOAA Center for Operational Oceanographic Products and Services |
| Purpose | U.S. station observations, predictions, datums, harmonics |
| Category | In-situ + official predictions |
| Coverage | Primarily U.S. and affiliated stations |
| Access | HTTPS JSON APIs (no key for public endpoints) |
| License | Public domain on government servers unless annotated otherwise; NOS attribution requested ([disclaimers](https://tidesandcurrents.noaa.gov/disclaimers.html), accessed 2026-12-15) |
| Classification | **2 Open data** (U.S. gov) for typical public products — **cleared 2026-12-15** for adapter work |
| Indonesia/SEA | **Not** a primary Indonesia source |
| Docs | https://api.tidesandcurrents.noaa.gov/api/prod/ ; https://tidesandcurrents.noaa.gov/disclaimers.html |
| Design role | License-cleared U.S. adapter reference / validation; not yet implemented |

### B5. Indonesian national sources (BIG, Pushidrosal, BMKG)

| Field | Value |
|---|---|
| Providers | BIG; Pushidrosal; BMKG; KKP (via IOC listings) |
| Purpose | National tide observations, tables, predictions, tsunami monitoring |
| Category | National in-situ / official products |
| Coverage | Indonesian waters (station-dependent) |
| Access | Portals and IOC SLSMF feeds; BMKG open-data portal noted in ODIS catalogue |
| License | **UNVERIFIED** for wholesale redistribution of national products. IOC path is non-commercial. No verified redistributable production API contract for automatic proxying (reaffirmed 2026-12-02). |
| Classification | **UNVERIFIED** / **4** via IOC |
| Docs | IOC station lists; http://data.bmkg.go.id (portal); agency sites |
| Design role | Research track only until primary license + API contracts verified |

---

## C. Satellite altimetry and sea-level products

### C1. Copernicus Marine (CMEMS) sea-level products

| Field | Value |
|---|---|
| Provider | Copernicus Marine Service (Mercator Ocean) |
| Purpose | Gridded SLA, absolute dynamic topography, forecasts/hindcasts/reprocessings |
| Category | Altimetry / model SSH products |
| Coverage | Global + European regional seas |
| Access | Free catalogue; registration for download toolbox |
| Auth | Free account |
| License | Free, worldwide, non-exclusive, royalty-free, perpetual; modify and redistribute allowed with mandatory credits/DOIs |
| Classification | **2 Open data** + **5 Registration** (account) |
| Cost note | Service free of charge under current Copernicus funding commitments (verify SLA validity dates) |
| Indonesia/SEA | Global products cover SEA; coastal altimetry skill still limited |
| Docs | https://marine.copernicus.eu/user-corner/service-commitments-and-licence ; https://data.marine.copernicus.eu/products |
| Design role | Primary open gridded sea-level product family under $0 |

### C2. AVISO+ altimetry / MSS / related

| Field | Value |
|---|---|
| Provider | CNES AVISO+ |
| Purpose | Along-track and gridded altimetry, MSS, MDT, DAC, etc. |
| Category | Altimetry / auxiliary |
| Access | Registration; authenticated download |
| License | AVISO License Issue 20 — commercial use OK with attribution; **no mass re-host of unmodified originals** without CNES approval |
| Classification | **3 Restricted** + **5 Registration** |
| Docs | AVISO product pages; license PDFs |
| Design role | Source for specialized products; prefer derived APIs over raw mirror |

### C3. NASA / PO.DAAC sea-level products

| Field | Value |
|---|---|
| Provider | NASA ESDIS / PO.DAAC |
| Purpose | Altimetry Level products, MEaSUREs sea level, etc. |
| Category | Altimetry |
| Access | Earthdata login for many datasets |
| License | NASA open-data norms / CC0 for many NASA-led missions; acknowledge NASA |
| Classification | **2 Open data** + **5 Registration** (Earthdata) |
| Docs | https://www.earthdata.nasa.gov/ ; PO.DAAC catalogue |
| Design role | Complementary open altimetry; product-specific verification required |

---

## D. Sea-level reanalysis and climate products

| Dataset family | Notes | License posture (2026-12-02) | SEA relevance |
|---|---|---|---|
| CMEMS multi-year / reanalysis SSH | Hindcast and reprocessed SSH in catalogue | CMEMS licence (open with credit) | Global coverage includes SEA |
| Open-Meteo marine historical | Hosted historical fields via API | Data CC BY 4.0; **free hosted API non-commercial** | Usable for prototyping only under NC |
| National reanalyses | Country-specific | Case-by-case **UNVERIFIED** | Investigate later |

Do not treat forecast SSH as interchangeable with tide-gauge observations or harmonic predictions.

---

## E. Supporting datasets (tide / sea-level related only)

### E1. GEBCO bathymetry

| Field | Value |
|---|---|
| Purpose | Global bathymetry / terrain for coastal context and model support |
| Resolution | GEBCO_2026 at 15 arc-seconds |
| Access | HTTPS / OPeNDAP; free |
| License | Public domain per GEBCO terms; must acknowledge; not for navigation |
| Classification | **2 Open data** (public domain with conditions) |
| Docs | https://www.gebco.net/data-products/gridded-bathymetry/terms-of-use |

### E2. Geoid / vertical reference / VLM / coastal elevation / atmospheric pressure

| Theme | Role | Status |
|---|---|---|
| Geoid / vertical refs | Relate MSL, ellipsoidal, chart datums | Product-specific; often national authority; **UNVERIFIED** for Indonesia chart datums redistribution |
| Vertical land motion | Separate crustal motion from sea-level change | GNSS/InSAR products TBD; license case-by-case |
| Coastal elevation / DEM | Flood and coastal engineering context | Prefer open DEMs with clear licenses; not navigation |
| Atmospheric pressure | Inverted-barometer contribution | Open meteo sources (e.g. national/open models) with separate terms |

---

## HTTP forecast APIs (not primary scientific grids)

### Open-Meteo Marine

| Field | Value |
|---|---|
| Purpose | Developer HTTP marine weather including `sea_level_height_msl` |
| Access | Free hosted API (no key) or paid customer API |
| Data license | CC BY 4.0 |
| Hosted free API | **Non-commercial** + rate limits (Terms, 2026-12-02) |
| Software | AGPLv3 server (self-host path) |
| Classification | Software **1**; data **2**; free SaaS access **4**; paid SaaS **6** |
| Scientific caveat | Global MSL height with tides; **not** chart datum; coastal limits; not for navigation |
| Docs | https://open-meteo.com/en/terms ; https://open-meteo.com/en/license ; marine API docs |
| Design role | Learning / non-commercial prototype adapter; not a $0 commercial redistribution path via free API |

---

## Initial prioritization (engineering recommendation)

Under strict **$0** and licensing honesty:

1. **UHSLC** observations (SEA stations) — open redistribution language  
2. **EOT20** constituents — after SEANOE CC deed confirmation  
3. **GOT** — after package notice check  
4. **CMEMS** sea-level products — free account OK; credit mandatory; subset SEA  
5. **NOAA CO-OPS** — adapter reference (non-SEA)  
6. **GEBCO** — supporting bathymetry  
7. **FES2022** — only with registration + plan that avoids unauthorized bulk grid mirroring  
8. **Open-Meteo free API** — non-commercial prototypes only  
9. **TPXO / DTU NC / IOC SLSMF** — blocked for commercial redistribution without further agreements  
10. **Indonesian national APIs** — blocked until contracts verified  

No dataset above is marked **approved for integration** until a maintainer licensing gate passes.
