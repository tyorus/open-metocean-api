# Architecture overview

**Document type:** Design proposal with partial implementation  
**Implementation status:** Health scaffold and domain/provider foundation are implemented. Provider adapters, data APIs, and processing pipelines are not.

## Goals

Open Metocean API is designed as a modular monolith that:

- Exposes a stable, versioned HTTP API
- Keeps a provider-independent scientific domain model
- Isolates upstream formats behind provider adapters
- Preserves provenance, attribution, and scientific limitations in responses

## Style

A **single deployable application** with clear package boundaries is preferred over microservices for the initial system. Microservices would add operational complexity without a demonstrated need for independent scaling or team boundaries.

## Logical layers

```text
API Layer
    │
Application Layer
    │
Domain Layer
    │
Provider Interfaces
    │
Provider Adapters
    │
External Data Sources
```

| Layer | Responsibility |
|---|---|
| API | HTTP routing, request/response schemas, error mapping |
| Application | Use-cases, validation orchestration, provider selection |
| Domain | Canonical types and scientific invariants (no I/O) |
| Provider interfaces | Ports returning domain objects |
| Provider adapters | Upstream translation, UTC normalization, attribution |
| Infrastructure | Configuration, HTTP clients, logging, optional cache/persistence |

Dependencies point **inward** toward the domain. Route handlers must not call upstream APIs directly. Domain code must not depend on FastAPI, HTTPX, or provider-specific JSON schemas.

## Related pages

- [Core engine](core-engine.md)
- [Provider architecture](provider-architecture.md)
- [Data flow](data-flow.md)
- [Storage and processing](storage-and-processing.md)
- Architecture decisions are recorded as ADRs 0001–0012 in the repository (`docs/adr/`)
