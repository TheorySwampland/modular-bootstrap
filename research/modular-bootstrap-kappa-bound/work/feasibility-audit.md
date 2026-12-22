# Feasibility audit

This audit reads the unit's [entry](../ENTRY.md) and [problem statement](../input/statement.md) in full and compares the quantitative golden-range argument with the full spectrum contract. It establishes an obstruction to certifying the golden endpoint with the displayed gap-error envelope. It does not establish an obstruction to the actual spectrum construction.

## Source

* [Round 11](../input/source/round-11/analysis.md), particularly §2–5 for the changed compression and anchor, §7–9 for the complete error and tail, and §10 for the golden optimization.
* [Round 13](../input/source/round-13/analysis.md), particularly (3.3), (4.5), (5.2), and §6–7. This is the preserved round-13 copy supplied by round 19.
* [No-lattice and half-open comparison](../input/source/comparison/comparison.md), particularly §2–6.
* [Lean-2 statement](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/statement.md), [Contract.lean](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Contract.lean), [foundation](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/foundation.md), and [half-open supplement](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/half-open-cells.md). The last Git change to the inspected `Contract.lean` is `292a8a58b1942d7a0dc9cc4dd31f7ec5bea79808`.

The inherited argument explicitly assumes the canonical continued kernel, an all-spin arithmetic estimate, positive-compression/Gram identity, quantitative rectangular inverse bounds, and prescribed-count quadrature. Its numerical certificate tests finite arithmetic inequalities within that argument. Neither the numerical certificate nor the already accepted existence of a small fixed positive κ independently validates each new shaped-domain estimate.

## Contract

The normalization is

\[
a=(c-1)/12,\qquad E=\Delta-a,\qquad
h=(a+E+J)/2,\qquad \bar h=(a+E-J)/2.
\]

The public `PureAdmissible` condition is inclusive: \(E\ge |J|\). For \(a>0\), the constructed positive-energy support automatically has both weights positive. A nonvacuum atom at \(E=J=0\) is allowed by the public class, but is absent from the positive-gap construction. The vacuum is the separate, prescribed single vacuum character; it is not a nonvacuum origin atom.

| Required property | Evidence used by the optimized construction | Audit scope |
| --- | --- | --- |
| Unique prescribed vacuum | Each canonical repair preserves the vacuum; the initial MWK vacuum is unchanged. | Requires the exact full-output formula. |
| Pure support and integer spin | Every input, anchor, cell and node lies in the physical cone with integer row label. | Boundary \(E=|J|\) is allowed; induced edge atoms are not inserted. |
| Positive integer multiplicity | The prescribed-count theorem supplies finitely many unit nodes; coincident coordinates are regrouped. | A positive real-weight quadrature would not suffice. |
| Local finiteness | Least-front scheduling advances by at least one half; finitely many rows and cells meet each bounded energy range. | Uniform separation between different nodes is unnecessary. |
| Thermal convergence at every positive temperature | Square-root exponential source bounds and summable complete exterior budgets control the limit at fixed \(a\). | A fixed-temperature check alone would not suffice. |
| Full S and T invariance | The limit sums complete modular corrections with controlled thermal total variation and uses the actual eta factor. | Imaginary-axis crossing alone would not suffice. |
| Attained primary gap over all spins | The whole low cone is cleared, and a scalar marker or first scalar cell supplies a nonempty spectrum. | Prescribing a scalar alone would not control the other spins. |

The shaped region

\[
\Omega_B=\{E>0,\ E\ge|J|,\ \sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\}
\]

contains the full energy band through \(B\) and is contained in the band through \(2B\). Its inverse must be defined by inverting its compression. Round 11 does this using positivity of the rectangular \(2B\) compression; it does not identify compression of an inverse with inverse of a compression. Its anchor uses the threshold functional of that same changed inverse, with a new normalization. These are material analytic changes from lean-2's original fixed-parameter construction.

## Claim

Conditional on the cited analytic inputs and the new shaped estimates, round 11 proves every fixed

\[
0<\kappa<\kappa_g,\qquad
\kappa_g=\frac{5\sqrt5-11}{2},
\]

for all sufficiently large integers \(K\), with \(a=100K/31\). The auxiliary geometry is fixed after choosing κ and before taking \(K\) large. This gives an unbounded central-charge sequence as required by the unit's definition. It does not claim all sufficiently large real central charges.

Round 11 and round 13 by themselves give

\[
a+b\le\Delta_1\le a+b+1,\qquad b=\kappa a.
\]

This already supplies the required lower bound on the gap and the asymptotic ratio. Exact attainment at \(a+b\) requires the additional marker/selector modification in the comparison. That modification uses

\[
\nu=-\mathbf1_{0<E\le b}\mu_{\rm vac}^{>0}+\delta_{(b,0)},\qquad
F_0=F_{\rm MWK}+6A_B+\mathcal D_{\Omega_B}[\nu].
\]

The six complete anchors cancel the MWK scalar-threshold coefficient. The zero-threshold local repair clears the full low band and inserts the scalar marker. Every later node lies in a half-open cell \((L,V]\) with \(L\ge\max(b,|J|)\), and the exact local identity protects previously inserted atoms. Thus the marker has multiplicity one, every other primary has \(E>b\), and \(\Delta_1=a+b\) exactly.

The half-open argument matches moments of the original full cell, while choosing nodes in a compact inset interval. It does not truncate the source measure or move an already chosen node. Its reserve \(15/16>1/2\) meets the actual prescribed-count threshold from the half-open supplement. The no-lattice change requires the additional exterior-anchor comparison, supplied by a scalar positive-energy limit at fixed \(B\); the limit is applied after the uniform weighted bound, so an uncontrolled fixed-cutoff constant is not substituted into the growing-cutoff theorem.

The explicit tuple \(\kappa=0.090169943749\), \(a_0=10^{16}\), \(K_0=3100000000000000\) is below \(\kappa_g\). Its inherited certificate supports a complete gap-error logarithm below \(-21000\), under its analytic hypotheses. This audit has inspected the formulas and the stated certificate scope; it has not independently rerun that finite verifier or reconstructed spectral nodes.

The literal original long-initial-cell, no-lattice theorem has a symbolic sufficiently small κ constant. Its numerical parameters are not automatically replaced by the optimized tuple. The accepted lean-2 theorem proves one fixed positive κ; it does not by itself prove the optimized golden open interval.

## Envelope endpoint

Put

\[
\Phi(\kappa,\beta,q)
=4\pi\sqrt\kappa+q\sqrt{\beta(\beta-\kappa)}-4\pi\sqrt\beta,
\qquad \beta>\kappa>0.
\]

The critical round-13 gap envelope and the no-lattice comparison use

\[
\mathcal U(a,b,B,q)=
\frac{3301\,10^{280}}{\varepsilon}
ab^2B^{10}(2B+2)^2(a+2B+1)^{10}
e^{a\Phi(\kappa,\beta,q)},
\]

where \(b=\kappa a\), \(B=\beta a\), and \(\varepsilon=(2^{20}66^6)^{-1}\). To initialize the error invariant, their sufficient test is \(\mathcal U<1/4\).

**Proposition.** For every \(q\ge4\pi\), \(\beta>\kappa\ge\kappa_g\), one has \(\Phi\ge0\). Equality occurs precisely when

\[
\kappa=\kappa_g,\qquad q=4\pi,\qquad \beta=\beta_g:=\sqrt5-2.
\]

**Proof.** Set \(t=\sqrt{\kappa/\beta}\in(0,1)\). At \(q=4\pi\), the sign of \(\Phi\) is the sign of

\[
\sqrt\kappa-\frac{t(1-t)}{\sqrt{1-t^2}}.
\]

Indeed, dividing \(\Phi/(4\pi)\) by \(\sqrt\beta\) gives \(t-1+\sqrt\kappa\sqrt{1-t^2}/t\). Define

\[
f(t)=\frac{t^2(1-t)^2}{1-t^2}
=\frac{t^2(1-t)}{1+t}.
\]

Its positive square root has derivative with the sign of \(1-2t+t^3=(t-1)(t^2+t-1)\). Consequently its unique maximum occurs at \(t_g=(\sqrt5-1)/2\), and \(f(t_g)=t_g^5=\kappa_g\). Therefore \(\Phi\ge0\), with equality only at \(\kappa=\kappa_g\) and \(t=t_g\). At that point \(\beta=\kappa_g/t_g^2=t_g^3=\beta_g\). Finally, increasing q strictly increases \(\Phi\) because \(\beta>\kappa\). ∎

The conclusion does not require the source-monotonicity constraint; imposing that extra constraint cannot weaken the obstruction. Its strict margin at the golden geometry is compatible with the open-family construction.

**Corollary.** At and above the golden endpoint, the displayed polynomial envelope satisfies

\[
\mathcal U\ge
\frac{13204\,10^{280}}{\varepsilon}\,\kappa^{14}a^{25}.
\]

This follows from \(B\ge\kappa a\), \(2B+2\ge2B\), \(a+2B+1\ge a\), and the proposition. The lower bound diverges as \(a\to\infty\). Thus even allowing \(\beta=\beta(a)>\kappa\) and \(q=q(a)\ge4\pi\) cannot make this particular displayed envelope meet its quarter-budget at the endpoint. For the actual fixed round-13 geometry, \(q>4\pi\), so there is also a positive rate at every fixed admissible \(\beta\).

This is a lower bound on the numerical *upper envelope* \(\mathcal U\), not a lower bound on the actual error. It proves that this sufficient test cannot certify the endpoint. It proves neither failure of the optimized construction at that endpoint nor a universal spectral upper bound. For a different geometry with a different prefactor, the same conclusion applies whenever the envelope retains a positive power of \(a\) and its prefactor stays bounded below by a positive constant; unrestricted varying prefactors require separate analysis.

Round 13's polynomial modification permits the vacuum comparison action exponent to equal \(2\pi\). That is a different endpoint from κ. After division by the comparison function, its polynomial cost increases the gap envelope from degree 15 to degree 25. It therefore does not remove the zero-rate obstruction at \(\kappa_g\). A proof at κ equal to the golden value must improve some other ingredient: actual signed source response, the repair weight, polynomial order, or initialization/protection mechanism.

## Rate coefficient

The same algebra gives a useful exact benchmark when a new complete-repair estimate with coefficient q is proposed. For fixed \(q>0\), the critical-action rate test admits some \(\beta>\kappa\) with \(\Phi<0\) exactly when

\[
0<\kappa<\left(\frac{4\pi}{q}\right)^2\kappa_g.
\]

At its endpoint the rate-optimal geometry is

\[
\beta=\left(\frac{4\pi}{q}\right)^2\beta_g.
\]

This statement optimizes only the rate test. It supplies a construction theorem only after checking all analytic estimates, source-monotonicity conditions, polynomial prefactors, reserves, and complete thermal limits for that q. In particular, the inherited round-18 lower bound \(q\ge2\pi\) does not prove existence at \(q=2\pi\), and a generic inverse-norm exponent is not automatically the exponent of the actual gap-opening source response. The subsequent [inverse audit](inverse-audit.md) and its [independent review](inverse-review.md) strengthen the necessary coefficient to \(q\ge4\pi\) in the specified uniform polynomial exterior norm, under their explicit canonical premises. They still do not exclude improvement of a spatially varying relative-error estimate.

## Remaining gap

The surviving mathematical issue is the actual complete correction of the vacuum gap source, with its shape-dependent inverse and threshold anchor. The golden result is a sufficient open interval under specified quantitative hypotheses; the proposition above isolates why the unchanged absolute envelope stops there. Neither result determines the true \(\kappa_*\) of the enlarged construction class or its endpoint attainment.
