"""Regenerate validation plots and the error table from data/aoa_sweep_tidy.csv.

Usage (from repo root):  python scripts/make_plots.py
Outputs: figures/polars/*.png and data/errors_vs_experiment.csv
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "aoa_sweep_tidy.csv")
out = ROOT / "figures" / "polars"
out.mkdir(parents=True, exist_ok=True)

# One colour/marker per source, used in every figure.
STYLE = {
    "cfd":        dict(label="CFD (SST k-ω)",   color="#1f77b4", marker="o", ls="-"),
    "exp_clean":  dict(label="Exp. clean",      color="#d62728", marker="s", ls="--"),
    "exp_grit":   dict(label="Exp. with grit",  color="#ff9900", marker="^", ls="--"),
    "xfoil":      dict(label="XFOIL/XFLR5",     color="#2ca02c", marker="x", ls=":"),
}

def series(coef):
    return {
        "cfd": df[f"{coef}_cfd"], "exp_clean": df[f"{coef}_exp_clean"],
        "exp_grit": df[f"{coef}_exp_grit"], "xfoil": df[f"{coef}_xfoil"],
    }

def plot(xs, ys, xlabel, ylabel, title, fname):
    fig, ax = plt.subplots(figsize=(7, 5))
    for key, y in ys.items():
        s = STYLE[key]
        m = y.notna()
        ax.plot(xs[m], y[m], color=s["color"], marker=s["marker"], ls=s["ls"],
                lw=1.6, ms=6, label=s["label"])
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.set_title(title)
    ax.grid(alpha=0.3); ax.legend()
    ax.set_xlim(left=0); ax.set_ylim(bottom=0)
    fig.tight_layout(); fig.savefig(out / fname, dpi=200); plt.close(fig)

a = df["alpha_deg"]
plot(a, series("cl"), "α (°)", "Cl", "NACA 2412, Re = 2.2e6: Cl vs α", "CL_vs_alpha.png")
plot(a, series("cd"), "α (°)", "Cd", "NACA 2412, Re = 2.2e6: Cd vs α", "CD_vs_alpha.png")

# Drag polar: x = Cl of each source
fig, ax = plt.subplots(figsize=(7, 5))
for key in STYLE:
    s = STYLE[key]
    cl, cd = series("cl")[key], series("cd")[key]
    m = cd.notna()
    ax.plot(cl[m], cd[m], color=s["color"], marker=s["marker"], ls=s["ls"],
            lw=1.6, ms=6, label=s["label"])
ax.set_xlabel("Cl"); ax.set_ylabel("Cd"); ax.set_title("NACA 2412, Re = 2.2e6: drag polar")
ax.grid(alpha=0.3); ax.legend(); ax.set_xlim(left=0); ax.set_ylim(bottom=0)
fig.tight_layout(); fig.savefig(out / "CD_vs_CL.png", dpi=200); plt.close(fig)

# Percent error of CFD vs experiment: (CFD - exp) / exp * 100
err = pd.DataFrame({"alpha_deg": a})
for coef in ("cl", "cd"):
    for ref in ("clean", "grit"):
        err[f"{coef}_err_vs_{ref}_pct"] = (
            (df[f"{coef}_cfd"] - df[f"{coef}_exp_{ref}"]) / df[f"{coef}_exp_{ref}"] * 100
        ).round(1)
err.to_csv(ROOT / "data" / "errors_vs_experiment.csv", index=False)
print(err.to_string(index=False))
