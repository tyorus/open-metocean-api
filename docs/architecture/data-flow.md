# Data flow

**Document type:** Mixed (R2-A observations implemented; predictions remain design)  
**Implementation status:** UHSLC observation acquire → store → API serve is implemented. Tide-prediction path remains a design proposal.

## Observation path (R2-A, implemented)

```mermaid
sequenceDiagram
  participant Op as Operator CLI
  participant Adapter as UHSLC adapter
  participant Upstream as UHSLC ERDDAP
  participant Store as Parquet FS
  participant DB as PostgreSQL catalog
  participant Client
  participant API
  Op->>Adapter: acquire window
  Adapter->>Upstream: ERDDAP JSON
  Upstream-->>Adapter: native rows
  Adapter->>Adapter: mm to m, UTC, QC, missing
  Adapter->>Store: write Parquet
  Adapter->>DB: stations + ingest_runs + provenance
  Client->>API: GET observations
  API->>DB: find overlapping ingest
  API->>Store: read Parquet
  API-->>Client: canonical series + warnings
```

API observation requests do **not** call UHSLC unless a separate acquisition step was run.

## Request path (tide predictions — proposal)

```mermaid
sequenceDiagram
  participant Client
  participant API
  participant App as Application
  participant Port as ProviderInterface
  participant Adapter
  participant Upstream
  Client->>API: HTTP request
  API->>App: validated query
  App->>App: domain checks
  App->>Port: fetch
  Port->>Adapter: implement
  Adapter->>Upstream: HTTP or local dataset
  Upstream-->>Adapter: native payload
  Adapter-->>App: canonical series
  App-->>API: series plus warnings
  API-->>Client: JSON response
```

## Error classes

| Class | Examples |
|---|---|
| Validation | Invalid coordinates, inverted time window |
| Domain policy | Unsafe combination of incompatible vertical references |
| Provider | Upstream timeout, HTTP error, unexpected schema |
| Configuration | Missing required settings at startup |

Adapters wrap upstream failures. The API layer should not return raw upstream bodies as the primary contract.
