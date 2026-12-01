# Data quality and limitations

**Document type:** Design proposal

## Quality representation

- Prefer explicit quality markers when upstream provides them (e.g. preliminary vs verified).
- Prefer JSON `null` for missing samples in the public API.
- Convert provider sentinels at the adapter boundary.
- Include uncertainty only when the source provides it or a documented method computes it—do not fabricate ± ranges.

## Scientific limitations (general)

- Global model grids often have limited **coastal** skill.
- Model sea level relative to global MSL is not a navigation chart datum.
- Harmonic predictions omit weather-driven surge and other non-tidal contributions unless a source explicitly includes them.
- Combining observations and predictions requires matching or transforming vertical references.

## Consumer warnings

Tide and sea-level products derived from coarse coastal models should carry warnings such as **not for navigation** when upstream documentation requires that caution (for example Open-Meteo Marine sea-level notes).

## Synthetic and test data

- Synthetic fixtures must be labeled synthetic.
- AI-generated or fabricated series must never be presented as real observations or validated model output.
