# NACA 2412 Validation Report (v1.1)

## 1. Objective
Validate a steady SST k-ω RANS simulation of the NACA 2412 against NASA CR-197497 and XFOIL/XFLR5 at Re = 2.2×10⁶, and find out how much of the v1.0 drag over-prediction came from the numerical setup.

## 2. Approach
v1.0 used a 15c domain, 360k cells and Fluent's default inlet turbulence. For v1.1 the following were tested in order:

1. Inlet turbulence intensity
2. Inlet turbulent viscosity ratio
3. Far-field domain size
4. Mesh refinement on the chosen domain
5. A new parametric sweep over all six angles

Details are in [verification.md](verification.md) and [setup.md](setup.md).

## 3. Results

| α (°) | Cl CFD | Cl clean | err | Cl grit | err | Cd CFD | Cd clean | err | Cd grit | err |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.2113 | 0.200 | +5.6% | 0.170 | +24.3% | 0.00969 | 0.0070 | +38.4% | 0.0100 | -3.1% |
| 4 | 0.6393 | 0.615 | +4.0% | 0.600 | +6.6% | 0.01076 | 0.0075 | +43.4% | 0.0110 | -2.2% |
| 8.3 | 1.0738 | 1.025 | +4.8% | 1.000 | +7.4% | 0.01390 | 0.0100 | +39.0% | 0.0140 | -0.7% |
| 12.4 | 1.4222 | 1.350 | +5.3% | 1.330 | +6.9% | 0.02067 | 0.0185 | +11.7% | 0.0185 | +11.7% |
| 14.4 | 1.5400 | 1.450 | +6.2% | 1.410 | +9.2% | 0.02724 | 0.0230 | +18.4% | 0.0270 | +0.9% |
| 16.4 | 1.5862 | 1.300 | +22.0% | 1.260 | +25.9% | 0.03979 | n/a | n/a | n/a | n/a |

Errors are (CFD − published) / published.

![Cl](../figures/polars/CL_vs_alpha.png)
![Cd](../figures/polars/CD_v1.0_vs_v1.1.png)
![Drag polar](../figures/polars/CD_vs_CL.png)

### 3.1 v1.0, v1.1 and XFOIL

| α (°) | Cl v1.0 | Cl v1.1 | change | Cd v1.0 | Cd v1.1 | change | Cl XFOIL | Cd XFOIL | max y+ |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.2097 | 0.2113 | +0.76% | 0.00979 | 0.00969 | -1.01% | 0.2311 | 0.00539 | 0.743 |
| 4 | 0.6353 | 0.6393 | +0.63% | 0.01141 | 0.01076 | -5.71% | 0.6655 | 0.00603 | 1.094 |
| 8.3 | 1.0685 | 1.0738 | +0.50% | 0.01555 | 0.01390 | -10.65% | 1.1201 | 0.01100 | 1.544 |
| 12.4 | 1.4179 | 1.4222 | +0.30% | 0.02331 | 0.02067 | -11.33% | 1.4074 | 0.01636 | 1.984 |
| 14.4 | 1.5377 | 1.5400 | +0.15% | 0.03014 | 0.02724 | -9.65% | 1.5177 | 0.02127 | 2.233 |
| 16.4 | 1.5870 | 1.5862 | -0.05% | 0.04259 | 0.03979 | -6.58% | 1.5773 | 0.03172 | 2.379 |

The v1.0 to v1.1 difference combines the domain, viscosity ratio and cell count changes. At 4°, the separate tests show the domain accounts for nearly all of it.

## 4. Discussion

### Drag
The larger domain removes a drag excess that grew with angle. Against the with-grit data the error is now −3.1%, −2.2% and −0.7% at 0°, 4° and 8.3°, and +0.9% at 14.4°. At 12.4° it is +11.7%; the cause has not been identified. The published clean and grit Cd values are identical at that angle (0.0185).

A fully turbulent simulation is the closer comparison for a tripped (grit) model, but grit and a smooth fully turbulent wall are not the same thing. Against clean data Cd is 12–43% high.

### Lift
Cl barely changed with any setup test, so the 4–6% excess over clean data below stall is not explained by the domain, inlet turbulence or mesh. XFOIL is also above the experiment at most angles. Possible contributors that were **not tested** include tunnel effects and corrections in the reference data, and the turbulence and transition modelling.

### Stall and separation
The experimental Cl falls between 14.4° and 16.4°. The CFD Cl still rises (1.540 to 1.586).

The signed x-wall shear on the upper surface turns negative ahead of the trailing edge, which means the flow there has reversed. This confirms trailing-edge separation, moving forward as the angle grows:

| α | reversal starts at about x/c |
|---|---|
| 12.4° | 0.956 |
| 14.4° | 0.869 |
| 16.4° | 0.711 |

The refined mesh gives 0.954 at 12.4°, so this location is not sensitive to the mesh. Signed shear was not exported below 12.4°. The reversed region is thin and no large recirculation is visible in the pathlines.

![Separation](../figures/surface/separation.png)

So the CFD does predict separation, but not the loss of lift seen in the experiment.

### Pressure distribution

![Cp at all angles](../figures/surface/cp_all_angles.png)

The suction peak near the leading edge deepens from Cp ≈ −0.5 at 0° to −10.5 at 16.4°. The stagnation value is close to 1, as expected. Individual plots are in `figures/aoa/<angle>/`.

### Flow field

| α | Pressure | Pathlines |
|---|---|---|
| 0° | ![](../figures/aoa/0/pressure_contour.png) | ![](../figures/aoa/0/velocity_pathlines.png) |
| 4° | ![](../figures/aoa/4/pressure_contour.png) | ![](../figures/aoa/4/velocity_pathlines.png) |
| 8.3° | ![](../figures/aoa/8p3/pressure_contour.png) | ![](../figures/aoa/8p3/velocity_pathlines.png) |
| 12.4° | ![](../figures/aoa/12p4/pressure_contour.png) | ![](../figures/aoa/12p4/velocity_pathlines.png) |
| 14.4° | ![](../figures/aoa/14p4/pressure_contour.png) | ![](../figures/aoa/14p4/velocity_pathlines.png) |
| 16.4° | ![](../figures/aoa/16p4/pressure_contour.png) | ![](../figures/aoa/16p4/velocity_pathlines.png) |

Pathlines use a fixed 0–69 m/s range. Check each contour's own colour bar before comparing angles. Velocity, turbulent viscosity ratio, y+, wall shear and history plots are in `figures/aoa/<angle>/`.

## 5. Near-wall resolution and convergence
Max y+ on the airfoil is 0.74 at 0° and rises to 2.38 at 16.4°. It is above 1 from 4° upward.

All cases meet the 1×10⁻⁶ residual target:

| Case | Cells | Iterations | continuity | x-vel | y-vel | k | omega |
|---|---|---|---|---|---|---|---|
| 0° | 472,384.0 | 287.0 | 1.3e-07 | 1.5e-11 | 1.5e-12 | 8.5e-08 | 9.9e-07 |
| 4° | 472,384.0 | 1166.0 | 4.4e-12 | 2.9e-14 | 1.4e-14 | 2.1e-07 | 1.0e-06 |
| 8.3° | 472,384.0 | 271.0 | 2.3e-07 | 4.2e-11 | 1.3e-11 | 9.8e-07 | 8.1e-07 |
| 12.4° | 472,384.0 | 274.0 | 1.2e-07 | 2.7e-11 | 1.0e-11 | 9.8e-07 | 8.0e-07 |
| 14.4° | 472,384.0 | 155.0 | 2.7e-07 | 6.7e-11 | 2.5e-11 | 1.0e-06 | 9.6e-07 |
| 16.4° | 472,384.0 | 335.0 | 8.6e-07 | 2.1e-10 | 6.6e-11 | 9.4e-07 | 8.0e-07 |
| 12.4° refined | 806,400.0 | 986.0 | 6.7e-11 | 7.5e-14 | 3.9e-14 | 3.3e-07 | 1.0e-06 |
| 15c, 4° | 360,000.0 | 651.0 | 2.2e-11 | 4.4e-13 | 5.3e-14 | 5.5e-08 | 1.0e-06 |
| 15c, 14.4° | 360,000.0 | 701.0 | 4.5e-08 | 1.8e-12 | 1.2e-12 | 1.4e-07 | 1.0e-06 |
| 40c, 4° | 405,044.0 | 1047.0 | 3.2e-08 | 1.4e-13 | 2.4e-14 | 3.4e-07 | 1.0e-06 |
| 40c, 14.4° | 405,044.0 | 964.0 | 5.4e-10 | 2.1e-13 | 6.9e-14 | 1.9e-07 | 1.0e-06 |
| 80c, 4° | 438,438.0 | 1073.0 | 3.4e-12 | 4.4e-14 | 3.8e-15 | 1.7e-07 | 1.0e-06 |
| 80c, 14.4° | 438,438.0 | 1107.0 | 1.9e-11 | 2.3e-13 | 1.5e-13 | 2.4e-07 | 1.0e-06 |
| 160c, 4° | 472,384.0 | 1164.0 | 6.2e-13 | 2.4e-14 | 3.1e-15 | 2.1e-07 | 1.0e-06 |
| 160c, 14.4° | 472,384.0 | 1185.0 | 1.9e-11 | 9.9e-14 | 5.8e-14 | 2.6e-07 | 1.0e-06 |

## 6. Limitations
- Fully turbulent: no transition model.
- Steady RANS near stall; no unsteady check.
- The inlet turbulence tests were run on the 15c domain only, and intensity only at 4°. Inlet turbulence decays over a longer distance in the 160c domain, so the value reaching the airfoil will differ.
- Domain study: the last doubling still changes Cd by about 0.7–1.1%. No infinite-domain extrapolation was made.
- Mesh study on 160c: two levels at one angle, so no GCI. The refined mesh changes several things at once.
- Skin friction and wall shear show point-to-point oscillation over roughly the first 10% of chord. The cause has not been investigated.
- Whether the experimental data are wall-corrected has not been verified.
- Sweep cases other than 4° and 14.4° started from a copied 14.4° case (see [parametric-study.md](parametric-study.md)).

## 7. Next steps
1. Transition SST at a few angles, compared with the clean data.
2. URANS at 14.4° and 16.4°.
3. Three-level mesh study with GCI on the 160c domain.
4. Compare Cp distributions with XFOIL and investigate the leading-edge oscillation.

## 8. Reference
Seetharam, H. C., Rodgers, E. J., & Wentz, W. H., Jr. *Experimental Studies of Flow Separation of the NACA 2412 Airfoil at Low Speeds.* NASA CR-197497, NTRS 19950002355. https://ntrs.nasa.gov/citations/19950002355
