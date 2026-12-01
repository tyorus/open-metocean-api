# Testing

**Document type:** Design proposal  
**Implementation status:** No test suite is present in this repository yet

## Intended layers

| Layer | Intent |
|---|---|
| Unit | Domain rules, pure mapping helpers, scientific utilities |
| Integration | Adapters with mocked HTTP (no live upstream calls by default) |
| Contract | HTTP status codes, response schemas, OpenAPI paths |

## Practices

- Prefer recorded/mocked upstream fixtures over live network calls in CI
- Label synthetic fixtures as synthetic
- Do not claim tests passed without running them
- When live opt-in tests exist later, keep them disabled by default to protect free upstream quotas

## Tooling (planned)

Ruff, Pyright, and Pytest are the planned quality tools. Exact commands will be published when application packaging exists. Do not treat undocumented commands as project requirements.
