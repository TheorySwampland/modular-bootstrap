# Source and claim audit

**Checked:** 9 September 2026. Companion to the [English research survey](large-c-modular-bootstrap.md).

## Search scope and evidence policy

The survey followed the main citation chains for Virasoro dimension-gap bounds, HKS thermodynamics, lightcone modular bootstrap, Tauberian estimates, sphere packing, Narain theories, scalar-only crossing, and integer-degeneracy constraints. Additional searches targeted “large c modular bootstrap”, “modular bootstrap 2025”, “modular bootstrap 2026”, and stronger ST-fixed-point claims.

Primary evidence consists of arXiv records and full texts, journal records where relevant, and the mathematical manuscript identified below. Search-result crawl dates were not treated as publication dates. Seminar announcements and secondary discussions were used to locate papers, not to establish a theorem. This search is selective and cannot certify that every relevant paper through the research date has been found.

The main note distinguishes analytic theorems, numerical exclusions, asymptotic extrapolations, conjectures, and candidate spectra. Bibliographic inclusion is not an endorsement of every claim in a paper. The checks below are limited independent checks performed for this survey, not an account of a published community consensus.

## 1. The 2026 sphere-packing update

The primary source is OpenAI, [*Ten Advances in Mathematics and Theoretical Computer Science*](https://cdn.openai.com/pdf/ten-proofs-oai.pdf), **updated 6 August 2026**, 253 pages. Chapter 1, Theorem 1.1, printed p. 2 (PDF page 6, counting from 1), gives

$$\lim_{d\to\infty}\mathrm{LP}_d^{1/d}=\sqrt{\frac{e}{2\pi}}.$$

Theorem 1.2, printed p. 3 (PDF page 7), gives A_±(d)/√d→1/π. The statements, version, and normalization were checked; the full proof was not independently audited.

[Afkhami-Jeddi et al., arXiv:2006.02560, §§2.2–2.3 and Conjecture 3.2](https://arxiv.org/abs/2006.02560) supplies the dictionary d=2c, Δ=r²/2. Thus r∼√d/π gives Δ/c→1/π² directly. This route avoids assuming the conjectural finite-d lifting between Fourier-odd and full Cohn–Elkies functionals. The conclusion concerns a bounding method, not saturating CFTs; no Virasoro transfer is asserted.

The update was initially located through Andrew Salmon's [arXiv:2609.03736](https://arxiv.org/abs/2609.03736), submitted **3 September 2026**, which cites the Chapter 1 result while proving a binary-code analogue. Salmon's abstract is corroborating context; the primary sphere-packing manuscript above was checked directly.

## 2. Gliozzi's elliptic-point bounds

### arXiv:1908.00029, version 4

[*Modular Bootstrap, Elliptic Points, and Quantum Gravity*](https://arxiv.org/abs/1908.00029), first submitted in 2019 and published in *Physical Review Research* in 2020, derives a near-BTZ odd-spin bound

$$\Delta_{\mathrm{odd},1}<\frac{c-1}{12}+\frac{1}{2\sqrt3\pi}.$$

The proof uses a stronger finite-truncation hypothesis: Eq. (20), PDF p. 4, assumes that m retained terms reproduce the signs of n₀ equations with m<n₀. Convergence of each spectral sum alone does not imply that inequality. The analysis also uses large-c equations without conserved-current contributions. The survey therefore records this as a **conditional elliptic-point result**, rather than replacing the unconditional Virasoro bounds by its abstract's coefficient.

### arXiv:2007.00684, version 3

[*Three-dimensional quantum gravity according to ST modular bootstrap*](https://arxiv.org/abs/2007.00684) claims an extension using Cardy growth to truncate the spectrum near Δ_m∼c/3. Section 2 controls suppression for each fixed finite derivative order n, while the later algebraic contradiction uses the first m+1 equations. An application in a large-c family needs uniform error control when m=m(c) grows; fixed-n asymptotics do not supply this automatically. The invoked Cardy estimate also carries a sparseness assumption.

This is an **audit concern about the interchange of limits and spectral truncation**, not a complete disproof of the claimed conclusion. No explicit later primary-paper rebuttal was identified in this bounded search. The survey does not use it as an established universal no-go theorem.

## 3. Direct checks of Tierz's 2025 preprint

[Miguel Tierz, *Finite Gauss–Sum Modular Kernels: Scalar Gap and a Pure AdS₃ Gravity No–Go Theorem*, arXiv:2512.00361v1](https://arxiv.org/html/2512.00361v1), dated 29 November 2025, claims a scalar bound and a universal pure-gravity obstruction. Several displayed formulas fail elementary checks as written:

- **Lemma 2.1:** at n=1,z=0 its right-hand side is sech(iπ/2), which has a pole. The left-hand integral is absolutely convergent, with absolute value at most ∫sech(πw)dw=1.
- **Lemma 2.2:** at n=3 the defined Gauss sum is 1+exp(2πi/3)+exp(2πi)=3/2+i√3/2. The stated formula instead gives −3i.
- **Lemma 4.2, §4.3:** 0=A_vac+∫Φρ, with A_vac<0 and Φ,ρ≥0, permits cancellation. These signs do not yield the claimed contradiction.

These checks are sufficient reason not to adopt the stated scalar bound or no-go theorem as established in this survey. They are **our checks of the written formulas**, not a cited external refutation or an assessment of every possible corrected argument.

## 4. Interpretation checks applied to the main note

| Issue | Treatment |
|---|---|
| Central-charge factor of two | c means each chiral central charge; c_tot=2c |
| Classical versus primary threshold | Δ=c/12 and (c−1)/12 are kept distinct |
| HKS Cardy threshold | Guaranteed averaged regime starts at fixed Δ/c>1/6, not merely Δ>c/12 |
| Angular universality | 2018 strengthened twist assumption is distinguished from the 2024/2025 proof under the original cutoff |
| Numerical gap slope | 1/9.08 is identified as a limiting numerical estimate, not a proved exact asymptotic constant |
| New sphere-packing theorem | Applied only to its U(1)^c spinless LP dictionary |
| Positive twist gap | Excludes nonidentity chiral primaries; not silently imposed on general CFTs |
| Near-extremal theorems | Fixed-c limits are separated from uniform large-c families and their J≫c³ regime |
| Genus-one candidates | Modular invariance and positivity do not establish a complete CFT |
| Integrality | Low-c improvements are not promoted to a new large-c coefficient |

No new bootstrap computation was performed for this literature survey. The proposed computational directions in the main note remain research suggestions, not numerical results.
