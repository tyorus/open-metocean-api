# ADR 0007 — PostgreSQL for catalog and metadata

## Context

Dataset inventory, stations, ingestion state, and provenance need queryable persistence. Prior docs deferred SQLAlchemy/PostgreSQL “until justified.” Phase 0.1 research justifies a catalog before bulk scientific serving.

## Decision

When persistence is introduced, use **PostgreSQL** for dataset catalog, station metadata, ingestion state, provenance records, and API metadata. Consider **PostGIS** only if spatial SQL queries justify it. Implementation remains deferred; this ADR chooses the technology.

## Status

Accepted

**Accepted by:** project owner (R2-A authorization, 2026-12-02)  
**Implementation note (R2-A):** Catalog tables for datasets, stations, and ingest runs are implemented with SQLAlchemy + Alembic. SQLite remains test-only.

## Consequences

- Clear separation: arrays on filesystem (NetCDF/Zarr/Parquet); metadata in PostgreSQL  
- Local PostgreSQL can satisfy $0 development  
- Does not authorize cloud paid database services  

## Alternatives

- SQLite only — weaker concurrent/spatial story for later growth  
- Metadata-only in JSON files — poor query/integrity for ingest state  
- Immediate cloud managed Postgres — conflicts with $0 constraint  
