# Source audit for conjecture C

Checked on 11 September 2026. This is a focused primary-source audit for the class in [the statement](../input/statement.md), following the supplied [source audit](../input/source/notes/source-audit.md) and [survey](../input/source/notes/large-c-modular-bootstrap.md). The root [entry](../ENTRY.md) was read in full. The audit checks claim statements, normalization, and selected proof dependencies; it does not independently reprove every cited theorem or certify an exhaustive literature search.

## Current conclusion

The strongest established universal asymptotic dimension-gap coefficient verified in this search is the Hartman–Mazáč–Rastelli coefficient

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}c\leq \mu_V,
\qquad \mu_V=0.1176008\ldots=\frac1{8.503345\ldots}.
\]

This remains above the conjectured \(1/12\). The stronger elliptic-point claims examined below do not supply an audited proof for the full class. No counterexample satisfying all the discrete, integer, full modular conditions was identified. These are conclusions about the sources checked, not an assertion that a universal negative literature search is possible.

## Normalization and applicability

Here \(c_L=c_R=c\), so total central charge is \(2c\). The observable is \(\Delta=h+\bar h\) over all nonvacuum Virasoro primaries. A bound written in these conventions as \(c/12\) would be \(c_{\mathrm{tot}}/24\). The character threshold is \((c-1)/12\), distinct from the classical threshold by an order-one shift.

The map from the unit's torus class to a positive spinless spectrum is direct: retain each \(\Delta_a=h_a+\bar h_a\), combine equal dimensions with positive weights, and restrict to \(\tau=iy\). Its Laplace convergence follows from the unit's thermal condition, while full modular invariance implies imaginary-axis \(S\) crossing. Thus an upper functional for this larger positive class applies to every \(Z\in\mathcal T_c\), without requiring OPE consistency, parity, or existence of an actual CFT.

No nonidentity chiral primary means \(h_a,\bar h_a>0\) individually. It does not, from the stated kinematic assumptions alone, imply a uniform twist gap

\[
\inf_a 2\min(h_a,\bar h_a)>0.
\]

For example, weight pairs \((n+1/n,1/n)\) have integer spin, locally finite dimension, and positive weights but twist tending to zero. This is only a kinematic illustration; it is not claimed to be a modular spectrum. A lightcone theorem imposing a uniform positive twist gap therefore needs an additional applicability argument.

## Established dimension bound

[Hartman–Mazáč–Rastelli, *Sphere Packing and Quantum Gravity*, arXiv:1905.01319v2](https://arxiv.org/abs/1905.01319v2), revised 17 September 2019, published in JHEP 12 (2019) 048. The [full text, §2.2](https://arxiv.org/html/1905.01319v2#S2.SS2) uses the unit's nonvacuum characters and vacuum factor \((1-q)^2\). Its spinless restriction sums all spins; it is not a scalar projection. Positivity of multiplicities is sufficient for the functional argument.

In [§7.3](https://arxiv.org/html/1905.01319v2#S7.SS3), the functional combines \(\beta\) and \(\widetilde\alpha\). The optimized saddle condition is \(z_0(\mu_V)=1-z_0(0)\); the Virasoro value is the coefficient stated above. The end of that section addresses positivity above \(\Delta/c=1/8\) separately. The boundary value of the optimized parameter is approached through strict vacuum positivity. The result therefore supplies arbitrarily small positive slack in the asymptotic coefficient, which is sufficient for a limsup bound and does not require the optimizing spectrum to exist. This audit verifies the transfer and the published derivation's scope; it is not an independent proof of the analytic-functional construction.

## Elliptic-point claim

[Gliozzi, *Modular Bootstrap, Elliptic Points, and Quantum Gravity*, arXiv:1908.00029v4](https://arxiv.org/abs/1908.00029v4), revised 26 April 2020, published in Physical Review Research 2, 013327. The [full text](https://arxiv.org/html/1908.00029v4) claims a lowest odd-spin primary below

\[
\Delta_+=\frac{c-1}{12}+\frac1{2\sqrt3\pi}.
\]

The paragraph following the alternating moment inequalities explicitly introduces the stronger hypothesis \(m=p+q<n_0\): one truncation with \(m\) retained terms must preserve the signs of \(n_0\) equations. In the current HTML rendering this is Eq. (27); the supplied audit cites PDF Eq. (20), so identify the displayed inequality when cross-checking formats. Convergence of each moment gives some truncation length for each finite set of equations, but does not imply that this length is smaller than the number of equations. Consequently the conditional algebraic result cannot replace the universal baseline.

There is also an unresolved uniformity issue in the displayed large-\(c\) reduction: the exact second sum rule includes \(J_a^2\), whereas the subsequently asserted pure dimension moments do not. With \(J_a=O(c)\), this term is of the same order as \((\Delta_a-\Delta_+)^2\). Its removal requires justification for the weighted sum, not just an expansion at bounded spin.

## Cardy truncation claim

[Gliozzi, *Three-dimensional quantum gravity according to ST modular bootstrap*, arXiv:2007.00684v3](https://arxiv.org/abs/2007.00684v3), revised 3 November 2020. In [§2](https://arxiv.org/html/2007.00684v3#S2), Eq. (8) invokes sparse-spectrum Cardy asymptotics. Eqs. (10)–(13) then use tail suppression for each fixed finite derivative order to retain levels through roughly \(\Delta_m\sim c/3\). The algebraic contradiction needs the first \(m+1=p+q+1\) inequalities. Since \(m\) varies with the theory and central charge, the stated fixed-order estimates do not establish their simultaneous validity for these growing orders.

To see the scale of the missing estimate, write \(\Delta=\lambda\Delta_+\). The proposed Cardy integrand has exponential part

\[
\exp\!\left\{\pi\Delta_+\bigl[4\sqrt{\lambda-1}-\sqrt3\lambda\bigr]
+n\log(\lambda-1)\right\}.
\]

At every fixed \(\lambda>4\), the first exponent is negative of order \(c\); this dominates for fixed \(n\). It need not dominate when \(n\) grows with \(c\), and the paper gives no bound connecting \(m\) to the necessary derivative range. Merely observing that both integers are finite for each fixed theory does not settle this issue.

Sparseness is not necessarily an independent obstruction under a contradiction to C: a primary gap above \((1/12+\varepsilon)c\) leaves only vacuum descendants in the usual light sector for sufficiently large \(c\). That sector can satisfy the required sparseness. Even granting the Cardy estimate, the derivative and truncation uniformity gap remains. This audit does not disprove the claimed physical conclusion or rule out a repaired proof.

## Direct formula failure in the 2025 claim

[Tierz, *Finite Gauss–Sum Modular Kernels: Scalar Gap and a Pure AdS₃ Gravity No–Go Theorem*, arXiv:2512.00361v1](https://arxiv.org/abs/2512.00361v1), submitted 29 November 2025; the arXiv record still lists only v1. The [full text](https://arxiv.org/html/2512.00361v1) retains all three formula problems reported in the supplied audit:

* Lemma 2.1 at \(n=1,z=0\) equates a convergent integral of absolute value at most \(\int_{\mathbb R}\operatorname{sech}(\pi w)\,dw=1\) to \(\operatorname{sech}(i\pi/2)\), which has a pole.
* Lemma 2.2 at \(n=3\) gives \(-3i\), whereas its defined finite sum is \(1+e^{2\pi i/3}+1=3/2+i\sqrt3/2\).
* Lemma 4.2 applies \(0=A_{\rm vac}+\int\Phi\rho\) with \(A_{\rm vac}<0\) and \(\Phi,\rho\geq0\). Those signs permit cancellation and give no gap contradiction.

These elementary checks concern the formulas as written and suffice to withhold the claimed universal scalar and no-go conclusions. No external rebuttal is being asserted.

## Recent source and adjacent result

| Primary source and checked version | Claim-specific evidence | Consequence for C |
|---|---|---|
| [Benjamin et al., *Descending into the Modular Bootstrap*, 2604.01275v3](https://arxiv.org/html/2604.01275v3), 2 August 2026 | Introduction, Eq. (1), and §§6–7 study truncated numerical solutions around \(c\in(1,8/7)\), with an additional scan through \(c=1.20\); conclusions discuss integrality-sensitive numerical evidence. | A relevant development beyond the supplied review's principal list, but no universal large-\(c\) bound or exact unbounded witness family. |
| [Pal–Qiao–van Rees, *Universality of the microcanonical entropy at large spin*, 2505.02897v1](https://arxiv.org/html/2505.02897v1), 5 May 2025 | §2 imposes \(2T_{\rm gap}>0\); Theorem 4.4 controls large-spin smeared density, and §5 explicitly leaves quantitative finite-spin errors in terms of \(c,T_{\rm gap},\widetilde Z(2\pi,2\pi)\) for further work. | A twist/large-spin theorem with additional hypotheses. Since \(\Delta=|J|+t\), small twist at large spin does not imply a low all-spin dimension gap. |
| [Benjamin–Chang–Fitzpatrick–Ramella, *Properties of scalar partition functions of 2d CFTs*, 2505.18314v1](https://arxiv.org/abs/2505.18314v1), 23 May 2025 | The abstract states scalar crossing and a high-temperature remainder involving the modular integral, light states, and zeta zeros. | A candidate analytic input; the checked claim is not a universal scalar gap theorem at \(c/12\). This item was checked at abstract level only. |
| [Di Ubaldo–Perlmutter, *AdS₃ Pure Gravity and Stringy Unitarity*, 2308.01787v1](https://arxiv.org/html/2308.01787v1), 3 August 2023 | Discussion and the scalar densities explicitly retain a continuous black-hole component and discuss coarse-graining. | Positivity and full modular invariance do not make this a discrete integer spectrum in \(\mathcal T_c\). |

## Search record and remaining check

The second continuation completed a [full scalar-crossing audit](scalar-crossing-route.md) of 2505.18314v1 and selected 2026 follow-ups. It supersedes the abstract-only scope of that row above for this particular source. The new note records the Mellin-interchange assumption, a uniform transformed-heavy-term bound, and the explicit signed scalar correction required by a violating gap. It does not improve the applicable universal asymptotic coefficient.

The search used combinations of “modular bootstrap”, “dimension gap”, “large c”, “analytic”, “2025”, and “2026”, and directly reopened the HMR and both Gliozzi arXiv records. Primary full text was preferred over search snippets. The 2026 numerical paper was checked at its latest listed revision; no stronger applicable analytic theorem was located. Search crawl dates were not used as publication dates.

The supplied 2026 sphere-packing manuscript update was not independently reaudited here. Even granting its stated Fourier sign-uncertainty theorem, its \(U(1)^c\) character dictionary is not the unit's Virasoro dictionary; it therefore does not by itself improve the baseline above. The remaining source-level priority is a uniform, spin-sensitive replacement for the elliptic-point moment reduction and its growing-order truncation argument.
