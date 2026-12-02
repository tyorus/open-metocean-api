# Data processing overview

**Document type:** Design proposal  
**Implementation status:** Not implemented

Processing turns upstream payloads into canonical series that are safe to serve.

## Intended pipeline

1. **Ingestion** — retrieve upstream data through an adapter
2. **Validation** — check structural sanity of upstream payload
3. **Normalization** — map variables, units, times, and metadata ([normalization](normalization.md))
4. **Temporal handling** — UTC alignment and window clipping
5. **Spatial selection** — choose grid point or station sample for the request location
6. **Optional interpolation** — only with an explicit method recorded in provenance
7. **Transformation** — derive events or harmonic elevations when requested and justified
8. **Response assembly** — attach attribution, warnings, and quality fields

## Reproducibility principles

- Record model/dataset identifiers and versions when known
- Prefer deterministic mapping code over ad-hoc notebooks as the source of truth
- Label synthetic inputs clearly
- Document scientific assumptions and limitations ([scientific validation](scientific-validation.md))

## Out of scope initially

- Universal chart-datum conversion services without authoritative transforms
- Silent blending of incompatible vertical references
- Claiming navigation-grade accuracy

## Related

- Lazy loading, storage formats, and $0 acquisition strategy: [Storage and processing](../architecture/storage-and-processing.md)
- Product-kind honesty: [Scientific data model](../data/scientific-data-model.md)
