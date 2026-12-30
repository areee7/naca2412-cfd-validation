# Parametric sweep method

The v1.1 sweep was run as an Ansys Workbench parametric study.

## Parameters
| Type | Name | Definition |
|---|---|---|
| Input | AOA (°) | angle of attack |
| Inlet | u, v | 32.14·cos(AOA), 32.14·sin(AOA) m/s |
| Output | cd | cos(AOA)·cx + sin(AOA)·cy |
| Output | cl | −sin(AOA)·cx + cos(AOA)·cy |

cx and cy are the force coefficients along the x and y axes.

The base case was 4°. After checking 4° and 14.4°, the remaining design points were updated with 14.4° as the current design point. The Workbench table is in `data/v1.1/design_points_workbench.csv`.

## Why some history plots jump at iteration 155
In the 0°, 8.3°, 12.4° and 16.4° cases, the first 155 iterations of the Cl history are identical to the 14.4° run. They are the 14.4° history, copied along with the current design point, not a calculation at the new angle. The new angle starts after iteration 155 (shaded grey in the plots).

| α | total in report | new iterations |
|---|---|---|
| 0° | 287 | 132 |
| 8.3° | 271 | 116 |
| 12.4° | 274 | 119 |
| 16.4° | 335 | 180 |

## Cross-check
At 4° and 14.4° the parametric results can be compared with the standalone 160c runs. Cd at 4° is the same (0.010758) and at 14.4° differs by about 0.01% (0.027235 vs 0.027232).
