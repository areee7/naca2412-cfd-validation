# Fluent setup (v1.1)

| Item | Value |
|---|---|
| Solver | Ansys Fluent 2026 R1, 2D double precision, pressure-based, steady |
| Turbulence model | SST k-ω |
| Pressure-velocity coupling | Coupled, pseudo-transient (global time step) |
| Discretisation | Pressure second order; momentum, k, ω second-order upwind |
| Explicit relaxation | momentum 0.5, pressure 0.5, k 0.75, ω 0.75 |
| Fluid | ρ = 1.225 kg/m³, μ = 1.7894×10⁻⁵ kg/(m·s) |
| Reference values | area 1 m², length 1 m, velocity 32.14 m/s, depth 1 m |
| Inlet | velocity components; turbulence 5% intensity, viscosity ratio 1 |
| Outlet backflow | 5% intensity, viscosity ratio 1 |
| Domain | C-type, 160c diameter and wake length |
| Mesh | structured quadrilateral, 472,384 cells |
| Residual target | 1×10⁻⁶ |

## Inlet velocity by angle

The airfoil is fixed and the velocity vector is rotated.

| α (°) | u = 32.14·cos α (m/s) | v = 32.14·sin α (m/s) |
|---|---|---|
| 0 | 32.1400 | 0.0000 |
| 4 | 32.0617 | 2.2420 |
| 8.3 | 31.8034 | 4.6396 |
| 12.4 | 31.3902 | 6.9016 |
| 14.4 | 31.1303 | 7.9929 |
| 16.4 | 30.8324 | 9.0745 |

## Mesh statistics

| Mesh | Cells | Min orthogonal quality | Max aspect ratio |
|---|---|---|---|
| 15c | 360,000 | 0.712 | 50,494 |
| 40c | 405,044 | 0.712 | 136,577 |
| 80c | 438,438 | 0.712 | 276,220 |
| 160c base (v1.1 sweep) | 472,384 | 0.712 | 555,530 |
| 160c refined | 806,400 | 0.704 | 1,044,810 |
