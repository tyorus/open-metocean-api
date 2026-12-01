# Normalization

**Document type:** Design proposal

Normalization is the adapter-boundary conversion from provider-native structures into the [scientific data model](../data/scientific-data-model.md).

## Typical mapping steps

| Step | Action |
|---|---|
| Time | Convert to UTC instants |
| Variable | Map native names → canonical codes; keep native name in provenance |
| Unit | Convert to canonical SI where needed; record unit |
| Vertical reference | Copy from upstream meaning; use `unknown` if absent—never invent LAT/CD |
| Product kind | Classify observation / forecast / hindcast / harmonic / event |
| Missing values | Replace sentinels with null |
| Quality | Map upstream flags into a small shared vocabulary when possible |
| Attribution | Attach required credit strings |

## Temporal processing

- Enforce `start < end` on request windows
- Clip or reject windows that exceed configured maximum spans (protects upstream quotas once live)
- Do not invent calendar conventions beyond what upstream and UTC conversion require

## Spatial processing

- Point queries use WGS84 lat/lon
- Grid providers select a sample (nearest or interpolated) and **must** record the method
- Station providers key off station identifiers rather than silent nearest-station guesses unless explicitly designed

## Interpolation

If interpolation is used:

- Document the method in provenance (`nearest_grid_point`, `bilinear`, …)
- Prefer failing with a clear error over undocumented smoothing
- Do not present interpolated values as direct gauge observations
