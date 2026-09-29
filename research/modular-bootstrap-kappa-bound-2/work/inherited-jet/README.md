# Inherited jet correction

## Result

The crossing-only Laguerre correction has an exact composition law at fixed derivative depth. Raising the depth introduces an explicit additional component, and one inherited shell error can still be corrected with cost \(\exp(O(\sqrt D))\) when the cutoff increment and original shell width are bounded. These results analyze the actual transition rather than assuming a new inverse estimate.

There is also a concrete obstruction to postponing the higher-jet correction. At one fixed sufficiently large real \(a\), an actual vacuum-feasible third-order source can undergo the specified positive floor-rounding and first-order projection. The step creates a nonzero third vacuum derivative. If the intervening spectrum and exact thermal value are then held fixed, a reserve of size \(e^{\gamma\sqrt H}\) cannot repair that derivative after delay greater than \((\gamma/(2\pi)+\varepsilon)\sqrt H\).

Neither result closes or excludes a bounded-step all-stage iteration. The unresolved quantities are the cumulative contribution of increasingly many inherited errors, the density at the moving cutoff, and a positive reserve compatible with the full vacuum completion.

## File

| File | Content |
| --- | --- |
| [transition.md](transition.md) | Exact restriction and relocation matrices, fixed-depth composition, degree commutator, boundary-energy identity, and one-earlier-lift correction. |
| [obstruction.md](obstruction.md) | An actual projected rounding residual, fixed-\(a\) vacuum-feasible embedding, and sharp delayed-replacement capacity bound. |
| [vacuum-seed.md](vacuum-seed.md) | Positive modular reserve ceilings, purity-edge restriction, and audit of the signed upstream initialization. |
| [review.md](review.md) | Independent review, including exact symbolic checks of the inherited residual. |

The starting point is the [crossing-only Laguerre lift](../observation-geometry/jet-frame.md). The shifted energy, integer spins, pure support, exact gap, and absolute full-crossing conventions remain those of the [problem](../../input/problem.md). Prior certified files are unchanged.

## Exact transition

At depth \(D\), the cap-augmented cutoff transport \(T_D(h)\) preserves primary moments through degree \(D\) and the thermal value. It satisfies

\[
T_D(h_2)T_D(h_1)=T_D(h_1+h_2).
\]

The corresponding minimum-norm crossing-only representatives satisfy the same composition law after projection. Multiplying an independent conditioning estimate at every intermediate cutoff therefore overstates the fixed-depth cost.

A weighted coefficient norm yields the exact identity

\[
\frac{d}{dH}\|c(H)\|_W^2
=\frac1{2\lambda}\sum_J|\eta_{H,c,J}(H)|^2
-2\lambda r\sum_J|c_{J,D+1}(H)|^2,
\qquad
\lambda=2\pi,\quad r=\frac{1-s}{1+s}.
\]

Here the outputs and depth are fixed, and the weighted projection is an explicit alternative to the original Euclidean projection. The positive term is the correction's boundary-density trace. When a prefix changes, its forcing must also be accounted for; the displayed identity alone is not the energy law of the whole integerization process.

Increasing depth does not commute with relocation. The raw commutator is an explicit nonnegative matrix; crossing-only promotion also recovers a previously discarded old-kernel component. For one tracked earlier shell, the correction bound has the form

\[
q_0\sqrt S\left[
\mathcal S_D(\ell_0+h)
+\sqrt{D+2}\,U_D(h)\mathcal S_d(\ell_0)
\right],
\]

where \(U_D(h)\le e^{2\pi h+2\sqrt{4\pi(D+1)h}}\) and
\(\mathcal S_D(v)=e^{2\pi v}L_{D+1}^{(1)}(-4\pi v)\).
This remains subexponential in \(D\) for bounded \(h,\ell_0\). Its dependence on the original source distance is explicit; that distance cannot be reset to the most recent shell width after many stages.

## Actual vacuum residual

For every fixed \(0<\kappa<1\), choose and hold fixed a sufficiently large real \(a\) supplied by the already proved third-order finite-jet theorem. Its ten independent bulk energy variables give a regular primary-moment map. Adding a fractional atom at \(H\) and a scalar density

\[
\rho_H=\alpha C_*e^{\gamma\sqrt H},
\qquad
C_*=4\pi\sqrt{22/3},\quad0<\alpha<1,
\]

above \(H\) changes its third-order primary jet by an exponentially small amount. Small shifts of those integer-multiplicity bulk energies restore every full vacuum-crossing derivative through order three. Purity and the gap pin survive, and one thermal cap at \(s=1/3\) bounds the entire family as \(H\to\infty\).

Floor-rounding the fractional atom and applying the specified first-order Euclidean crossing projection produces a positive spectrum with integer prefix through \(H\), the same cap value, and zero first crossing jet. Its third odd Laguerre moment changes by at least

\[
\frac{\alpha(4\pi H)^2}{90}e^{-2\pi H}.
\]

Any later positive replacement supported above \(K\), keeping the current core through \(K\), the exact thermal value, and the first jet while restoring the third derivative must satisfy

\[
e^{2\pi(K-H)-\gamma\sqrt H}
\le\frac{4770C_*}{2\pi/3}\left(\frac KH\right)^2.
\]

This excludes delays larger than the stated square-root scale. The replacement may use arbitrary spins and atomic or continuous measures; no density bound on the new tail is imposed.

The family is not nested, because its finite integer bulk energies vary slightly with \(H\). The core between \(H\) and \(K\) remains real in this test, and further rounding there could create a compensating residual. The sharp estimate also uses exact preservation of the thermal value. Under only a common upper cap, the note proves the weaker exclusion \(K\ge(3/2+\varepsilon)H\).

## Seed premise

An exact positive modular seed at fixed \(a\) has total mass below \(L\) at most

\[
(1+P(1))\sqrt{L/a}\,e^{4\pi\sqrt{aL}}
\qquad(L\ge a).
\]

It therefore cannot provide persistent unit-width reserves \(e^{\theta H}\) with \(\theta>0\). A critical lightcone reserve also needs a coefficient vanishing at the purity edge; a constant positive coefficient across that edge is impossible.

The audited upstream initialization is a signed continuum. Its stated estimates do give positive ordinary density on shifted shells \(E\ge H+1,\ |J|\le H\), conditional on the inherited construction inputs, but do not establish positivity everywhere. This is a usable local resource with a remaining global premise, rather than an already constructed positive real modular seed.

The batch supplies exact transition control and an actual inherited-error obstruction. A uniformly controlled sequence of depth increases at one fixed \(a\), with positive tails and integer prefixes tending to infinity, remains unproved. No new \(\kappa\) interval or endpoint result is claimed.
