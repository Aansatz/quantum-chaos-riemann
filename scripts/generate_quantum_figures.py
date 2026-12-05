import os, numpy as np, matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)

# 1. Hilbert-Polya Quantum Prime Spectroscopy (First 64 Riemann Zeros)
zpath = "data/zeros6" if os.path.exists("data/zeros6") else os.path.expanduser("~/riemann_chaos/zeros6")
zeros = np.loadtxt(zpath, max_rows=64)
x = np.linspace(1.5, 20.0, 2000)
surv = np.abs(np.mean(np.exp(-1j * np.outer(np.log(x), zeros)), axis=1))**2

plt.figure(figsize=(9, 4.2), dpi=200)
plt.plot(x, surv, color="#1d4e89", lw=1.6)
for p in [2, 3, 5, 7, 11, 13, 17, 19]:
    plt.axvline(p, color="#c1121f", ls="--", alpha=0.65, lw=1.0)
plt.title("Hilbert-Polya Quantum Spectroscopy: 64 Zeta Zeros Reveal Primes", fontweight="bold")
plt.xlabel(r"$x = e^t$")
plt.ylabel(r"Survival Probability $|\langle\psi(0)|\psi(t)\rangle|^2$")
plt.grid(True, ls=":", alpha=0.5)
plt.tight_layout()
plt.savefig("figures/hilbert_polya_primes.png")
plt.close()

# 2. Quantum Zeno Effect & Shor's Algorithm QFT Spectrum (2-panel summary)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), dpi=200)

n_meas = np.array([1, 2, 4, 8, 16, 32, 50])
p_surv = np.cos(np.pi / (2 * n_meas))**(2 * n_meas)
ax1.plot(n_meas, p_surv, "o-", color="#6a1b9a", lw=2)
ax1.set_title("Quantum Zeno Effect: Freezing State Evolution", fontweight="bold")
ax1.set_xlabel("Measurements (N)")
ax1.set_ylabel(r"$P(|0\rangle\ \mathrm{Survival})$")
ax1.set_ylim(0, 1.05)
ax1.grid(True, ls=":", alpha=0.6)

dim = 8
psi = np.array([1.0 if pow(7, k, 15) == 1 else 0.0 for k in range(dim)])
psi /= np.linalg.norm(psi)
probs = np.abs(np.fft.ifft(psi) * np.sqrt(dim))**2
ax2.bar(np.arange(dim), probs, color="#00838f", alpha=0.85, edgecolor="black")
ax2.set_title("Shor's Algorithm QFT Output (N = 15, Period r = 4)", fontweight="bold")
ax2.set_xlabel("Measured State (k)")
ax2.set_ylabel("Probability")
ax2.set_ylim(0, 0.5)
ax2.set_xticks(range(dim))
ax2.grid(axis="y", ls=":", alpha=0.6)

plt.tight_layout()
plt.savefig("figures/quantum_zeno_shor.png")
plt.close()
print("Saved: figures/hilbert_polya_primes.png & figures/quantum_zeno_shor.png")
