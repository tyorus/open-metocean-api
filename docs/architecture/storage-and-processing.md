# Storage and processing strategy

**Document type:** Design proposal with partial implementation  
**Implementation status:** R2-A/Track B implement local Parquet station observations + Parquet catalog. Grid/Zarr/Dask paths remain design-only.  
**Constraint:** Initial operating cost strictly **$0** (no paid cloud, PAYG, or trials that may incur charges)

This page describes how Open Metocean API should **acquire, process, store, and serve** large scientific datasets without loading entire global archives into memory. It complements [processing overview](../processing/overview.md) and [architecture overview](overview.md). Related decisions: repository ADRs 0006, 0012, and 0013 (in `docs/adr/`; ADR 0007 superseded).

## Goals

- Work with **underlying datasets** where licensing permits (not only HTTP proxies)
- Minimize memory, disk, redundant downloads, and repeated computation
- Preserve provenance, units, vertical references, and license metadata
- Prefer **SEA subsets** and on-demand extracts over mirroring entire global grids

## Logical pipeline

```mermaid
flowchart LR
  adapters[ProviderAdapters]
  acquire[Acquisition]
  process[LazyProcess]
  meta[(ParquetCatalog)]
  arrays[NetCDF_Zarr_Parquet]
  api[FastAPI_api_v1]
  adapters --> acquire --> process
  process --> meta
  process --> arrays
  meta --> api
  arrays --> api
```

## Acquisition

| Capability | Design |
|---|---|
| Provider adapters | Isolate protocols (HTTP, FTP, OPeNDAP, object-like HTTPS) behind ports |
| Resumable downloads | Prefer clients that support Range/resume for multi-GB NetCDF |
| Incremental ingestion | Track file version, ETag/checksum, and “last successful ingest” |
| Retry / failure | Exponential backoff; durable failure records in catalog |
| Integrity | SHA-256 (or upstream checksum) before promoting a file to “ready” |
| Version tracking | Dataset ID + version + access date + license class snapshot |
| Deduplication | Content-address or canonical URL key; skip unchanged objects |
| Schedules | Source-specific cadence (static harmonics rare; NRT gauges frequent) |

**Fail closed:** do not schedule ingest for UNVERIFIED licenses for the intended redistribution mode ([licensing matrix](../data/licensing-and-redistribution.md)).

## Processing

| Capability | Design |
|---|---|
| Lazy loading | Open NetCDF/Zarr with **Xarray** without `.load()` until subsetted |
| Dask | **Optional** — enable only when chunked out-of-core workloads justify complexity |
| Chunked processing | Align chunks with common query patterns (time-major for stations; spatial tiles for grids) |
| Subsetting | Always subset by lon/lat bbox and/or time before materialization |
| Point extraction | Nearest-neighbour or bilinear; method recorded in provenance |
| Coordinate normalization | WGS84 lon/lat; standardize dimension names at adapter boundary |
| Units | Convert to SI at boundary; keep native unit in provenance |
| Vertical metadata | Pass through; never invent chart datum |
| Missing values | Map sentinels → null in API; retain QC flags |
| Quality control | Source flags + optional local checks; never silently “fix” science |
| Derived products | Harmonic synthesis, high/low events — explicit product kinds |

### When Dask is justified

- Multi-file SEA mosaics that exceed RAM  
- Batch precompute over many stations  

### When Dask is not needed

- Single-point harmonic prediction from constituent grids  
- Station Parquet/NetCDF time-series reads  
- Small HTTP JSON adapters  

## Storage layout ($0 initial)

| Store | Use |
|---|---|
| Local filesystem | Sole bulk store under $0 (developer workstation or free-tier VM disk you already pay $0 for) |
| NetCDF | Source archives and interoperable scientific products |
| Zarr | Chunked multidimensional products when random spatial/temporal access dominates |
| Parquet | Tabular station time series **and** dataset/station/ingest catalog (ADR 0013) |
| Relational DB | Optional later for multi-writer / multi-tenant deployments (not required for $0 local path) |
| PostGIS | Only if spatial SQL queries justify the extension |

### Layout sketch

```text
data/
  catalog/                 # datasets.parquet, stations.parquet, ingest_runs.parquet
  observations/...         # UHSLC station Parquet series
  eot20/...                # raw / extracted / SEA subset NetCDF
  raw/<provider>/<dataset_id>/<version>/...
  derived/<product_id>/<version>/...
  cache/api/...            # optional short-TTL response cache
```

Avoid duplicating large source datasets without an operational reason (e.g. SEA subset derived from global file).

### Chunking, compression, retention

- Prefer compressed NetCDF4 / Zarr codecs already common upstream  
- Partition station Parquet by `station_id` + year  
- Retention: keep raw versions referenced by catalog; prune unused caches first  
- Keep catalog metadata in `DATA_DIR/catalog` Parquet tables; do not full-scan NetCDF for catalog queries  

## Serving modes

| Mode | When |
|---|---|
| On-demand from source/subset | Default for sparse point queries; lowest disk |
| Cached API responses | Short TTL for identical lat/lon/time windows |
| Precomputed regional products | After evidence of repeated SEA queries / latency needs |

**Initial $0 recommendation:** on-demand point extraction + small station subsets; defer regional Zarr precompute until a cleared harmonic model is integrated and query patterns are known.

## Efficiency checklist

| Minimize | Tactic |
|---|---|
| Memory | Lazy open; subset; avoid global `.values` |
| Downloads | Version pin; checksum skip; SEA bbox downloads when upstream supports |
| Recomputation | Cache constituent→prediction for identical requests |
| Disk | SEA subsets; delete corrupt partials; no dual full mirrors |
| API latency | Pre-extract popular ports later; keep responses small |
| Background load | Sparse schedules; no continuous global regrid |

## Cost and infrastructure ($0)

| Allowed | Not allowed without explicit authorization |
|---|---|
| Local disk, existing free CI/docs hosting | Paid object storage, managed DB cloud, PAYG APIs |
| Free CMEMS/NASA/SEANOE accounts | Open-Meteo paid customer API; TPXO commercial |
| Self-hosted AGPL Open-Meteo (optional experiment) | Any service that requires a credit card “for trial” |

No database server is required for the current $0 local path. A relational catalog may be reconsidered later for multi-writer or multi-tenant deployments.

## Related pages

- [Processing overview](../processing/overview.md)  
- [Normalization](../processing/normalization.md)  
- [Core engine](core-engine.md)
