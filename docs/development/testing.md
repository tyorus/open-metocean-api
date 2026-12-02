# Testing

**Document type:** Design proposal with partial implementation  
**Implementation status:** Automated tests cover health/OpenAPI, domain models, provider protocol, UHSLC mapping/fixtures, catalog repository (SQLite), and stations/observations API contracts. CI must not depend on live UHSLC availability.

## Present layers

| Layer | Intent | Status |
|---|---|---|
| Unit | Domain rules, pure mapping helpers, scientific utilities | Present for current domain/protocol code |
| Integration | HTTP app via TestClient; adapters with mocked HTTP later | Health/OpenAPI integration present; adapter mocks later |
| Contract | HTTP status codes, response schemas, OpenAPI paths | Partial (health and scaffold) |

## Practices

- Prefer recorded/mocked upstream fixtures over live network calls in CI
- Label synthetic fixtures as synthetic
- Do not claim tests passed without running them
- When live opt-in tests exist later, keep them disabled by default to protect free upstream quotas

## Tooling

Ruff, Pyright, and Pytest are configured for this repository. See root `README.md` for commands:

```bash
ruff check .
ruff format --check .
pyright
pytest
```
