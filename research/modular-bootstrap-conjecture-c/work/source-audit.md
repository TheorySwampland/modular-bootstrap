# Source audit for conjecture C

Checked on 11 September 2026, with the bounded source refresh below on 12 September 2026. This is a focused primary-source audit for the class in [the statement](../input/statement.md), following the supplied [source audit](../input/source/notes/source-audit.md) and [survey](../input/source/notes/large-c-modular-bootstrap.md). The root [entry](../ENTRY.md) was read in full. The audit checks claim statements, normalization, and selected proof dependencies; it does not independently reprove every cited theorem or certify an exhaustive literature search.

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

## September 2026 source refresh

An independent investigator and construction subreview inspected further primary sources through 12 September 2026. The lead checked the indicated character conventions and the consequential exclusions. None of these checked results changes the applicable coefficient above or supplies an admissible violating family. Dates below identify the inspected arXiv versions, rather than search-engine crawl dates.

| Primary source and checked version | Evidence and scope | Consequence for C |
|---|---|---|
| [Erramilli, *Upgrading Extremal Flows in the Space of Derivatives*, 2604.24839v1](https://arxiv.org/html/2604.24839v1), 27 April 2026 | §6.1 uses the same Virasoro convention in (44), then the finite derivative system (55)–(56). §6.4 tests \(c=5\), upgrading \(N=7\) to \(22\). | A numerical method for increasing truncation order; no complete integer spectrum or asymptotic gap theorem. |
| [Ghosh–Kumar–Niarchos–Stergiou, *Neural Spectral Bias and Conformal Correlators II*, 2607.24913v1](https://arxiv.org/html/2607.24913v1), 27 July 2026 | (2.8) restricts to imaginary \(\tau\); (3.6) inserts a supplied gap; (3.8) imposes crossing on a finite grid, with separate anchor data. The introduction states that the method does not require positivity or give rigorous reconstruction errors. | Thermal reconstruction does not certify the full modular positive integer class, and the gap is an input. |
| [Lanzetta–Moult–Wang, *Cutting corners: exciting and magical bounds from the cusp bootstrap*, 2609.04041v1](https://arxiv.org/html/2609.04041v1), 3 September 2026 | (21)–(22) use \(\chi_\Delta=q^\Delta/\eta^{8\Gamma}\), with \(c_{\rm eff}=4\Gamma<0\). The \(\Theta_4^4\) functional in (27), (31) bounds the total spectral floor by \(\Gamma/3\). Footnote 6 uses negative effective central charge for convergence. | The character, convergence regime and observable differ from the first nonvacuum Virasoro primary gap. Continuing the formula to the present regime would require a new swapping and positivity proof. |
| [Advant et al., *From Z to a*, 2609.03013v1](https://arxiv.org/html/2609.03013v1), 2 September 2026 | §1 assumes a local thermal effective action. The high-temperature expansion (8) and anomaly relation (22) do not give a first-primary bound or a uniform remainder estimate for arbitrary torus spectra. | The effective-action assumption is additional structure, and no implication for C is established. |
| [Antunes–Suchel, *Taxonomy of coupled minimal models from finite groups*, 2512.23664v2](https://arxiv.org/html/2512.23664v2), 11 April 2026 | (6) is a one-loop beta-function system; its classified solutions include a family for every even \(N\geq6\). Equation (11) studies two-loop lifting; (18) concerns couplings. | An unbounded family of perturbative fixed-point equations does not supply exact IR spectra or their asymptotic gap. |
| [Antunes–Rong, *Irrational CFTs from coupled anyon chains with non-invertible symmetries?*, 2507.14280v4](https://arxiv.org/html/2507.14280v4), 13 June 2026 | (47)–(49) use uncontrolled \(\epsilon=1/4\) perturbation theory; (50) reports \(c=2.10\pm0.03\) for \(N=3\). The subsequent discussion cannot exclude an extremely weak first-order transition. | Finite-central-charge candidate evidence, with no exact complete spectrum or unbounded high-gap family. |
| [Keller–Roberts–Roberts, *CFTs with Large Gap from Barnes–Wall Lattice Orbifolds*, 2411.13646v2](https://arxiv.org/html/2411.13646v2#S5), 17 March 2026 | Proposition 5.1 gives a diagonal \(c=128\) orbifold with gap 2. Conjecture 5.2 conditionally gives a holomorphic gap-4 extension. The fixed-point VOA contains weight-four Virasoro primaries. | These full theories contain \((4,0)\) and \((0,4)\), excluded by the target class. The conditional holomorphic product has all-spin gap 4, not 8. Separately, §6.1 does not supply an unbounded family. |
| [Dymarsky, *A solvable model of 3d quantum gravity*, 2605.12590v1](https://arxiv.org/html/2605.12590v1), 12 May 2026 | (76) is a bulk/code sum interpreted as an ensemble average; §7 leaves the general identification unproved. Equation (80) retains the product Ising vacuum character. Boundary theories contain \(\mathrm{Vir}_{1/2}^{\otimes n}\); §6.2 distinguishes the modified-character gap from actual light primaries. | For \(n>1\), relative stress tensors are diagonal-Virasoro primaries at \((2,0)\). The large-gap character decomposition therefore does not place these theories in \(\mathcal T_c\). |

The last two exclusions are direct spectral failures, beyond the separate absence of a suitable asymptotic family. The Ising exclusion concerns the proposed boundary theories and does not assume a general bulk–ensemble equality. In an Ising product, \((L_{-2}^{(i)}-L_{-2}^{(j)})|0\rangle\) is nonzero and annihilated by every positive mode of \(L_m^{\rm diag}=\sum_kL_m^{(k)}\): the only central term, at \(m=2\), cancels between the equal central charges. Tensoring with the right vacuum gives the stated nonvacuum chiral primary. In the lattice orbifold, the invariant left VOA tensored with the right vacuum is already present in the untwisted sector. Its weight-four primaries therefore survive in the full theory.

The construction subreview also inspected [Antunes–Behan 2412.21107v5](https://arxiv.org/html/2412.21107v5), 28 April 2025, whose §4 checks current lifting only at \(J<10\), \(N=5,6,7\), and whose §6 leaves the all-spin issue open; [Boruch et al. 2503.00101v2](https://arxiv.org/html/2503.00101v2), 19 November 2025, which constructs modular spectral correlations and leaves embedding into CFT spectra open; and [Ferragatta–van Rees 2602.06117v2](https://arxiv.org/html/2602.06117v2), 5 March 2026, which supplies fusion-category data for prospective bootstrap applications. None supplies the exact torus spectrum needed here. These are bounded applicability checks, not independent verifications of all results in those papers.

The already inspected *Descending into the Modular Bootstrap* v3 was published on 2 September 2026 as [JHEP 09 (2026) 029](https://doi.org/10.1007/JHEP09%282026%29029). This bibliographic update does not change its finite-central-charge, truncated scope. The refresh identifies no reason to replace the verified HMR baseline or reopen any checked construction as an admissible counterexample; it makes no exhaustive negative claim about the literature.

## Search record and remaining check

The second continuation completed a [full scalar-crossing audit](scalar-crossing-route.md) of 2505.18314v1 and selected 2026 follow-ups. It supersedes the abstract-only scope of that row above for this particular source. The new note records the Mellin-interchange assumption, a uniform transformed-heavy-term bound, and the explicit signed scalar correction required by a violating gap. It does not improve the applicable universal asymptotic coefficient.

The search used combinations of “modular bootstrap”, “dimension gap”, “large c”, “analytic”, “2025”, and “2026”, and directly reopened the HMR and both Gliozzi arXiv records. Primary full text was preferred over search snippets. The 2026 numerical paper was checked at its latest listed revision; no stronger applicable analytic theorem was located. Search crawl dates were not used as publication dates.

The supplied 2026 sphere-packing manuscript update was not independently reaudited here. Even granting its stated Fourier sign-uncertainty theorem, its \(U(1)^c\) character dictionary is not the unit's Virasoro dictionary; it therefore does not by itself improve the baseline above. The remaining source-level priority is a uniform, spin-sensitive replacement for the elliptic-point moment reduction and its growing-order truncation argument.
