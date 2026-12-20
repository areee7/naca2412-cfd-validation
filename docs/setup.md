# Fluent setup summary

Taken from the Fluent setup reports and case files of each run.

## Common to all cases
| Item | Value |
|---|---|
| Solver | Ansys Fluent 2026 R1 (26.1), 2D, double precision, pressure-based, steady |
| Turbulence model | SST k-ω (no transition model) |
| Pressure-velocity coupling | Coupled, pseudo-transient method |
| Discretisation | Pressure: second order; momentum, k, ω: second-order upwind |
| Under-relaxation (explicit) | momentum 0.5, pressure 0.5; k and ω pseudo-relaxation 0.75 |
| Fluid | air, ρ = 1.225 kg/m³, μ = 1.7894×10⁻⁵ kg/(m·s) |
| Reference length / velocity | 1 m / 32.14 m/s (Re = 2.20×10⁶) |
| Inlet | velocity components; turbulence 5% intensity, viscosity ratio 10 |
| Outlet | pressure outlet, 0 Pa gauge; backflow turbulence 5% / 10 |
| Airfoil wall | stationary, no slip, smooth (roughness height 0) |

## Per case
| α (°) | Mesh | Cells | Inlet u (m/s) | Inlet v (m/s) | Min orth. quality | Max aspect ratio |
|---|---|---|---|---|---|---|
| 0 | Medium | 360,000 | 32.1400 | 0.0000 | 0.712 | 50,494 |
| 4 | Coarse | 129,600 | 32.0617 | 2.2420 | 0.694 | 76,146 |
| 4 | Medium | 360,000 | 32.0617 | 2.2420 | 0.712 | 50,494 |
| 4 | Fine | 1,440,000 | 32.0617 | 2.2420 | 0.722 | 25,149 |
| 8.3 | Medium | 360,000 | 31.8034 | 4.6396 | 0.712 | 50,494 |
| 12.4 | Medium | 360,000 | 31.3902 | 6.9016 | 0.712 | 50,494 |
| 14.4 | Medium | 360,000 | 31.1303 | 7.9929 | 0.712 | 50,494 |
| 16.4 | Medium | 360,000 | 30.8324 | 9.0745 | 0.712 | 50,494 |
