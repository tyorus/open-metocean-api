# ADR 0004 — `/api/v1` namespace

## Context

Clients need a stable, versioned HTTP surface. Health checks are useful outside versioned paths.

## Decision

Expose versioned resources under **`/api/v1`**. Keep an unversioned **`/health`** endpoint in addition to versioned health.

## Status

Accepted

## Consequences

- Breaking changes require `/api/v2` (or later)  
- OpenAPI and docs can target a clear prefix  

## Alternatives

- Unversioned `/api` only — harder evolution  
- Date-based versioning — unusual for this project size  
