# Universal bound literature update

Date: 2026-09-23, Asia/Shanghai. This is a bounded primary-source check through this date, following [the exact problem statement](../input/statement.md) and [the current universal bound](../output/universal-bound.md). Searches covered analytic modular functionals, elliptic-point constraints, integrality, scalar crossing, and recent lightcone results. This is a record of the candidates inspected, not an exhaustive absence theorem about the literature.

## Result

No verified stronger asymptotic bound applicable to the complete stated torus spectrum class was found in this check. Retain

\[
\kappa_*(\mathfrak C)\le0.411209376108679245\ldots
\]

from the existing Hartman–Mazáč–Rastelli input. In particular, this search does not justify excluding any additional fixed κ interval below that bound. The current canonical upper note was not modified.

Here c means each of \(c_L=c_R=c\), and the quantity to bound is the first nonvacuum primary dimension across all spins. The required asymptotic theorem must hold along arbitrary unbounded central-charge families of the formal spectra in the contract. OPE consistency, higher genus, a current algebra, or an extra common spectral-truncation hypothesis cannot be silently added. Integer multiplicity, thermal convergence, full S/T invariance, and the inclusive pure condition are retained.

## Candidate claiming a BTZ obstruction

Miguel Tierz, *Finite Gauss-Sum Modular Kernels: Scalar Gap and a Pure AdS₃ Gravity No-Go Theorem*, [arXiv:2512.00361v1](https://arxiv.org/abs/2512.00361v1), 29 November 2025, is a material candidate: Theorem 3.6, printed p.9, claims an odd-spin primary below \((c-1)/12\) under its compact, unitary, Virasoro-only, BTZ-gap assumptions. However, direct checks of the [primary PDF](https://arxiv.org/pdf/2512.00361v1) find failed identities and a sign implication:

* Lemma 2.1, p.5, at \(n=1,z=0\): its left side is absolutely convergent and obeys \(|\int e^{\pi iw^2}/\cosh(\pi w)\,dw|\le1\), while its asserted right side is \(\operatorname{sech}(i\pi/2)\), a pole.
* Lemma 2.2, p.6, at \(n=3\): the defined sum is \(2+e^{2\pi i/3}=3/2+i\sqrt3/2\), whereas the claimed value is \(-3i\).
* Lemma 4.2, p.11: \(0=A_{\rm vac}+\int\Phi\rho\), with negative vacuum term and nonnegative integral, allows cancellation and gives no contradiction.

These exact checks were independently repeated. This version cannot serve as a verified stronger bound; this conclusion does not depend on interpreting “CFT” as requiring extra axioms.

## Elliptic-point candidate

Ferdinando Gliozzi, *Modular Bootstrap, Elliptic Points, and Quantum Gravity*, [arXiv:1908.00029](https://arxiv.org/abs/1908.00029), published in Physical Review Research 2, 013327 (2020), advertises \(\Delta_1<(c-1)/12+1/(2\sqrt3\pi)\). The decisive additional hypothesis is explicit in the [PDF, p.4, equation (20)](https://arxiv.org/pdf/1908.00029#page=4): a common finite truncation of the first \(n_0\) moment inequalities must have fewer retained terms than \(n_0\). Ordinary convergence supplies a truncation separately for each equation; it does not give this cardinality relation. The proof thereafter uses precisely that finite-dimensional condition. The unit's axioms do not supply it. Thus the advertised coefficient cannot replace HMR for the full class, although it would formally yield κ ≤ 0 if its extra premise were established uniformly.

## Numerical and finite-central-charge candidate

| Primary source inspected | What it supplies | Why it does not improve the present asymptotic theorem |
| --- | --- | --- |
| Afkhami-Jeddi, Hartman, Tajdini, [*Fast Conformal Bootstrap and Constraints on 3d Gravity*, arXiv:1903.06272](https://arxiv.org/pdf/1903.06272#page=18), §5.2, PDF pp.18–20 | The familiar slope near \(1/9.08\) comes from extrapolating derivative order and central charge. The paper separately reports a non-extrapolated calculation at \(c=1800\). | A finite-c exclusion and an extrapolated slope do not establish the required bound for every sufficiently large c or every unbounded sequence. |
| Afkhami-Jeddi et al., [*High-dimensional sphere packing and the modular bootstrap*, arXiv:2006.02560](https://arxiv.org/abs/2006.02560), abstract and §1 | Improved numerical asymptotics for the \(U(1)^c\times U(1)^c\) bootstrap and sphere packing. | The current-algebra character problem differs from the prescribed generic Virasoro characters; the extrapolation is additionally not an analytic asymptotic theorem. |
| Chiang et al., [*The Geometry of the Modular Bootstrap*, arXiv:2308.11692v3](https://arxiv.org/html/2308.11692v3), §§4.3, 5.3 | A critical gap near c/12 marks boundedness of a Taylor-coefficient region; integrality improves some finite-order exclusions. | The critical value is not a universal upper bound on the first primary. Section 5.3 explicitly leaves large-c consequences of integrality unresolved. |
| Fitzpatrick and Li, [*Improving Modular Bootstrap Bounds with Integrality*, arXiv:2308.08725](https://arxiv.org/abs/2308.08725), JHEP 07 (2024) 058, §§4–6 | Integrality improvements at c = 3 with extra current-algebra assumptions, removal of certain extremal candidates, and improved gaps near c = 1. | No stronger uniform large-c Virasoro slope is established. Integer multiplicity alone does not turn these examples into an asymptotic bound. |
| Benjamin, Chang, Fitzpatrick, Ramella, [*Properties of scalar partition functions of 2d CFTs*, arXiv:2505.18314v1](https://arxiv.org/html/2505.18314v1#S7), §7 | A scalar crossing equation and numerical gap bounds for c < 7. | That gap calculation is restricted to c < 7 and its bounds diverge approaching 7. It cannot constrain an unbounded-c family. Scalar-gap information would be relevant if a suitable all-c theorem existed; the obstruction here is not merely the word “scalar.” |
| Benjamin, Fitzpatrick, Li, Thaler, [*Descending into the Modular Bootstrap*, arXiv:2604.01275v3](https://arxiv.org/abs/2604.01275v3), revised 2 August 2026 | Numerical searches for truncated candidate spectra, notably for \(1<c<8/7\). | This is not a rigorous exclusion theorem at unbounded central charge. |

## Twist distinction

Pal, Qiao, and Rychkov prove in [*Twist accumulation in conformal field theory*, arXiv:2212.04893v3, Theorem 3.1](https://arxiv.org/html/2212.04893v3) that the primary twist gap is at most \((c-1)/12\), with a family approaching one chiral weight \((c-1)/24\) while the other tends to infinity. This does not bound the first total dimension at the same value. In the present notation purity gives

\[
\Delta-|J|=a+E-|J|\ge a.
\]

The theorem permits twist infimum equal to a, including approach to that boundary at arbitrarily large total dimension. It therefore does not by itself exclude a positive first-primary κ.

Benjamin, Ooguri, Shao, and Wang's [*Lightcone Modular Bootstrap and Pure Gravity*, arXiv:1906.04184v2](https://arxiv.org/html/1906.04184v2), introduction, §5 and Appendix C, explicitly leave the stronger proposed twist bound \((c-1)/16\) unproved: the shrinking-window, large-spin error control is missing. That stronger twist result, if proved for this formal class, would matter for purity, but it cannot currently be substituted as a theorem in this audit. The more recent [Pal–Qiao–van Rees large-spin universality paper, arXiv:2505.02897](https://arxiv.org/abs/2505.02897), concerns large-spin spectral asymptotics, not a new small-total-dimension gap bound.

## Boundary of this check

The audit distinguishes a theorem's advertised abstract from its stated hypotheses and proof, and a finite numerical exclusion from an asymptotic theorem. The Tierz candidate received an independent second examination with PDF page checks. No new CFT/OPE assumption was imposed on the spectrum class, and no claim of nonexistence of the unit's formal pure spectra follows from this search. Only this working record was written; no commit was made.
