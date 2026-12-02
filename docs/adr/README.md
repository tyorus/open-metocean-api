# Architecture Decision Records

**Document type:** Process and index  
**Status vocabulary:** `Accepted` | `Proposed` | `Superseded` | `Rejected`

ADRs record significant technical decisions for Open Metocean API. They were reintroduced in the Phase 0.1 documentation pass because the committed tree previously embedded decisions only in design pages.

## Template

Each ADR uses:

1. **Context**  
2. **Decision**  
3. **Status**  
4. **Consequences**  
5. **Alternatives**

Filenames: `NNNN-short-title.md` (four-digit number).

**Accepted** means the decision is binding for implementation (reflected in docs and/or code). **Proposed** awaits maintainer confirmation. As of R2-A owner authorization (2026-12-02), ADRs 0001–0012 are all **Accepted**.

## Index

| ADR | Title | Status |
|---|---|---|
| [0001](0001-modular-monolith.md) | Modular monolith | Accepted |
| [0002](0002-python-fastapi.md) | Python and FastAPI | Accepted |
| [0003](0003-provider-adapter-pattern.md) | Provider-adapter pattern | Accepted |
| [0004](0004-api-v1-namespace.md) | `/api/v1` namespace | Accepted |
| [0005](0005-geographic-priority-indonesia-sea.md) | Indonesia/SEA geographic priority | Accepted |
| [0006](0006-scientific-array-stack.md) | Xarray/NumPy; NetCDF/Zarr | Accepted |
| [0007](0007-postgresql-catalog.md) | PostgreSQL for catalog/metadata | Accepted |
| [0008](0008-zero-cost-constraint.md) | Strict $0 initial operating cost | Accepted |
| [0009](0009-domain-vs-billing-separation.md) | No billing in scientific domain | Accepted |
| [0010](0010-direct-datasets-over-proxy.md) | Prefer direct datasets where licensed | Accepted |
| [0011](0011-product-kind-honesty.md) | Product-kind honesty | Accepted |
| [0012](0012-storage-processing-zero-cost.md) | Initial storage/processing for $0 | Accepted |

Owner R2-A authorization (2026-12-02) accepted ADRs 0006, 0007, 0010, and 0012. First integration sequence is Track A (UHSLC observations) then Track B (EOT20).

Do not silently replace Accepted decisions. To revise one, write a new ADR that supersedes it and cite evidence.
