# Verification studies (v1.1)

Changes are quoted as (new − old) / old.

## 1. Inlet turbulence intensity (α = 4°, 15c)

| Intensity | Viscosity ratio | Cl | Cd |
|---|---|---|---|
| 5% | 10 | 0.6352832 | 0.01140931 |
| 0.1% | 10 | 0.6353326 | 0.01140392 |

Negligible effect (Cl +0.01%, Cd −0.05%), so 5% was kept.

## 2. Turbulent viscosity ratio (15c)

| α | Viscosity ratio | Cl | Cd |
|---|---|---|---|
| 4° | 10 | 0.635283 | 0.011409 |
| 4° | 1 | 0.635376 | 0.011395 |
| 14.4° | 10 | 1.537729 | 0.030144 |
| 14.4° | 1 | 1.538973 | 0.030037 |

A very small effect (Cd −0.13% and −0.36%). A ratio of 1 was used from here on.

## 3. Domain size

C-type domain; the diameter and the wake length are equal in each case.

| Domain | α (°) | Cells | Cl | Cd | ΔCl vs previous | ΔCd vs previous | max y+ |
|---|---|---|---|---|---|---|---|
| 15.0c | 4 | 360,000.0 | 0.63538 | 0.01140 |  |  | 1.050 |
| 15.0c | 14.4 | 360,000.0 | 1.53897 | 0.03004 |  |  | 2.147 |
| 40.0c | 4 | 405,044.0 | 0.63762 | 0.01097 | +0.35% | -3.76% | 1.088 |
| 40.0c | 14.4 | 405,044.0 | 1.53877 | 0.02812 | -0.01% | -6.38% | 2.221 |
| 80.0c | 4 | 438,438.0 | 0.63870 | 0.01083 | +0.17% | -1.26% | 1.092 |
| 80.0c | 14.4 | 438,438.0 | 1.53948 | 0.02753 | +0.05% | -2.09% | 2.228 |
| 160.0c | 4 | 472,384.0 | 0.63932 | 0.01076 | +0.10% | -0.65% | 1.094 |
| 160.0c | 14.4 | 472,384.0 | 1.54003 | 0.02723 | +0.04% | -1.09% | 2.232 |

![Domain independence](../figures/verification/domain_independence.png)

Drag falls with every enlargement while lift is almost unchanged. The step size shrinks each time, and 160c was chosen with about 1% or less change from 80c.

## 4. Mesh check (α = 12.4°, 160c)

The mesh was refined in all directions, including near the wall.

| Mesh | Cells | Cl | Cd | max y+ | Iterations |
|---|---|---|---|---|---|
| Base | 472,384 | 1.42221 | 0.02067 | 1.984 | 274 |
| Refined | 806,400 | 1.41914 | 0.02084 | 0.893 | 986 |
| Change |  | -0.22% | +0.86% |  |  |

Max y+ drops from 1.98 to 0.89 and Cl and Cd change by less than 1%, so the base mesh was used for the sweep.

Separation at 12.4° starts at x/c ≈ 0.956 on the base mesh and 0.954 on the refined mesh.

![Refined mesh, wall shear](../figures/verification/refined_12p4_x_wall_shear.png)

The earlier v1.0 coarse/medium/fine study (15c, 4°) is in `data/v1.0/`.

## 5. Mesh quality

| Mesh | Cells | Min orthogonal quality | Max aspect ratio |
|---|---|---|---|
| 15c | 360,000 | 0.712 | 50,494 |
| 40c | 405,044 | 0.712 | 136,577 |
| 80c | 438,438 | 0.712 | 276,220 |
| 160c base (v1.1 sweep) | 472,384 | 0.712 | 555,530 |
| 160c refined | 806,400 | 0.704 | 1,044,810 |

The maximum aspect ratio grows strongly with domain size.
