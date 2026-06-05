"""Stylized reconstruction of the Chinchilla-style compute-optimal analysis.

This is a TEACHING TEMPLATE, not a reproduction of the paper's figures or data.
Every number below is synthetic and invented to illustrate two visualization ideas
from Hoffmann et al. 2022, "Training Compute-Optimal Large Language Models":

  A. IsoFLOP profiles - at each fixed compute budget C, sweep model size N and plot
     the loss; the curve is U-shaped and its minimum IS the compute-optimal N.
  B. The frontier      - collect those minima and plot N_opt and D_opt against C on
     log-log axes; both rise with slope ~0.5, i.e. scale model and data equally.

Run:  uv run python tools/plots/chinchilla_isoflop.py
Out:  assets/chinchilla-isoflop-reconstruction.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # headless: write a file, never open a window
import matplotlib.pyplot as plt
import numpy as np

# --- a synthetic loss(N, C) world ----------------------------------------
# Optimal N and D grow as ~C^0.5; the loss floor falls slowly with C.
budgets = np.array([6e18, 2e19, 6e19, 2e20, 6e20, 3e21])      # FLOPs (illustrative)
n_opt = lambda C: 1.0e8 * (C / 6e18) ** 0.5                   # optimal params ~ C^0.5
d_opt = lambda C: 2.0e9 * (C / 6e18) ** 0.5                   # optimal tokens ~ C^0.5
floor = lambda C: 2.20 + 0.45 * (C / 6e18) ** -0.10           # loss floor decreases with C

N = np.logspace(7.3, 11.0, 300)                              # ~20M .. 100B params

fig, (axL, axR) = plt.subplots(1, 2, figsize=(11, 4.4))
colors = plt.cm.viridis(np.linspace(0.12, 0.9, len(budgets)))

# --- Panel A: IsoFLOP profiles -------------------------------------------
for C, col in zip(budgets, colors):
    x = np.log10(N) - np.log10(n_opt(C))      # distance from the optimum, in dex
    loss = floor(C) + 0.18 * x**2             # U-shaped IsoFLOP curve
    axL.plot(N, loss, color=col, lw=1.8, label=f"{C:.0e}")
    i = loss.argmin()
    axL.plot(N[i], loss[i], "o", color=col, ms=6, mec="black", mew=0.6)

axL.set_xscale("log")
axL.set_xlabel("model parameters  N")
axL.set_ylabel("training loss")
axL.set_title("A. IsoFLOP profiles\nmin of each curve = compute-optimal N")
axL.legend(fontsize=7, title="fixed FLOP budget", title_fontsize=7,
           frameon=False, loc="upper center", ncol=3)
axL.grid(True, which="both", ls=":", alpha=0.4)

# --- Panel B: the frontier (log-log => power laws are straight lines) -----
axR.plot(budgets, n_opt(budgets), "o-", color="#d1495b", lw=1.8, ms=6,
         label=r"$N_{\mathrm{opt}}\propto C^{0.5}$  (params)")
axR.plot(budgets, d_opt(budgets), "s-", color="#3a7ca5", lw=1.8, ms=6,
         label=r"$D_{\mathrm{opt}}\propto C^{0.5}$  (tokens)")
axR.set_xscale("log"); axR.set_yscale("log")
axR.set_xlabel("compute budget  C  (FLOPs)")
axR.set_ylabel("optimal value")
axR.set_title("B. Compute-optimal frontier\nparallel slope-0.5 lines = scale N and D equally")
axR.legend(fontsize=8, frameon=False, loc="upper left")
axR.grid(True, which="both", ls=":", alpha=0.4)

fig.suptitle("Chinchilla-style compute-optimal analysis  -  STYLIZED RECONSTRUCTION "
             "(synthetic data, not the paper's figure)", fontsize=10, y=1.02)
fig.tight_layout()

out = Path(__file__).resolve().parents[2] / "assets" / "chinchilla-isoflop-reconstruction.png"
out.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out, dpi=140, bbox_inches="tight")
print("wrote", out)
