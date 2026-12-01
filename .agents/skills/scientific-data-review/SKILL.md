---
name: scientific-data-review
description: >-
  Reviews scientific data models and metocean functionality for units, coordinates,
  time standards, vertical datums, constituents, interpolation, missing values,
  provenance, uncertainty, and validation. Use for domain, API, adapter, or fixture reviews.
---

# Scientific data review

## Workflow

1. Read `docs/data/scientific-data-model.md`.
2. Identify product kind (observation, model forecast/hindcast, harmonic prediction, event, constituents).
3. Check units, WGS84 coordinates, UTC time, vertical reference honesty, provenance, missing values, and uncertainty claims.
4. Require authoritative references for scientific assertions.
5. Reject synthetic data presented as real observations.

## Output

Report findings with severity and a verdict: `PASS` / `PASS WITH NON-BLOCKING NOTES` / `FAIL` / `BLOCKED`.
