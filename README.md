# Regularization Barriers, Same-Stream Spectral Separation, and Subcritical Fold Geometry in Iterative $M$-Projections on Planted Ising Models

[![Paper](https://img.shields.io/badge/Paper-PDF-red?style=flat-square&logo=adobeacrobatreader)](paper/short_paper_ising_barriers.pdf)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Certificates](https://img.shields.io/badge/Certificates-60--digit%20Interval%20Verified-success?style=flat-square)](certificates/)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-informational?style=flat-square)](certificates/)

> **Audited Short-Paper Draft** (November 2026)  
> *Preprint & Directed-Rounding Interval Verification Suite*  
> 📄 **Full Manuscript**: [`paper/short_paper_ising_barriers.pdf`](paper/short_paper_ising_barriers.pdf)

---

### 📌 TL;DR

Iterative **sample–filter–refit** loops (e.g., Cross-Entropy Method, STaR, verifier-guided self-improvement) achieve rapid coverage expansion in 1D sequential/autoregressive tasks, but their dynamics in **globally coupled discrete spaces** (e.g., spin glasses, parity codes) face fundamental geometric barriers:
1. **Regularization Barrier**: Any constant-order $L_2$ regularization floor $\lambda_t \ge \frac{n}{n-1}(8\ln(2/\alpha)-3)$ locks iterated full-feature $M$-projections in the paramagnetic phase ($\beta_t \le 1/2$), keeping target mass exponentially suppressed ($2^{-\Omega(n)}$).
2. **Algorithmic, Not Information-Theoretic**: On the **exact same 1-bit verifier stream**, an explicit rank-one spectral estimator reconstructs the planted ground truth in $\widetilde{O}(n^3)$ samples.
3. **Subcritical Fold & Obstructions**: We establish the exact derivative identity linking stationary regularization to the radial Jacobian ($\lambda_*'(\beta) \propto J_{\mathrm{rad}}(\beta)-1$), certify a finite-$n$ fold at $n=500$ via 60-digit interval arithmetic, and prove why standard Fisher-norm tubes fail to close empirical multi-round crossing due to heavy tails and a $\Theta(\sqrt{n \ln n})$ dimensional gap.

---

### 🔄 The Phenomenon at a Glance

```
                       1-Bit Verifier Data Stream: A(y) = 1{ <y, y*>^2 > n }
                                           │
         ┌─────────────────────────────────┴─────────────────────────────────┐
         ▼                                                                   ▼
[ Full-Feature M-Projection ]                                   [ Rank-1 Spectral Estimator ]
  • Isotropic L2 penalty (λt ≥ λc)                                • Second-moment matrix Σ_A
  • Inverse temp locked at βt ≤ 1/2                               • Top eigenvector sign-recovery
  • Target mass trapped at 2^-Ω(n)                                • Exact recovery in O~(n^3) samples
  ❌ Fails (Paramagnetic Lock-In)                                 ✅ Succeeds (Same 1-bit stream!)
```

---

### 🔬 Core Results & Mathematical Boundaries

| Result | Mathematical Statement | Verification / Method |
| :--- | :--- | :--- |
| **Theorem 3.1**<br>*(Paramagnetic Lock-In)* | For canonical $\lambda_t \ge \lambda_{\max}^{\mathrm{CW}}(\alpha, n)$, effective inverse temp satisfies $\beta_t \le 1/2$ for all $t \ge 0$, and $p_t(S_m) \le 2(n+1)e^{-0.443n} = 2^{-\Omega(n)}$. | Analytical (Hubbard–Stratonovich + Donsker–Varadhan cumulant bounds) |
| **Remark 3.2**<br>*(1-Bit Saturation)* | At $n=2000$ with $\lambda = 1/n$, 1000 rounds of population refitting remain trapped at $\beta_t < 1.2$ with target mass $< 8.17 \times 10^{-103}$. | 60-digit directed-decimal interval certificate (`certify_finite_verifier_delay.py`) |
| **Theorem 4.1**<br>*(Spectral Separation)* | On the exact same 1-bit stream, top eigenvector $\hat{v}_1$ of $\widehat{\Sigma}_A = \frac{1}{K}\sum Ya Ya^\top$ achieves $\min_{s \in \{\pm 1\}} \|\mathrm{sign}(\hat{v}_1) - sy^*\|_0 = 0$ with high probability for $K = \widetilde{\Omega}(n^3)$. | Analytical (Davis–Kahan $\sin\Theta$ theorem + Matrix Bernstein) |
| **Theorem 5.1**<br>*(Fold & Log-Convexity)* | Exact identity $\lambda_*'(\beta) = \frac{n}{2\beta}[\frac{n-1}{2}\mathrm{Var}_\beta(X) + \frac{2\lambda_*(\beta)}{n}](J_{\mathrm{rad}}(\beta)-1)$. Gaussian limit $\lambda_*^{\mathrm{Gauss}}(\beta) = \frac{h(a)}{2a(1-a^2)}$ is strictly log-convex with a unique minimum at $\beta^* \approx 0.74705$. | Analytical (exact differentiation of KKT system + log-derivative convexity) |
| **Table 1**<br>*(Finite-$n$ Certificates)* | At $n=500$: certified turning point $\lambda_*'(0.70) < 0 < \lambda_*'(0.80)$; repelling Jacobian $J_{\mathrm{rad}}(0.85) \in [1.0099, 1.0107]$; 1-step low-ridge ($1/n$) handoff to $\beta \in [0.903, 0.904]$. | 60-digit directed-decimal interval certificates (`certify_*.py`) |
| **Propositions 6.1 & 6.2**<br>*(Fisher-Tube Obstructions)* | • $C_4$ sparse alternating cycle exhibits kurtosis $\mathbb{E}[U_Z^4] \approx \frac{n^2}{4k^2}$ (refuting uniform sub-Gaussian tube bounds).<br>• $\Theta(\sqrt{n \ln n})$ dimensional gap between Fisher-norm and operator-norm bounds. | Analytical (combinatorial shell variance + matrix perturbation analysis) |

---

### 📂 Repository Structure

```text
ising-m-projection-barriers/
├── paper/
│   └── short_paper_ising_barriers.pdf     # Complete audited 7-page short paper
├── certificates/
│   ├── certify_gaussian_cycle.py          # Shared directed-interval arithmetic engine (Class I)
│   ├── certify_finite_verifier_delay.py   # Certifies 1000-round saturation at n=2000
│   ├── certify_finite_n_stationary_fold.py# Certifies stationary turning point at n=500
│   ├── certify_finite_n_radial_expansion.py# Certifies repelling Jacobian J_rad > 1 at n=500
│   ├── certify_repeller_low_ridge_switch.py# Certifies 1-step 1/n low-ridge advance
│   ├── certify_c5.py                      # Certifies 2-block ladder bounds at n=200
│   └── *.json                             # Numerical outputs & machine-readable enclosures
├── notes/
│   ├── prior_art_audit.md                 # Detailed alignment & boundaries vs. CEM, CCCP, RSI
│   └── human_review_brief.md              # Claim-by-claim falsification & audit guide
├── LICENSE                                # MIT License
└── README.md
```

---

### ⚡ Reproducing the Certificates

All verification scripts are **100% self-contained**, depend only on the Python standard library (`decimal`, `math`), and use **outward-directed interval rounding** (60–70 decimal digits) to guarantee mathematical enclosure without floating-point errors.

```bash
# Clone the repository
git clone https://github.com/mrhwrn0504/ising-m-projection-barriers.git
cd ising-m-projection-barriers

# Run all finite-n directed-rounding certificates (~30 seconds total)
python certificates/certify_finite_verifier_delay.py
python certificates/certify_finite_n_stationary_fold.py
python certificates/certify_finite_n_radial_expansion.py
python certificates/certify_repeller_low_ridge_switch.py
python certificates/certify_c5.py
```

Each script outputs a structured JSON verification object and asserts that all certified inequalities hold strictly.

---

### ⚖️ Epistemological Discipline & Open Questions

To maintain strict scientific standards, we clearly separate proven results from open conjectures:

* **What is rigorously established**:
  - Unconditional proofs of the constant-order regularization barrier (Theorem 3.1) and same-stream spectral separation (Theorem 4.1).
  - Exact finite-$n$ derivative identity and Gaussian-limit log-convexity (Theorem 5.1).
  - Rigorous computer-assisted interval certificates at $n=500$ and $n=2000$ (Table 1).
  - Quantitative diagnosis of why sub-Gaussian Fisher tubes fail (Propositions 6.1 & 6.2).
* **What remains an open problem**:
  - Size-uniform, multi-round empirical crossing through the critical window $\beta \approx 1$ with bridging-mode preservation remains mathematically open.
  - These results apply to the canonical complete second-order Ising model; direct generalization to over-parameterized deep neural networks trained with SGD is not claimed.

---

### 📖 Citation

```bibtex
@article{ising_m_projection_barriers2026,
  title   = {Regularization Barriers, Same-Stream Spectral Separation, and Subcritical Fold Geometry in Iterative M-Projections on Planted Ising Models},
  author  = {Audited Short-Paper Draft},
  journal = {arXiv preprint},
  year    = {2026}
}
```

---

### 📄 License

This project is licensed under the [MIT License](LICENSE).
