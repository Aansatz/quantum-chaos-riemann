# Quantum Information, Quantum Chaos & Analytic Number Theory

A hybrid computational research repository combining **Wolfram Language (`QuantumFramework`)** for symbolic quantum circuits, nonlinear curve fitting, and theoretical exploration with **Python (`NumPy` / `SciPy` / `Matplotlib`)** for large-scale ($N = 1,000,000$) numerical experiments on the Riemann zeta zeros.

---

## Repository Structure

```text
quantum-chaos-riemann/
├── notebooks/      # Wolfram Language notebook (all QuantumFramework & fitting experiments)
├── scripts/        # Reproducible high-N Python analysis scripts
├── figures/        # Publication-grade plots & circuit diagrams (Experiments 1–10)
├── LICENSE         # MIT License
└── README.md
```

---

## Part I: Quantum Information & Algorithms (`Wolfram/QuantumFramework`)

### 1. CHSH Inequality & Bell Nonlocality
Simulated a maximally entangled 2-qubit Bell state $|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$ under optimal local measurement rotations without communication:

| Metric | Classical Bound | Quantum Result (Tsirelson Limit) |
| :--- | :---: | :---: |
| Win Rate across all 4 input pairs $(x,y)$ | $0.7500$ | **$0.8536$** ($\cos^2(\pi/8)$) |

---

### 2. Quantum Zeno Effect (Freezing Evolution via Measurement)
Splitting a full $R_Y(\pi)$ state-flip rotation into $N$ projective measurement steps suppresses unitary evolution, increasing $|0\rangle$ survival probability from $0.0000$ ($N=1$) to **$0.9518$** ($N=50$).

![Quantum Zeno Effect](figures/01_quantum_zeno.png)

---

### 3. Maximally Entangled Qutrit System ($d = 3$)
Constructed a 2-qutrit maximally entangled state $|\Psi\rangle = \frac{|00\rangle + |11\rangle + |22\rangle}{\sqrt{3}}$ in a $3 \times 3$ Hilbert space. Tracing out Qutrit 2 yields a Von Neumann entanglement entropy of **$1.5850$ bits** ($\log_2 3$), exceeding the $1.0$-bit maximum limit of binary qubits.

---

### 4. Shor's Algorithm & Quantum Fourier Transform ($N = 15$)
Factored $N = 15$ using base $a = 7$ on a 3-qubit counting register. Applying the Inverse QFT ($\text{QFT}^\dagger$) converts the modular sequence $\{1, 7, 4, 13, 1, 7, 4, 13\}$ into harmonic peaks at $k \in \{0, 2, 4, 6\}$, extracting period $r = 4$ and prime factors **$\{3, 5\}$**.

![Shor's Algorithm QFT Output](figures/02_shor_qft.png)

---

### 5. Grover's Search Algorithm (2-Qubit Target $|01\rangle$)
Implemented a phase-marking oracle and diffusion operator (inversion about the mean), amplifying the target state $|01\rangle$ from uniform superposition to **$100\%$ measurement probability** in a single query.

![Grover's Search Circuit](figures/03_grover_circuit.png)

---

### 6. Quantum Teleportation & No-Cloning Theorem
Verified coherent state transfer of Alice's secret state ($P(0)=0.6812,\; P(1)=0.3188$) onto Bob's Qubit 3 using the Principle of Deferred Measurement, while confirming that Alice's original qubit is erased to a maximally mixed state ($0.50,\; 0.50$).

![Quantum Teleportation Circuit](figures/04_teleportation_circuit.png)

---

## Part II: Quantum Chaos & Analytic Number Theory (Riemann Zeta Zeros)

### 7. Hilbert–Pólya Quantum Prime Spectroscopy
Modeled a 6-qubit diagonal Hamiltonian whose 64 energy eigenvalues are the first 64 non-trivial Riemann zeta zeros ($\gamma_n$). Evolving a uniform superposition at logarithmic time $t = \ln x$ produces Loschmidt echo interference peaks directly at prime numbers ($P(7) = 0.0886$ vs. composite $P(10) = 0.0031$).

![Hilbert-Polya Quantum Prime Spectroscopy](figures/05_hilbert_polya_primes.png)

---

### 8. Montgomery–Odlyzko Law: From $N = 300$ to $N = 1,000,000$
Unfolded the non-trivial Riemann zeta zeros via $N(T) = \frac{T}{2\pi}\ln\left(\frac{T}{2\pi e}\right)$ and compared nearest-neighbor spacings against the **Gaussian Unitary Ensemble (GUE)** and uncorrelated **Poisson** distributions.

#### Prototype Scale ($N = 300$ Zeros, Wolfram)
![Montgomery-Odlyzko Law N=300](figures/07_montgomery_odlyzko_300.png)

#### Large-Scale Verification ($N = 1,000,000$ Zeros, Wolfram & Python)
* **Unfolding-Free Adjacent Gap Ratio:** $\langle r \rangle = 0.607361$ (aligned with GUE quantum chaos $\approx 0.5996$, far from Poisson $\approx 0.3863$).

![Montgomery-Odlyzko Law N=1M Wolfram](figures/08_montgomery_odlyzko_1M_wolfram.png)

![Montgomery-Odlyzko Law N=1M Python](figures/riemann_gue_1M.png)

---

### 9. Finite-Height Empirical Refinement of the Wigner GUE Surmise
While the asymptotic Wigner GUE surmise ($\beta = 2$, peak $\approx 0.938$) captures the global shape of the spacing distribution, it systematically underestimates the empirical peak ($\approx 0.985$) across the first $N = 10^6$ zeros. At finite height $T$, the zeros exhibit stronger level repulsion—behaving like a finite-dimensional chaotic system with effective matrix dimension $N_{\text{eff}} \approx \ln(T / 2\pi)$ (Keating–Snaith / Bogomolny finite-height stiffness).

Two generalized spacing equations were fitted to the $N = 10^6$ histogram via Wolfram `NonlinearModelFit`:
* **Model 1 — Effective-$\beta$ Wigner Surmise:** $P_{\beta}(s) = A(\beta)\, s^{\beta} e^{-B(\beta) s^2}$ yields **$\beta_{\text{eff}} = 2.2775$** ($R^2 = 0.99977$).
* **Model 2 — Generalized $(\beta, \alpha)$ Fit:** $P(s) = A\, s^{\beta} e^{-B s^{\alpha}}$ yields **$A = 3.7685,\; \beta = 2.2530,\; B = 1.3742,\; \alpha = 2.0315$** ($R^2 = 0.99979$), locking onto both the empirical peak and tail decay.

![Empirical Best-Fit Effective-Beta Models](figures/09_effective_beta_fit.png)

---

### 10. Vertical Zero Positions & Quantum Fluctuations (`scripts/riemann_vertical_1M.py`)
Inverted the smooth Riemann–von Mangoldt counting function via the **Lambert $W_0$ function** (França–LeClair approximation):

$$\tilde{\gamma}_n = \frac{2\pi\left(n - \frac{11}{8}\right)}{W_0\left(\frac{n - 11/8}{e}\right)}$$

Separating the deterministic smooth ladder from the vertical residual $\delta\gamma_n = \gamma_n - \tilde{\gamma}_n$ reveals the chaotic fluctuation term $S(\gamma_n)$, which closely follows a Gaussian distribution ($\sigma \approx 0.328$) consistent with Selberg's Central Limit Theorem.

![Vertical Residuals and S(T) Distribution](figures/riemann_vertical_1M.png)

---

## Reproduction

```bash
# 1. Install Python dependencies
pip install numpy scipy matplotlib

# 2. Download Odlyzko's table of the first 2,001,052 Riemann zeros
mkdir -p data
curl -k -L -o data/zeros6 [https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6)

# 3. Run the N = 1,000,000 analyses
python3 scripts/riemann_gue_1M.py
python3 scripts/riemann_vertical_1M.py
```

## Attribution & License
* Riemann zeta zero tables are sourced from Andrew Odlyzko's [*Tables of Zeros of the Riemann Zeta Function*](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html).
* Authored by **Mehmet Cem ATEŞ** and released under the [MIT License](LICENSE).