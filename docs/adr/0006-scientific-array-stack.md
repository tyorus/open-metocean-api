# ADR 0006 — Scientific array stack (Xarray / NumPy; NetCDF / Zarr)

## Context

Tidal constituent grids and sea-level fields are multidimensional scientific arrays. The health scaffold does not yet process them. Prior docs said NumPy/Xarray arrive “when required later,” which must not be read as rejecting them.

## Decision

When scientific grid/model processing is introduced, use **NumPy** and **Xarray** for array semantics, **NetCDF** for interoperable source/products, and **Zarr** when chunked random access is needed. Add **Dask** only when workloads justify it.

## Status

Accepted

**Accepted by:** project owner (R2-A authorization, 2026-12-02)  
**Note:** Dask remains optional and is not introduced without demonstrated need.  
**Implementation note (Track B):** NumPy and Xarray are used for EOT20 NetCDF constituent access; Zarr/Dask are not introduced.

## Consequences

- Aligns with metocean community tooling  
- Dependencies are added only when processing work begins (not in this docs-only phase)  
- Getting-started docs describe these as intended stack, implementation deferred  

## Alternatives

- Pure NumPy without Xarray — more boilerplate for CF/NetCDF  
- Cloud-native-only Zarr from day one — unnecessary for $0 local-first  
