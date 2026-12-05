import time
import numpy as np
import matplotlib.pyplot as plt

N_ZEROS = 1_000_000
DATA_FILE = "data/zeros6"

t0 = time.time()
print(f"Loading first {N_ZEROS:,} non-trivial Riemann zeta zeros...")
zeros = np.loadtxt(DATA_FILE, max_rows=N_ZEROS)

# 1. Unfold the spectrum: N(T) = (T / 2pi) * ln(T / (2pi * e))
unfolded = (zeros / (2.0 * np.pi)) * np.log(zeros / (2.0 * np.pi * np.e))
spacings = np.diff(unfolded)

# 2. Adjacent Gap Ratio <r>
raw_gaps = np.diff(zeros)
gap_ratios = np.minimum(raw_gaps[:-1], raw_gaps[1:]) / np.maximum(raw_gaps[:-1], raw_gaps[1:])
mean_r = np.mean(gap_ratios)

elapsed = time.time() - t0
print("\n=== QUANTUM CHAOS DIAGNOSTICS ===")
print(f"Zeta Zeros Analyzed       : {len(zeros):,}")
print(f"Elapsed Time              : {elapsed:.2f} s")
print(f"Mean Unfolded Spacing <s> : {np.mean(spacings):.6f}")
print(f"Empirical Gap Ratio <r>   : {mean_r:.6f}")
print(f"Theory GUE (Quantum Chaos): 0.599600")
print(f"Theory Poisson (Random)   : 0.386300")

# 3. Theoretical Wigner-Dyson (GUE) & Poisson PDFs
s = np.linspace(0, 3.2, 500)
p_gue = (32.0 / np.pi**2) * (s**2) * np.exp(-(4.0 / np.pi) * (s**2))
p_poisson = np.exp(-s)

# 4. Plot
plt.figure(figsize=(10, 6), dpi=200)
plt.hist(
    spacings, bins=120, range=(0, 3.2), density=True,
    alpha=0.55, color="#3b75af", edgecolor="none",
    label=f"Riemann Zeta Zeros ($N = {N_ZEROS:,}$)"
)
plt.plot(s, p_gue, color="#b22222", linewidth=2.2, label="Quantum Chaos (GUE)")
plt.plot(s, p_poisson, color="gray", linestyle="--", linewidth=1.8, label="Random / Integrable (Poisson)")

plt.title(r"Montgomery-Odlyzko Law ($N = 10^6$): Riemann Zeros Obey GUE Quantum Chaos", fontsize=13, fontweight="bold")
plt.xlabel(r"Normalized Spacing $s$", fontsize=12)
plt.ylabel(r"Probability Density $P(s)$", fontsize=12)
plt.xlim(0, 3.2)
plt.ylim(0, 1.05)
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend(frameon=True, fontsize=10)
plt.tight_layout()

plt.savefig("figures/riemann_gue_1M.png")
print("\nSaved plot to: riemann_gue_1M.png")
