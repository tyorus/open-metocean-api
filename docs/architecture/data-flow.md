# Data flow

**Document type:** Design proposal  
**Implementation status:** Not implemented

## Request path (tide predictions)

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
