# Conjecture C: result of the first exploration

Date: 11 September 2026. **Conjecture C remains unresolved by this exploration.** No universal \(1/12\) upper bound and no admissible fixed-margin counterexample sequence have been established. The statements below distinguish existing literature from deductions proved and independently reviewed here; no novelty claim is made.

## Target and applicable baseline

The [authoritative definition](../input/source/notes/conjectures/conjectures.tex) fixes \(c_L=c_R=c>1\), a unique vacuum, no nonidentity chiral primary, discrete primary pairs, positive integer multiplicities, thermal convergence, and exact modular invariance on the whole upper half-plane. The gap includes every spin. The target is

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}c\le\frac1{12}.
\]

The strongest applicable published asymptotic upper bound verified in this source search is \(0.1176008\ldots\), from [Hartman–Mazáč–Rastelli, arXiv:1905.01319v2, Section 7.3](https://arxiv.org/html/1905.01319v2#S7.SS3). Its functional applies to the larger positive thermal class and therefore to every spectrum in this unit. The [source audit](../work/source-audit.md) verifies this transfer and identifies unresolved assumptions in stronger inspected claims; it does not certify an exhaustive search or independently reprove the HMR construction.

## Quantitative necessary condition for a counterexample

Fix \(\varepsilon>0\) and suppose a sequence has gap at least \((1/12+\varepsilon)c\). Put

\[
a=\frac{c-1}{12},\quad b=\frac1{4\pi},\quad
r=e^{-2\pi},\quad
A_c=(a+b)(1-r)^2+2r(1-r).
\]

An exact derivative of thermal crossing gives

\[
\sum_\alpha d_\alpha e^{-2\pi\Delta_\alpha}
(\Delta_\alpha-a-b)=A_c.
\]

Consequently, for any lower gap bound \(g>a+b\),

\[
\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}
\le \frac{A_c}{g-a-b}e^{-2\pi(y-1)g},
\qquad y\ge1.
\]

This proves exponential primary vacuum dominance at each fixed \(y>1\), uniformly in real angular potential, and

\[
\log Z(iy,-iy)=\frac{\pi c}{6}\max(y,1/y)+O_\varepsilon(1).
\]

The logarithmic remainder is uniformly bounded for all \(y>0\) at sufficiently large \(c\). Thus the hypothetical violating gap itself supplies nonrotating thermal sparsity.

This control does not extend directly to the elliptic point. At height \(y_0=\sqrt3/2\), the absolute primary mass relative to the elliptic vacuum grows with exponential rate

\[
\frac{\pi}{12\sqrt3}\,c.
\]

The signed sum contains \((-1)^J\). An error bound on each term cannot be promoted to a small error on the whole equation without controlling this exponentially large absolute mass.

There is nevertheless an exact tail estimate. For each prescribed \(N(c)=o(c)\) and any fixed \(\delta>0\), moments with factors \((\Delta/c)^n\) or \(((\Delta-a)/a)^n\), \(n\le N(c)\), have an exponentially small absolute tail above \((1/3+\delta)c\). Its exponent is bounded by

\[
\Phi_{y_0}(L)=\frac\pi3\sqrt{12L-1}-2\pi y_0L<0,
\qquad L>1/3.
\]

At \(L=1/3\), this estimate supplies no strictly negative exponential rate. It also supplies no control through orders comparable to an unknown number of retained levels. The complete proof, quantifiers, and independent-review corrections are in [thermal-control.md](../work/thermal-control.md).

## Exact limitation of the elliptic derivative method

Fix \(c\) and any finite derivative order. A primary's contribution to a real finite derivative functional at \(\rho=-1/2+i\sqrt3/2\), combined with one at \(i\), has the form

\[
(-1)^J e^{-\sqrt3\pi\Delta}P_c(\Delta,J)
+e^{-2\pi\Delta}Q_c(\Delta,J),
\]

with real polynomials \(P_c,Q_c\). If this is nonnegative for every sufficiently large \(\Delta>|J|\) and every integer spin \(J\), then \(P_c=0\).

For fixed \(J\), the slower elliptic exponential dominates as \(\Delta\to\infty\). The highest \(\Delta\)-coefficient of \(P_c\) would therefore need alternating sign at successive integers \(J\), which a nonzero polynomial cannot have. Its vacuum contribution vanishes too, because the vacuum is a finite linear combination of the same kernels.

Thus finite derivatives at \(i\) and \(\rho\) cannot obtain a new contribution from \(\rho\) in a certificate with exact positivity for every allowed primary. This remains true when the finite order grows with \(c\). It does **not** show that the complete elliptic equations are redundant in the primal spectrum problem.

A separate exact construction shows that, for each fixed \(c\ge13\), all elliptic constraints through order two admit finite spectra with positive integer multiplicities and arbitrarily large gap. Continuous adjustment of two dimensions makes the multiplicities exactly integer by the inverse-function theorem. These spectra fail thermal modular crossing and are not counterexamples. Both proofs and the exact spin-dependent Hessian identity are in [analytic-route.md](../work/analytic-route.md).

A [reproducible numerical illustration](../work/elliptic-witness.md) at \(c=13\) uses three primary pairs with exact integer counts and dimensions close to \(10,11,11\). At 90-digit arithmetic its four normalized elliptic residuals are below \(1.2\times10^{-86}\), while the normalized thermal crossing defect at \(y=2\) is about \(-0.99999977\). This illustrates the weakness of that truncation; the finite-precision dimensions are not an interval-certified exact root. The example does not obey the thermal-control hypothesis above.

## Tested extension with an additional temperature

One way to control the elliptic spin tail is to add thermal evaluation crossing between \(iy\) and \(i/y\), at a fixed \(0<y<y_0=\sqrt3/2\). For this one evaluation pair together with elliptic derivatives of maximal order \(D(c)=o(c)\), arbitrary \(c\)-dependent coefficients still cannot produce a gap coefficient below

\[
\gamma_y=\frac{1/y-y}{12(y_0-y)}
=\frac13+\frac{(\sqrt3y-1)^2}{12y(y_0-y)}
\ge\frac13.
\]

The first elliptic vertical derivative attains the coefficient \(1/3\), with an order-one additive correction, at \(y=1/\sqrt3\). Its positivity is proved on the entire dimension and integer-spin domain. The obstruction for sublinear order uses spin finite differences and polynomial interpolation: its explicit loss grows as \(\exp(O(D))=\exp(o(c))\), which cannot offset the vacuum exponential.

Thus this particular extension resolves the eventual spin-sign problem but has a weaker coefficient than the existing universal bound. Derivative order comparable to \(c\), multiple evaluation pairs, moving heights, angular integrals, and an additional derivative component at \(i\) are outside the barrier proved here. The [complete mixed-evaluation derivation](../work/mixed-evaluation-route.md) records its exact criterion, constructive sufficiency, uniformity argument, and independent review.

## Construction obstruction

The [construction audit](../work/construction-route.md) gives independently reviewed obstructions within specified families:

| Family | Exact obstruction |
| --- | --- |
| Tensor product of positive-central-charge factors | A weight-two chiral primary under the total Virasoro algebra. |
| Permutation orbifold of identical factors, including factorwise internal symmetries | An explicit invariant weight-four chiral primary with positive norm. |
| Conventional free-boson lattice rotation/shift orbifold | An \(O(n)\)-invariant weight-four chiral primary survives. Enhanced automorphisms and deformations are outside the proof. |
| Finite \(S\)-closed holomorphic character span with bounded-below, locally finite real exponents and absolute convergence at every temperature | The \(S\)-transform of the exact Virasoro vacuum has a \(y^{-3/2}e^{\pi y/12}\) asymptotic, incompatible with the nonzero leading coefficient of a discrete character series. |
| Rounding a continuous modular density at fixed normalization | Positive integer measures are closed under locally finite vague limits and finite all-temperature Laplace limits. A diffuse limit requires changing these hypotheses. |

The explicit positive Poincaré construction checked in the literature retains a continuous component and has gap \((c-1)/12\). It supplies neither an eligible discrete spectrum nor a fixed excess over the target coefficient. Adding atomic states cannot remove its continuous component.

## Remaining gap and next direction

The exact torus problem permits infinite spectra, unbounded integer spin, and no assumed positive infimum twist gap. None of the established partial results contradicts a hypothetical spectrum in that full class.

The most concrete remaining analytic requirement is a constraint on signed angular sums with errors uniform in central charge, spin, and the derivative range actually used. A growing-order finite elimination argument also needs a bound connecting the retained level count to that range; integrality currently gives only an exponential count bound. Fixed-\(c\) twist accumulation does not locate the needed state at spin \(o(c)\).

Further alternatives must escape the proved restriction of the \(i,\rho\) derivative certificate and the tested single-temperature extension. A concrete next regime is derivative order comparable to \(c\), where the explicit interpolation cost can compete with the vacuum exponential; any resulting functional must still come from exact modular equations and have complete spin-tail positivity. Angular integration, multiple evaluation pairs, or nonlinear use of exact multiplicities are other possibilities. A construction route would instead need an infinite modular completion whose integer atoms and absent chiral sector can be checked together. These remain research directions, not validated routes to a complete answer.

## Verification and handoff

The thermal proof, elliptic obstruction and integer truncation witness, mixed-evaluation barrier through sublinear order, explicit chiral states, finite-character obstruction, and integer-measure closure received independent mathematical review. Detailed derivations are retained in the linked work notes. Their stated domains are part of the results. The [verification record](../work/verification.md) distinguishes mathematical review, the numerical experiment, and repository checks.

All research changes are confined to this unit. The fixed input and repository instructions are preserved. The [research log](../work/research-log.md) records the natural commit batches, review corrections, and continuation point.
