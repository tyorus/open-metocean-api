# ADR 0002 — Python and FastAPI

## Context

Scientific metocean processing ecosystems are Python-centric (Xarray, NumPy). The project also needs a modern HTTP API.

## Decision

Use **Python 3.12+** and **FastAPI** (Pydantic v2) as the application framework.

## Status

Accepted

## Consequences

- Aligns with scientific libraries and contributor skills  
- Typed request/response models via Pydantic  
- Async-capable HTTP stack for future adapters  

## Alternatives

- Go/Rust API + Python workers — more moving parts  
- Django — heavier than needed for API-first design  
