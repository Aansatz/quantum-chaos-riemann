"""
Analytical Approximation of Vertical Riemann Zeta Zero Positions (N = 1,000,000)
Uses the Lambert W inversion of the Riemann-von Mangoldt formula (Franca-LeClair)
to separate the deterministic smooth spectrum from the chaotic fluctuation S(T).
"""

import time
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import lambertw

N_ZEROS = 1_000_000
DATA_FILE = "data/zeros6"
OUTPUT_PNG = "figures/riemann_vertical_1M.png"

t0 = time.time()
print(f"Loading first {N_ZEROS:,} Riemann zeta zeros...")
zeros = np.loadtxt(DATA_FILE, max_rows=N_ZEROS)
n = np.arange(1, len(zeros) + 1, dtype=np.float64)

# 1. Analytical vertical position approximation via Lambert W_0
shifted_n = n - 11.0 / 8.0
gamma_pred = (2.0 * np.pi * shifted_n) / lambertw(shifted_n / np.e).real

# 2. Vertical residuals (true minus smooth prediction) and fluctuation term S(gamma_n)
residuals = zeros - gamma_pred
rel_error = np.abs(residuals) / zeros
s_fluctuation = shifted_n - (zeros / (2.0 * np.pi)) * np.log(zeros / (2.0 * np.pi * np.e))

elapsed = time.time() - t0

print("\n=== VERTICAL POSITION APPROXIMATION (LAMBERT W) ===")
print(f"Elapsed Time          : {elapsed:.2f} s")
for idx in [0, 9, 999, 999_999]:
    print(f"n = {idx+1:>7,} | True: {zeros[idx]:11.4f} | Pred: {gamma_pred[idx]:11.4f} | Diff: {residuals[idx]:+7.4f}")

print(f"\nMean Absolute Error   : {np.mean(np.abs(residuals)):.6f}")
print(f"Max Absolute Error    : {np.max(np.abs(residuals)):.6f}")
print(f"Rel. Error at n=10^6  : {rel_error[-1]*100:.7f} %")
print(f"Empirical Std of S(T) : {np.std(s_fluctuation):.5f}")

# 3. Publication-grade 2-panel visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=200)

# Panel A: Vertical residual envelope across n (subsampled for clean plotting)
step = 500
ax1.plot(n[::step], residuals[::step], color="#2a6f97", linewidth=0.5, alpha=0.8)
ax1.axhline(0, color="#b22222", linestyle="--", linewidth=1.2)
ax1.set_title(r"Vertical Residual $\delta\gamma_n = \gamma_n - \tilde{\gamma}_n$ ($N = 10^6$)", fontsize=12, fontweight="bold")
ax1.set_xlabel(r"Zero Index $n$", fontsize=11)
ax1.set_ylabel(r"Height Deviation $\delta\gamma_n$", fontsize=11)
ax1.grid(True, linestyle=":", alpha=0.6)

# Panel B: Distribution of chaotic fluctuation S(gamma_n) vs Gaussian fit
sigma_emp = np.std(s_fluctuation)
x_grid = np.linspace(-1.5, 1.5, 400)
gauss_emp = (1.0 / (sigma_emp * np.sqrt(2 * np.pi))) * np.exp(-0.5 * (x_grid / sigma_emp)**2)

ax2.hist(
    s_fluctuation, bins=120, range=(-1.5, 1.5), density=True,
    alpha=0.55, color="#3b75af", edgecolor="none",
    label=r"Empirical $S(\gamma_n)$ ($N = 10^6$)"
)
ax2.plot(x_grid, gauss_emp, color="#b22222", linewidth=2.0, label=rf"Gaussian ($\sigma = {sigma_emp:.3f}$)")
ax2.set_title(r"Distribution of Quantum Fluctuations $S(\gamma_n)$", fontsize=12, fontweight="bold")
ax2.set_xlabel(r"Fluctuation $S(\gamma_n)$", fontsize=11)
ax2.set_ylabel(r"Probability Density", fontsize=11)
ax2.set_xlim(-1.5, 1.5)
ax2.grid(True, linestyle=":", alpha=0.6)
ax2.legend(frameon=True, fontsize=9.5)

plt.tight_layout()
plt.savefig(OUTPUT_PNG)
print(f"\nSaved plot to: {OUTPUT_PNG}")
