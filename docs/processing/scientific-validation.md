# Scientific validation

**Document type:** Design proposal  
**Implementation status:** Methodology only; no validation report packaged in this repository yet

## Goals

- Compare predictions or model sea level against independent references where legally and technically appropriate
- Document error characteristics and coastal limitations honestly
- Prevent overselling model skill

## Suggested practices (when implementation exists)

- Fix coordinate, datum, and unit conventions before computing residuals
- Separate harmonic-only comparisons from full water-level comparisons
- Use published methods and cite data sources with access dates
- Keep non-navigation warnings in consumer-facing outputs where warranted

## Forbidden practices

- Fabricating accuracy metrics or validation plots
- Presenting synthetic fixtures as field observations
- Claiming chart-datum equivalence without an authoritative transform
- Treating Indonesia-focused marketing claims as scientific validation

Authoritative references and primary provider manuals should back scientific assertions. AI-generated explanations are not sufficient without source checks ([CONTRIBUTING](https://github.com/tyorus/open-metocean-api/blob/main/CONTRIBUTING.md)).
