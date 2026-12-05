cat << 'EOF' > README.md
# Quantum Information, Quantum Chaos & Analytic Number Theory

A hybrid computational research repository combining **Wolfram Language (`QuantumFramework`)** for symbolic/quantum circuit exploration and **Python (`NumPy` / `SciPy`)** for high-$N$ numerical experiments on the Riemann zeta zeros, quantum chaos, and foundational quantum algorithms.

---

## Repository Structure

    quantum-chaos-riemann/
    ├── notebooks/      # Wolfram Language notebooks (QuantumFramework & nonlinear fits)
    ├── scripts/        # Reproducible high-N Python analysis scripts
    ├── figures/        # Publication-grade plots generated from N = 1,000,000 zeros
    ├── LICENSE         # MIT License
    └── README.md

---

## Key Experiments & Empirical Results

### 1. Quantum Computing & Information (`notebooks/`)
Implemented using `Wolfram/QuantumFramework`:
* **CHSH Inequality (Bell Nonlocality):** Simulated entangled Bell states violating the classical $75\%$ bound and achieving the Tsirelson quantum limit ($85.36\%$).
* **Quantum Zeno Effect:** Demonstrated suppression of coherent unitary evolution under frequent projective measurements ($N = 1 \to 50$).
* **Qutrit Entanglement ($d = 3$):** Constructed maximally entangled 2-qutrit states exceeding the 1-bit qubit entanglement entropy limit ($\log_2 3 \approx 1.585$ bits).
* **Grover's Search Algorithm:** Single-query amplitude amplification of target state $|01\rangle$ via phase oracle and diffuser circuits.
* **Quantum Teleportation:** Verified coherent state transfer and the No-Cloning Theorem via the Principle of Deferred Measurement.
* **Shor's Algorithm & QFT:** Factored $N = 15$ by extracting the hidden modular period ($r = 4$) using the Inverse Quantum Fourier Transform.
* **Hilbert–Pólya Quantum Prime Spectroscopy:** Modeled a 6-qubit Hamiltonian with the first 64 non-trivial Riemann zeta zeros ($\gamma_n$) as energy eigenvalues, producing Loschmidt echo resonances directly at prime numbers when evolved at logarithmic time $t = \ln x$.

![Hilbert-Polya Quantum Prime Spectroscopy](figures/hilbert_polya_primes.png)

![Quantum Zeno Effect and Shor QFT Spectrum](figures/quantum_zeno_shor.png)

---

### 2. High-$N$ Montgomery–Odlyzko Law & Finite-Height Deviations (`scripts/riemann_gue_1M.py`)
Analyzed the first **$N = 1,000,000$** non-trivial Riemann zeta zeros:
* **Unfolding-Free Adjacent Gap Ratio:** $\langle r \rangle = 0.607361$ (strongly aligned with GUE quantum chaos $\approx 0.5996$ and far from uncorrelated Poisson $\approx 0.3863$).
* **Finite-Height Effective Repulsion (Wolfram `NonlinearModelFit`):** Quantified the logarithmic finite-height stiffness effect at $N = 10^6$, yielding an effective Dyson index of $\beta_{\text{eff}} = 2.2775$ ($R^2 = 0.99979$) compared to the asymptotic GUE limit ($\beta = 2$).

![Montgomery-Odlyzko Law N=10^6](figures/riemann_gue_1M.png)

![Empirical Best-Fit Effective-Beta Models](figures/riemann_effective_beta.png)

---

### 3. Vertical Zero Positions & Quantum Fluctuations (`scripts/riemann_vertical_1M.py`)
Inverted the smooth Riemann–von Mangoldt counting function via the **Lambert $W_0$ function** (França–LeClair approximation):

$$\tilde{\gamma}_n = \frac{2\pi\left(n - \frac{11}{8}\right)}{W_0\left(\frac{n - 11/8}{e}\right)}$$

Separating the deterministic smooth ladder from the vertical residual $\delta\gamma_n = \gamma_n - \tilde{\gamma}_n$ reveals the chaotic fluctuation term $S(\gamma_n)$, which closely follows a Gaussian distribution ($\sigma \approx 0.328$) consistent with Selberg's Central Limit Theorem.

![Vertical Residuals and S(T) Distribution](figures/riemann_vertical_1M.png)

---

## Reproduction

    # 1. Install dependencies
    pip install numpy scipy matplotlib

    # 2. Download Odlyzko's table of the first 2,001,052 Riemann zeros
    mkdir -p data
    curl -k -L -o data/zeros6 https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6

    # 3. Run the N = 1,000,000 analyses
    python3 scripts/riemann_gue_1M.py
    python3 scripts/riemann_vertical_1M.py

## Attribution & License
* Riemann zeta zero tables are sourced from Andrew Odlyzko's [*Tables of Zeros of the Riemann Zeta Function*](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html).
* Released under the [MIT License](LICENSE).
EOF