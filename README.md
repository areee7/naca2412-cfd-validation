# NACA 2412 CFD Validation (Ansys Fluent) · v1.1

2D steady SST k-ω RANS of the **NACA 2412** airfoil at **Re = 2.2×10⁶** (32.14 m/s, chord 1 m) from **0° to 16.4°**, compared with **NASA CR-197497** wind-tunnel data (clean and with grit) and **XFOIL/XFLR5**.

v1.0 is preserved in the [v1.0 release](https://github.com/areee7/naca2412-cfd-validation/releases/tag/v1.0).

v1.0 over-predicted drag. v1.1 is the investigation into why: inlet turbulence, far-field size and mesh were each tested, and the whole sweep was rerun on the improved setup.

![Cd: v1.0 vs v1.1](figures/polars/CD_v1.0_vs_v1.1.png)

## Key results

| α (°) | Cl | Cd | Cl vs clean | Cd vs grit | Cd change from v1.0 |
|---|---|---|---|---|---|
| 0 | 0.2113 | 0.00969 | +5.6% | -3.1% | -1.0% |
| 4 | 0.6393 | 0.01076 | +4.0% | -2.2% | -5.7% |
| 8.3 | 1.0738 | 0.01390 | +4.8% | -0.7% | -10.6% |
| 12.4 | 1.4222 | 0.02067 | +5.3% | +11.7% | -11.3% |
| 14.4 | 1.5400 | 0.02724 | +6.2% | +0.9% | -9.6% |
| 16.4 | 1.5862 | 0.03979 | +22.0% | n/a | -6.6% |

- **The domain was the main setup error.** Going from a 15c to a 160c domain diameter lowers Cd by 5.6% at 4° and 9.3% at 14.4°, while Cl changes by under 0.7%.
- **Drag now agrees closely with the with-grit data** (within about 3% at 0°, 4°, 8.3° and 14.4°). The exception is 12.4° (+11.7%).
- **Cd is still well above the clean data**, as expected with no transition model.
- **Lift is over-predicted** by 4–6% against the clean data from 0° to 14.4°, and by 22% at 16.4°.
- **Stall is not captured.** Cl keeps rising to 16.4°, although signed wall shear shows trailing-edge separation (from x/c ≈ 0.96 at 12.4° to 0.71 at 16.4°).

![Cl vs alpha](figures/polars/CL_vs_alpha.png)

## What was verified

![Effect of each setup change](figures/verification/setup_sensitivity.png)

| Test | Result |
|---|---|
| Inlet turbulence intensity, 5% vs 0.1% | Cd changes by less than 0.1% |
| Turbulent viscosity ratio, 10 vs 1 | Cd changes by less than 0.4% |
| Domain diameter, 15c → 40c → 80c → 160c | Last doubling changes Cd by 0.65% (4°) and 1.09% (14.4°) |
| Mesh refinement at 160c, 12.4° | Cd +0.86%, Cl −0.22% |

## Setup
Ansys Fluent 2026 R1, 2D double precision, pressure-based coupled solver, SST k-ω (fully turbulent), second-order schemes. Structured C-type mesh with 472,384 cells on a 160c domain. Inlet turbulence 5%, viscosity ratio 1. The sweep was run as a Workbench parametric study.

## Documentation
- [Full report](docs/report.md)
- [Verification studies](docs/verification.md)
- [Fluent setup](docs/setup.md)
- [Parametric study method](docs/parametric-study.md)
- [Changelog](CHANGELOG.md)

## Repository layout
- `data/v1.1/`: current results, verification data, residual and force histories, wall distributions
- `data/v1.0/`: original files, kept for comparison
- `figures/`: `polars/`, `verification/`, `aoa/<angle>/`, `mesh_v1.0/`
- `geometry/`: airfoil coordinates and the fluid domains (v1.0: 15c, v1.1: 160c)
- `scripts/make_plots.py`: rebuilds the plots and error table

```bash
pip install pandas matplotlib
python scripts/make_plots.py
```

## Reference
Seetharam, H. C., Rodgers, E. J., & Wentz, W. H., Jr. *Experimental Studies of Flow Separation of the NACA 2412 Airfoil at Low Speeds.* NASA CR-197497. https://ntrs.nasa.gov/citations/19950002355
