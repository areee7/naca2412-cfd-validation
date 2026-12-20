# Figures

- `polars/`: Cl vs α, Cd vs α and Cd vs Cl comparisons (CFD, NASA experiment clean/grit, XFOIL/XFLR5). Regenerate with `python scripts/make_plots.py`.
- `mesh/`: Coarse, Medium and Fine mesh views (full domain and airfoil zoom).
- `aoa/<angle>/`: Per-angle exports: pressure and velocity contours, velocity pathlines, Cl and Cd vs iteration, residuals, and y+.
  - Only the velocity pathlines use a fixed colour range (0–69 m/s) across all angles. Contours and other plots use per-case scaling. In the pressure contours the suction peak grows with angle, which stretches the colour range, so the background looks progressively redder from 0° to 16.4°.
  - Coarse/Fine monitor plots are kept local.
