\# NACA 2412 CFD Validation (Ansys Fluent)



Steady-state SST k-omega RANS validation of the \*\*NACA 2412\*\* airfoil at \*\*Re = 2.20e6\*\* (32.14 m/s) across \*\*0° to 16.4°\*\* angle of attack using a \*\*360,000-cell\*\* medium mesh, benchmarked against \*\*NASA CR-197497\*\* wind-tunnel data (clean and with-grit) and XFOIL/XFLR5 polars.



\## Key Takeaways

\- \*\*Drag:\*\* Aligns closely with "With Grit" wind-tunnel data across the attached sweep (fully turbulent assumption).

\- \*\*Lift:\*\* Tracks "Clean" data in the linear range and diverges near stall.

\- \*\*Near-wall resolution:\*\* `y+` stays between \*\*0.72\*\* (0°) and \*\*2.29\*\* (16.4°).

\- \*\*Convergence note:\*\* `16.4°` is marked iteratively converged (continuity floor around `3e-6`); see `docs/report.md`.



\## Repository Layout

\- `data/` — `aoa\_sweep.csv`, `mesh\_independence.csv`, `naca2412 validation.xlsx`, XFOIL/XFLR5 exports, airfoil coordinates, and source notes.

\- `geometry/` — Airfoil/CAD workbench files.

\- `figures/` — `polars/`, `mesh/`, and per-angle `aoa/` exports.

\- `docs/report.md` — Full validation report, caveats, and citation.



\## Reference

\- Benchmark: NASA CR-197497 (Seetharam, H. C., Rodgers, E. J., & Wentz, W. H., Jr. *Experimental Studies of Flow Separation of the NACA 2412 Airfoil at Low Speeds*. NASA Contractor Report NASA-CR-197497 (Report AR77-3; NTRS Document ID: 19950002355). URL: https://ntrs.nasa.gov/citations/19950002355).

