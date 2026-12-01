# Provider development

**Document type:** Design proposal

Guidance for contributors who add or modify provider adapters once application code exists.

## Requirements for a provider contribution

Document and implement:

1. Original data source and access method
2. Dataset / model version
3. Geographic and temporal coverage
4. Spatial/temporal resolution
5. Units and coordinate conventions
6. Vertical datum / reference (or explicit unknown)
7. License and redistribution conditions with primary-source URLs and access dates
8. Attribution requirements
9. Validation approach and known limitations
10. Mapping into the [scientific data model](../data/scientific-data-model.md)

## Engineering rules

- Keep vendor formats inside the adapter
- Return domain objects through a provider interface
- Never invent endpoints or license permissions
- Fail closed on unresolved licensing for the intended use
- Add tests with mocked fixtures; do not commit huge restricted datasets without clearance

See also the [provider catalog](../data/provider-catalog.md) and root [CONTRIBUTING.md](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md).
