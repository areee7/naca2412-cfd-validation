\# NACA 2412 Validation Report



\## Setup \& Mesh Independence

\- \*\*Solver \& model:\*\* Ansys Fluent, steady-state SST k-omega RANS, fully turbulent flow assumption.

\- \*\*Sweep:\*\* 0°, 4°, 8.3°, 12.4°, 14.4°, and 16.4° AoA at Re = 2.20e6 (32.14 m/s).

\- \*\*Mesh:\*\* 360k-cell medium mesh selected after Coarse/Medium/Fine checks (`data/mesh\_independence.csv`).

\- \*\*y+ range:\*\* 0.72 to 2.29 across the sweep (0° to 16.4°).



\## Results Summary

\- \*\*Lift (Cl):\*\* Matches clean wind-tunnel behavior in the linear region; diverges near stall.

\- \*\*Drag (Cd):\*\* Tracks with-grit/tripped data more closely than clean data.



\## Caveats \& Limitations

\- \*\*16.4° convergence:\*\* Iteratively converged with continuity residuals around `3e-6` (above the `1e-6` target).

\- \*\*Color scales:\*\* Universal/locked color ranges were applied \*\*only to velocity pathlines\*\*. Contours, zooms, and other plots use per-case/default scaling due to Fluent min/max limitations.

\- \*\*Excluded artifacts:\*\* Raw Fluent binaries (`.cas`, `.dat`, `.h5`, `.trn`), `index.html`, Coarse/Fine monitor dumps, and the benchmark PDF are omitted.



\## Citation

\- NASA CR-197497 (https://ntrs.nasa.gov/citations/19950002355).

