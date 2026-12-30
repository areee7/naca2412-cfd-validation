# Figures
- `polars/`: Cl vs α, Cd vs α (with v1.0 for comparison) and drag polar
- `verification/`: domain study, setup sensitivity, refined-mesh results
- `surface/`: Cp at all angles and the separation comparison
- `aoa/<angle>/`: contours, pathlines, residuals, Cl/Cd history, Cp, skin friction, wall shear, y+ (x-wall shear from 12.4°)
- `mesh_v1.0/`: v1.0 coarse, medium and fine meshes (15c)

Some angles have no Cd history plot because that monitor was not in the exported report. Line plots are rebuilt by `scripts/make_plots.py`; contour and v1.0 mesh images are Fluent exports.
