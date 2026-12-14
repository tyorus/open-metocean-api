# ADR 0013 — Parquet/file-based catalog (supersedes ADR 0007)

## Context

ADR 0007 selected PostgreSQL for the dataset/station/ingest-run catalog. In practice
the catalog is small (a handful of datasets, a curated station allow-list, one row per
ingest attempt) and the scientific payload already lives in files: Parquet for station
series, NetCDF for EOT20 constituents.

Requiring a running PostgreSQL server for local development adds an operational
dependency that is not needed to serve or acquire this data. During Track B real-data
preparation, `open-metocean prepare-eot20` could not start because no PostgreSQL was
running locally, even though extraction and subset building do not need a database.

The owner asked (2026-12-07) whether Parquet can be used instead of PostgreSQL, and
accepted Parquet for the catalog on 2026-12-14.

## Decision

Store the catalog as local files under `DATA_DIR/catalog/` (override with `CATALOG_DIR`),
with the API remaining read-only against local storage:

- `datasets.parquet`, `stations.parquet`: small tables, rewritten atomically
  (write temp file, then replace) by a single-writer CLI / process.
- `ingest_runs.parquet`: one row per ingest attempt (including failed attempts when
  recorded), with checksum and row counts; uniqueness of
  `(station_id, dataset_id, window_start, window_end)` for completed runs enforced in
  application code on write.
- Explicit PyArrow schemas versioned in code; readers validate schema on load.
- Referential and uniqueness rules (for example `station_id` existence, the unique
  ingest-run key) are enforced in application code on write instead of by a database.
- The repository keeps the same method surface (`upsert_*_dataset`, `upsert_station`,
  `list_stations`, `get_station`, `find_ingest_run`, `record_ingest_run`,
  `list_ingest_runs_for_station`) so API and CLI callers do not need a SQL session.

Scientific bulk data remains on the filesystem (Parquet observations, NetCDF/Zarr grids).
A relational database adapter may be reintroduced later for multi-writer or multi-tenant
deployments; this ADR does not forbid that.

## Status

Accepted. Supersedes ADR 0007.

**Accepted by:** project owner (2026-12-14)  
**Implementation:** Parquet catalog under `infrastructure/catalog/`; SQLAlchemy, Alembic,
and PostgreSQL runtime dependencies removed.

## Consequences

- Removes the PostgreSQL server requirement for local development and for
  `prepare-eot20`; fits the $0 constraint (ADR 0008) and file-first storage (ADR 0012).
- Removes SQLAlchemy, psycopg, and Alembic from runtime dependencies and replaces
  `DATABASE_URL` with catalog paths under `DATA_DIR` / `CATALOG_DIR`. Historical Alembic
  revisions remain in Git history only.
- Loses database guarantees: no transactions across tables, no foreign keys, no
  concurrent-writer safety. Mitigations are single-writer discipline, atomic file
  replacement, schema validation on read, and checksum verification.
- Queries are full-table reads; acceptable at current scale, unsuitable if the catalog
  grows to many thousands of rows with concurrent writers.
- Multi-tenant or authenticated deployments (future, ADR 0009 edge concerns) would need
  a real database again; this ADR does not forbid adding a database adapter later.

## Alternatives

- Keep PostgreSQL (ADR 0007): strongest integrity and concurrency, but requires a
  local server — rejected for the current $0 local path.
- SQLite as the real catalog: transactional single-file store with SQL semantics and no
  server. Rejected for this decision in favour of owner preference for Parquet and a
  uniform file-first stack; may be reconsidered if mutable-catalog integrity becomes a
  bottleneck.
- JSON files: rejected in ADR 0007 for poor integrity; Parquet with explicit schemas
  improves typing.

## Open questions resolved

1. **Parquet vs SQLite for mutable catalog:** Parquet (owner preference, 2026-12-14).
2. **`ingest_runs` writers:** Single-writer (CLI / one local process) for the foreseeable future.
3. **Postgres repository:** Removed from the runtime path; not kept as an optional adapter.
