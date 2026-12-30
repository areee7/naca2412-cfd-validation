"""Regenerate every v1.1 plot and the error table from data/v1.1/.

Usage (from repo root):  python scripts/make_plots.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA, FIG = ROOT / "data" / "v1.1", ROOT / "figures"
ANGLES = {"a0": "0", "a4": "4", "a8p3": "8p3", "a12p4": "12p4", "a14p4": "14p4", "a16p4": "16p4"}
INHERITED = 155  # monitor iterations copied from the 14.4 deg design point
STYLE = {
    "cfd": dict(label="CFD v1.1 (SST k-ω)", color="#1f77b4", marker="o", ls="-"),
    "exp_clean": dict(label="Exp. clean", color="#d62728", marker="s", ls="--"),
    "exp_grit": dict(label="Exp. with grit", color="#ff9900", marker="^", ls="--"),
    "xfoil": dict(label="XFOIL/XFLR5", color="#2ca02c", marker="x", ls=":"),
}
sweep = pd.read_csv(DATA / "aoa_sweep.csv")
v10 = pd.read_csv(ROOT / "data" / "v1.0" / "aoa_sweep_tidy.csv")


def save(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def axes(xlabel, ylabel, title):
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    ax.set(xlabel=xlabel, ylabel=ylabel, title=title)
    ax.grid(alpha=0.3)
    return fig, ax


# Polars
for name, xkey, ykey, xl, yl in [
    ("CL_vs_alpha", "alpha", "cl", "α (°)", "Cl"),
    ("CD_vs_CL", "cl", "cd", "Cl", "Cd"),
]:
    fig, ax = axes(xl, yl, f"NACA 2412, Re = 2.2e6: {name.replace('_', ' ')}")
    for k, st in STYLE.items():
        x = sweep.alpha_deg if xkey == "alpha" else sweep[f"cl_{k}"]
        y = sweep[f"{ykey}_{k}"]
        ax.plot(x[y.notna()], y[y.notna()], **st)
    ax.legend()
    save(fig, FIG / "polars" / f"{name}.png")

# v1.0 against v1.1
for coef in ("cd",):
    fig, ax = axes("α (°)", coef.capitalize(), f"{coef.capitalize()}: v1.0 vs v1.1")
    ax.plot(v10.alpha_deg, v10[f"{coef}_cfd"], "o--", color="grey", label="CFD v1.0 (15c)")
    for k, st in STYLE.items():
        y = sweep[f"{coef}_{k}"]
        ax.plot(sweep.alpha_deg[y.notna()], y[y.notna()], **st)
    ax.legend()
    save(fig, FIG / "polars" / f"{coef.upper()}_v1.0_vs_v1.1.png")

# Errors
err = pd.DataFrame({"alpha_deg": sweep.alpha_deg})
for c in ("cl", "cd"):
    for r in ("clean", "grit"):
        err[f"{c}_err_vs_{r}_pct"] = ((sweep[f"{c}_cfd"] / sweep[f"{c}_exp_{r}"] - 1) * 100).round(1)
err.to_csv(DATA / "errors_vs_experiment.csv", index=False)

# Domain independence
dom = pd.read_csv(DATA / "domain_independence.csv")
fig, axs = plt.subplots(2, 2, figsize=(10, 7))
for row, alpha in enumerate((4, 14.4)):
    d = dom[dom.alpha_deg == alpha]
    for col, c in enumerate(("cl", "cd")):
        ax = axs[row, col]
        ax.plot(d.domain_diameter_c, d[c], "o-")
        ax.set(xscale="log", xticks=d.domain_diameter_c, xticklabels=[f"{v}c" for v in d.domain_diameter_c],
               title=f"{c.capitalize()} at α = {alpha}°", xlabel="Domain diameter")
        ax.minorticks_off()
        ax.grid(alpha=0.3)
save(fig, FIG / "verification" / "domain_independence.png")

# Mesh check and inlet sensitivity (percentage change)
mesh = pd.read_csv(DATA / "mesh_check.csv")
inlet = pd.read_csv(DATA / "inlet_turbulence.csv")
pct = lambda a, b: (b / a - 1) * 100
labels, cl, cd = [], [], []
for study, alpha, name in [("intensity", 4, "TI 5→0.1%, 4°"), ("viscosity_ratio", 4, "VR 10→1, 4°"),
                           ("viscosity_ratio", 14.4, "VR 10→1, 14.4°")]:
    d = inlet[(inlet.study == study) & (inlet.alpha_deg == alpha)]
    labels.append(name); cl.append(pct(*d.cl)); cd.append(pct(*d.cd))
labels.append("Mesh base→refined, 12.4°"); cl.append(pct(*mesh.cl)); cd.append(pct(*mesh.cd))
for a, s in [(4, "4°"), (14.4, "14.4°")]:
    d = dom[dom.alpha_deg == a]
    labels.append(f"Domain 15c→160c, {s}"); cl.append(pct(d.cl.iloc[0], d.cl.iloc[-1])); cd.append(pct(d.cd.iloc[0], d.cd.iloc[-1]))
fig, ax = axes("Change (%)", "", "Effect of each setup change")
y = range(len(labels))
ax.barh([i - 0.2 for i in y], cl, 0.4, label="Cl")
ax.barh([i + 0.2 for i in y], cd, 0.4, label="Cd")
ax.set_yticks(list(y), labels); ax.invert_yaxis(); ax.legend()
save(fig, FIG / "verification" / "setup_sensitivity.png")

# Per-angle plots
for key, folder in list(ANGLES.items()) + [("refined", None)]:
    out = FIG / "aoa" / folder if folder else FIG / "verification"
    pre = "" if folder else "refined_12p4_"
    title = f"α = {folder.replace('p', '.')}°" if folder else "Refined mesh, α = 12.4°"
    res = pd.read_csv(DATA / "history" / f"{key}_residuals.csv", index_col="iteration")
    fig, ax = axes("Iteration", "Residual", f"Residuals, {title}")
    for c in res:
        ax.semilogy(res.index, res[c], label=c, lw=1)
    ax.axhline(1e-6, color="k", ls=":", lw=1)
    ax.legend()
    save(fig, out / f"{pre}residuals.png")

    s = pd.read_csv(DATA / "surface" / f"{key}.csv")
    for col, yl, fname in [("cf", "Skin friction coefficient (magnitude)", "skin_friction"),
                           ("wall_shear_pa", "Wall shear stress (Pa, magnitude)", "wall_shear"),
                           ("y_plus", "y+", "yplus")]:
        fig, ax = axes("x/c", yl, f"{yl.split(' (')[0]}, {title}")
        ax.plot(s.x_m, s[col], ".", ms=2)
        ax.set_ylim(bottom=0)
        save(fig, out / f"{pre}{fname}.png")

    if not folder:
        continue
    h = pd.read_csv(DATA / "history" / f"{key}.csv")
    for c in ("cl", "cd"):
        if c not in h:
            continue
        final = sweep.loc[sweep.alpha_deg == float(folder.replace("p", ".")), f"{c}_cfd"].iloc[0]
        fig, ax = axes("Iteration", c.capitalize(), f"{c.capitalize()} history, {title}")
        ax.plot(h.iteration, h[c], lw=1.2)
        span = 0.15 * abs(final)
        ax.set_ylim(final - span, final + span)
        if key not in ("a4", "a14p4"):
            ax.axvspan(0, INHERITED, color="grey", alpha=0.2, label="copied from the 14.4° design point")
            ax.set_ylim(min(final, sweep.cl_cfd.iloc[4] if c == "cl" else sweep.cd_cfd.iloc[4]) - span,
                        max(final, sweep.cl_cfd.iloc[4] if c == "cl" else sweep.cd_cfd.iloc[4]) + span)
        ax.axhline(final, color="k", ls=":", lw=1, label=f"final = {final:.5g}")
        ax.legend()
        save(fig, out / f"{c}_history.png")
# Pressure coefficient and signed wall shear (Fluent XY exports)
SF = DATA / "surface_fluent"
for key, folder in list(ANGLES.items()) + [("refined", None)]:
    out = FIG / "aoa" / folder if folder else FIG / "verification"
    pre = "" if folder else "refined_12p4_"
    title = f"α = {folder.replace('p', '.')}°" if folder else "Refined mesh, α = 12.4°"
    for col, yl, fname in [("cp", "Cp", "pressure_coefficient"),
                           ("x_wall_shear_pa", "x wall shear (Pa)", "x_wall_shear")]:
        path = SF / f"{key}_{col}.csv"
        if not path.exists():
            continue
        s = pd.read_csv(path)
        fig, ax = axes("x/c", yl, f"{yl.split(' (')[0]}, {title}")
        ax.plot(s.x_m, s[col], ".", ms=2)
        if col == "cp":
            ax.invert_yaxis()
        else:
            ax.axhline(0, color="k", lw=1)
        save(fig, out / f"{pre}{fname}.png")

# Overlays
fig, ax = axes("x/c", "Cp", "Pressure coefficient at all angles")
for key, folder in ANGLES.items():
    s = pd.read_csv(SF / f"{key}_cp.csv")
    ax.plot(s.x_m, s.cp, ".", ms=1.5, label=folder.replace("p", ".") + "°")
ax.invert_yaxis(); ax.legend(markerscale=6)
save(fig, FIG / "surface" / "cp_all_angles.png")

fig, ax = axes("x/c", "x wall shear (Pa)", "Flow reversal near the trailing edge (below zero)")
for key, label in [("a12p4", "12.4°"), ("a14p4", "14.4°"), ("a16p4", "16.4°")]:
    s = pd.read_csv(SF / f"{key}_x_wall_shear_pa.csv")
    ax.plot(s.x_m, s.x_wall_shear_pa, ".", ms=2, label=label)
ax.axhline(0, color="k", lw=1); ax.set_xlim(0.5, 1.0); ax.set_ylim(-0.6, 4); ax.legend(markerscale=5)
save(fig, FIG / "surface" / "separation.png")
print(err.to_string(index=False))
