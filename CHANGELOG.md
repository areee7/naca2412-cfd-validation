# Changelog

## v1.1
**Why:** v1.0 over-predicted drag, so the setup was checked one part at a time.

### Setup changes
| Item | v1.0 | v1.1 |
|---|---|---|
| Domain diameter and wake length | 15c | 160c |
| Cells | 360,000 | 472,384 |
| Turbulence intensity | 5% | 5% (unchanged) |
| Turbulent viscosity ratio | 10 | 1 |
| Sweep method | one case per angle | Workbench parametric study |

### Added
- Turbulence intensity, viscosity ratio, domain size and mesh studies
- Pressure coefficient and signed x-wall shear plots
- Skin friction, wall shear, turbulent viscosity ratio and history plots
- Airfoil coordinate file
- Trailing-edge separation quantified
- `data/v1.1/` and documentation on verification and the parametric method

### Changed
- All six angles rerun. All residuals, including 16.4° continuity, are now below 1×10⁻⁶.
- Cd is lower at every angle; Cl changes by less than 1%.
- **Corrected interpretation:** v1.0 described the 16.4° flow as fully attached, based on streamlines. Signed wall shear in v1.1 shows trailing-edge separation.

### Moved
- v1.0 data is in `data/v1.0/`. v1.0 is preserved in full at the [v1.0 release](https://github.com/areee7/naca2412-cfd-validation/releases/tag/v1.0).

## v1.0
First validation: 15c domain, 360k cells, viscosity ratio 10.
