# NACA 2412 CFD Validation (Ansys Fluent)

Steady-state SST k-ω RANS simulation of the **NACA 2412** airfoil at **Re = 2.2×10⁶** (32.14 m/s, chord 1 m), swept from **0° to 16.4°**, validated against **NASA CR-197497** wind-tunnel data (clean and with grit) and **XFOIL/XFLR5**.

![Cl vs alpha](figures/polars/CL_vs_alpha.png)

## Key results

| α | Cl error vs clean exp. | Cd error vs grit exp. |
|---|---|---|
| 0° | +5% | −2% |
| 4° | +3% | +4% |
| 8.3° | +4% | +11% |
| 12.4° | +5% | +26% |
| 14.4° | +6% | +12% |
| 16.4° | **+22%** | n/a |

- **Lift (pre-stall):** over-predicted by 3–6% from 0° to 14.4°. XFOIL shows a similar bias.
- **Stall is not captured.** Experimental Cl peaks near 14.4° and then falls. The steady-RANS Cl keeps rising, and the 16.4° streamlines stay attached to the trailing edge.
- **Drag:** closer to the with-grit data than the clean data, as expected for a fully turbulent simulation. It matches well at 0° and 4° but is over-predicted by 11–26% from 8.3° upward.
- **Mesh error is small:** Coarse/Medium/Fine differ by ≤0.12% in Cd and ≤0.09% in Cl at 4°. The gap to experiment is therefore due to modelling and setup, not mesh resolution.
- **Near-wall resolution:** y+ = 0.72 at 0° to 2.29 at 16.4°.

## Setup (summary)
Ansys Fluent 2026 R1, 2D, steady pressure-based coupled RANS, SST k-ω, fully turbulent, second-order upwind. Inlet turbulence 5% / viscosity ratio 10 (Fluent defaults). Structured C-type mesh, 360k cells (medium). C-type domain: 7.5-chord radius arc centred at 10% chord, with the wake region extending 15 chords downstream. Full details, limitations and next steps are in [`docs/report.md`](docs/report.md).

## Repository layout
- `data/`: `aoa_sweep_tidy.csv`, `mesh_independence_tidy.csv`, `errors_vs_experiment.csv`, original sweep files, XFOIL/XFLR5 exports, airfoil coordinates
- `scripts/make_plots.py`: regenerates all polars and the error table from the tidy CSV (`python scripts/make_plots.py`)
- `figures/`: `polars/`, `mesh/`, per-angle `aoa/` streamlines
- `geometry/`: airfoil and CAD workbench files
- `docs/report.md`: full report

## Reproduce the plots
```bash
pip install pandas matplotlib
python scripts/make_plots.py
```

## Reference
Seetharam, H. C., Rodgers, E. J., & Wentz, W. H., Jr. *Experimental Studies of Flow Separation of the NACA 2412 Airfoil at Low Speeds.* NASA CR-197497 (Report AR77-3). https://ntrs.nasa.gov/citations/19950002355
