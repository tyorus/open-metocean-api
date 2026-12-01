# Data provenance and attribution

**Document type:** Design proposal

Every public series should carry enough metadata for a consumer to know **where values came from** and **how they may be credited**.

## Provenance fields (proposed)

| Field | Purpose |
|---|---|
| `provider_id` | Stable slug (e.g. `open_meteo`, `eot20`, `noaa_coops`) |
| `dataset_id` | Dataset or product identifier |
| `model_id` / `model_version` | When distinct and known |
| `native_variable` | Upstream variable name |
| `spatial_resolution` / `temporal_resolution` | When known |
| `interpolation_method` | e.g. nearest grid point, bilinear, unknown |
| `source_url` | Documentation or dataset landing page |
| `license_id` | Provider/dataset license label when known |

## Attribution

- Software licensing (this project) is separate from dataset and API terms.
- Responses that include upstream data should include attribution text sufficient for upstream requirements.
- Do not imply endorsement by NOAA, CNES/AVISO, Open-Meteo, BIG, or other agencies without permission.
- Do not claim redistribution rights beyond what each upstream permits.

## Licensing honesty

Project source code is **AGPL-3.0-or-later** (see the repository `LICENSE`). Third-party dataset and API licenses remain those of their publishers and are separate from the AGPL. See the [provider catalog](provider-catalog.md) for researched caveats and unresolved items.
