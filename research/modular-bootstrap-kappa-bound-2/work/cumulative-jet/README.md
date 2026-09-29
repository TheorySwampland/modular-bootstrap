# Cumulative jet correction

## Status

This batch changes the correction space so that actual prefix freezing and increasing jet order have compatible geometry. It uses the true thermal Riesz representer in one physical Hilbert space, rather than replacing that representer by a last polynomial mode whose meaning changes with the order.

The resulting finite-stage identities account for every previous source. All fresh shell contributions have a cumulative Cardy-scale bound for a bounded-step schedule. A separate orthogonal contribution records the higher crossing derivatives that were not imposed at the previous stage. That inherited contribution remains uncontrolled in an unrestricted all-spin iteration.

A quantitative obstruction also shows why keeping the initial finite spin set cannot resolve that gap. A fixed thermal cap and a fixed spin bound impose an explicit finite ceiling on the possible full vacuum jet order. This applies to an actual fixed-\(a\), positive finite-jet source followed by same-spin rounding and correction, including any choice of projection metric.

The main fixed-\(a\) all-stage construction and the value of \(\kappa_*\) remain unresolved. Prior certified files are unchanged.

## File

| File | Content |
| --- | --- |
| [transition.md](transition.md) | Common physical frame, exact actual-prefix recursion, cumulative source identity, and fresh-source bound. |
| [reserve.md](reserve.md) | A Cardy-compatible weighted metric, explicit all-spin positivity control, and the limits of contraction arguments. |
| [obstruction.md](obstruction.md) | Quantitative bounded-spin jet ceiling and its application to an actual finite-jet vacuum source. |
| [obstruction-review.md](obstruction-review.md) | Independent full proof review of the quantitative obstruction and its positive source. |
| [review.md](review.md) | Independent review and its scope. |

## Common frame

Write \(\lambda=2\pi\) and \(\sigma=\lambda s\), with \(0<s<1\). On the full pure tail, use physical \(L^2\) in energy and counting measure in integer spin. The finite-dimensional correction space is the span of the Riesz representatives of the actual crossing derivatives and the thermal functional at \(s\). Its thermal direction is the function \(e^{-\sigma E}\).

These spaces are nested when the derivative order increases. Restriction to a later tail maps an old space into the corresponding old-order space exactly. Both facts hold in a fixed ambient space containing all integer spins. Merely adding zero coordinates to an expanding finite spin set would not prove the same assertion.

The true cap direction also retains an explicit inexpensive shell lift. In one spin, normalized Laguerre functions through degree \(d\), together with the normalized orthogonal remainder of \(e^{-\sigma E}\), give an orthonormal basis. The apparently small geometric cap remainder cancels against the corresponding remainder in the source data. The resulting density bound has the same \(\exp(O(\sqrt d))\) scale for a shell of bounded width.

## Actual prefix balance

If the state is written as the seed plus its frozen prefix discrepancy minus a tail correction, advancing the prefix removes a slice of the old correction and includes that slice in the new frozen discrepancy. The remaining old correction therefore undergoes restriction, not relocation of all its former observables.

In the common frame, the exact update has three terms:

\[
\eta_n=R_n\eta_{n-1}+\ell_n+g_n.
\]

Here \(R_n\) restricts the old tail, \(\ell_n\) lifts the new shell discrepancy in the old constraint space, and \(g_n\) lies in the orthogonal complement introduced by the new crossing rows. The actual prefix and the seed determine \(g_n\); it is not a freely selectable residual.

The update has an exact energy balance. Restriction subtracts the energy in the removed slice, the fresh source contributes its correlation with the restricted correction and its own squared norm, and the new-row contribution adds \(\|g_n\|^2\). Unrolling the update uses only restriction operators. It does not multiply a conditioning estimate at every stage.

In particular, the accumulated norm satisfies

\[
\|\eta_N\|
\le \sum_{n\le N}\|\ell_n\|
+\left(\|\eta_0\|^2+\sum_{n\le N}\|g_n\|^2\right)^{1/2}.
\]

Thus a bound on the squared inherited injections is sufficient; an estimate on the sum of their norms is unnecessary. This follows from the stepwise energy identity even though restriction can destroy an earlier orthogonality.

For bounded shell width, a linearly growing cutoff and order, and polynomially many freshly rounded spins, the sum of all \(\ell_n\) has size at most a polynomial times \(\exp(C\sqrt{H_n})\). Its thermal contribution is summable. This establishes cumulative control of the fresh sources. It does not establish the same bound for the sum of the \(g_n\).

## Positive reserve

A fixed positive reserve \(\rho_J(E)\) gives the physical norm

\[
\|\eta\|_\rho^2=\sum_J\int\frac{|\eta_J(E)|^2}{\rho_J(E)}\,dE.
\]

The Riesz representatives become \(\rho\) times the crossing and cap kernels. Their restriction and nesting identities survive. A direct comparison of the finite Gram forms, combined with the explicit unweighted shell lift, bounds the correction relative to \(\rho\). Thus a lower reserve of Cardy size can dominate the fresh correction without an assumed inverse bound.

The ambient space can contain all integer spins. Projection can then populate spin sectors outside the rounded shell. Positivity requires the stated reserve on that correction domain; a reserve only on the finitely many source spins would not suffice.

More precisely, suppose the reserve is bounded below by \(A e^{\gamma\sqrt H}\), each shell-to-reserve distance is at most \(w\), \(d_n\le\nu H_n\), and \(H_n\asymp n\). The explicit bound proves

\[
\sum_n\|\ell_n\|_\rho<\infty
\qquad\text{if}\qquad
\gamma>4\sqrt{2\lambda\nu w}.
\]

Thus one common Cardy-compatible metric controls the entire fresh forcing sequence. This result does not assume a bound for a finite inverse.

## Finite spin horizon

For a positive pure measure with \(|J|\le J_*\) and \(P(1/3)\le M\), the vacuum and the cap give an explicit integer \(N=N(a,J_*,M)\). Every zero full crossing jet through order \(D\) must satisfy

\[
D+1\le Q_N\le 2\pi aN^2+N\log(6\sqrt2).
\]

The proof uses the actual crossing residual along an independent-temperature complex curve and the maximum modulus principle. It does not assume exact modular invariance. At fixed \(a,M>0\), it also gives

\[
D+1\le \frac{2\pi}{a}J_*^2+O_{a,M}(J_*+1).
\]

The source construction fixes one sufficiently large real \(a\), one positive third-order vacuum-feasible source, and one cap. Its first projected floor-rounding step remains positive. Every continuation confined to that source's finite spin set then faces the same finite ceiling, even if it corrects all inherited errors. Introducing new spin sectors is the precise freedom left open by this argument.

## Remaining obligation

The common frame removes coordinate artifacts from the inherited-error problem. It neither removes the new crossing constraints nor shows that the actual frozen prefix satisfies them approximately enough. A successful all-stage proof still needs an estimate on the accumulated new-row terms \(g_n\), and an actual positive seed or evolving positive reserve satisfying the stated bounds.

The transition formula allows a reference that is only finite-jet feasible. Its unchecked higher vacuum residual is explicitly included in \(g_n\). Using such a reference does not silently replace it by an exactly modular seed.

The bounded-spin obstruction rules out solving that problem inside one finite collection of spin sectors. It does not rule out the all-spin frame, a correlated integerization policy, or the target spectrum class.
