# ADR 0012 — Initial storage and processing for $0 environments

## Context

Large NetCDF products cannot be fully mirrored or fully loaded into RAM on a $0 footprint. See [storage and processing](../architecture/storage-and-processing.md).

## Decision

For initial phases:

1. Store bulk data on **local filesystem**  
2. Use **NetCDF** (sources/products), **Zarr** when chunked access needs it, **Parquet** for station series  
3. Use **Parquet** for catalog/metadata (ADR 0013; supersedes the PostgreSQL choice in ADR 0007)  
4. Default to **lazy Xarray** subset/point extract; **Dask** only when justified  
5. Prefer **SEA subsets** and **on-demand** computation; precompute only with evidence  
6. Do not duplicate full global archives without operational need  

## Status

Accepted

**Accepted by:** project owner (R2-A authorization, 2026-12-02)  
**R2-A note:** Observational station series use Parquet on local disk; Zarr/Dask are not introduced in R2-A.  
**Update (2026-12-14):** Catalog metadata uses local Parquet files (ADR 0013), not PostgreSQL.

## Consequences

- Guides first ingest pipelines and API serving modes  
- Compatible with ADR 0006, 0008, 0010, and 0013  
- Implements local Parquet observation storage + Parquet catalog (no cloud object store)  


## Alternatives

- Always precompute global Zarr in object storage — cost and complexity  
- Always proxy remote OPeNDAP without local catalog — fragile offline story  
