# Independent heat-saddle review

Date: 2026-09-22. Reviewed the complete stable [heat-saddle note](../output/heat-saddle.md), using the exact transform and normalizations in [heat-window.md](heat-window.md), the [fixed-order review](heat-review.md), the [growing-order review](growing-heat-review.md), and the proved [heat-family limitation](../output/heat-family-limit.md). A separate independent check covered the fixed-order quartic geometry and residue asymptotic.

The contour shift, improved upper envelope, surviving envelope barrier, and actual-denominator lower estimate pass review. The last estimate does establish a limitation of the actual single-window dual ratio in the two stated parameter regions. The proof does not establish a complex-saddle contribution, an actual-ratio limitation in the remaining region, or a restriction on arbitrary linear combinations of heat windows.

Two conventions should remain explicit when the result is cited. The function Γ is an unnormalized phase envelope; the normalized witness has envelope Γ−N. Also, localization to \([\beta,u^{-2}]\) uses the application regime \(\beta<1\). If the preliminary contour estimates are quoted for arbitrary \(\beta>0\), the corresponding interval is \([\beta,\max\{\beta,u^{-2}\}]\). Neither convention affects the stated κ-range conclusions.

## Exact deformation

After scaling the earlier Bromwich variable by \(2\pi\), its factors give exactly equation (6), including \(1+u\). The order is an integer in both regimes. The exact integrand therefore has only the two indicated finite singularities, with no logarithmic cut to cross. The notation \(-\eta\log z\) contributes \(-\eta\log|z|\) to its absolute exponential rate independently of a branch choice.

Moving the upward contour from a positive real part to \(-v\), where \(0<v<u\), crosses only zero. Closing the resulting strip gives the sign \(I=A+J\). For each fixed t and x, the horizontal segments have bounded exponential factor and an \(O(T^{-\nu-2})\) rational factor, so their integrals tend to zero. The shifted line used later depends on t, but the residue identity is first exact for that t; no simultaneous contour limit is assumed.

On a radius \(0<\rho<u\), differentiation with respect to \(\cos\theta\) gives the strictly positive expression (8). The positive real point is the unique angular maximum. Bounding \(|z+u|\) below by \(u-\rho\) gives (9), with the correct power \(\rho^{-\nu}\) after including the arc element. For growing order, the rounding remainder lies in a fixed compact range, also for the adjacent order, so it changes only the bounded prefactor at each fixed radius.

The derivative of the real phase is \((g_x(\rho)-\eta)/\rho\). The displayed strict increase of \(g_x\) on \((0,u)\), together with its endpoint values, proves both branches of (10). In particular the first branch is an infimum at a limiting radius, not an admissible contour through \(-u\). At fixed order the positive saddle enters this circle exactly when \(x>4\beta\).

## Shifted line and normalization

On \(z=-v+iy\), the signs in (11) are correct. In particular the term containing \(x\delta\) is nonpositive and may be discarded uniformly for all x≥0. Maximizing

\[
-\frac{\beta v}{q}-\frac\eta2\log q,
\qquad q\ge v^2,
\]

gives the stated two branches, separated at \(\eta=2\beta/v\); at η=0 its supremum is zero. The optimized function is locally Lipschitz in v near fixed u>0, including at the branch join.

Taking \(\delta=1/t\) consequently changes the exponential by a bounded multiplicative factor independent of x. After removing the growing-order phase, the remaining power is uniformly bounded by a constant times \(|z|^{-1}|z+u|^{-1}\); this holds for both rounding ranges and for fixed order because \(|z|\ge u/2\). Splitting its integral at \(|y|=v\) gives

\[
\int_{\mathbb R}\frac{dy}{\sqrt{v^2+y^2}\sqrt{\delta^2+y^2}}
\le\frac2v\left(\operatorname{arsinh}(v/\delta)+1\right).
\]

This proves (12) with its logarithmic prefactor and with uniformity over all x≥0. Retaining the negative \(\beta/z\) contribution is essential for the improved \(\ell_\eta\).

For the plus transform, the vertical real phase is largest at the real point. If z≥1, compare its positive-real phase to the minus phase at z; if z<1, compare it to the minus phase at 1/z. The latter difference includes \(2\eta\log z\le0\). Thus its optimized exponent is no larger than either C or D. Combining the two independently valid bounds for the minus transform gives exactly \(\min(D,\max(C,L))\), and also controls the plus transform and their adjacent-order difference.

The inherited threshold normalization has exponent N and a nonvanishing polynomial prefactor, separately in the fixed-order and fixed-positive-η regimes. Hence the normalized bound is Γ−N. Subtracting N cancels between the numerator and denominator of the relative rate (14); it must not be omitted in a standalone statement about the witness itself.

## Full exterior integral

The affine x-slopes defining C are uniformly bounded, and each positive vertical contour also has bounded x-slopes. Choosing approximate optimizers followed by a finite cover therefore gives a uniform compact-interval rate estimate, with an arbitrarily small exponent tolerance. This does not require an optimizing contour to exist at every point.

A single fixed residue circle, together with (12), supplies a bound of the form \(\operatorname{poly}(a)e^{t(A-ux)}\) for large x. It is integrable against the critical vacuum comparison and the cumulative all-spin reference measure. This uniform tail bound justifies passage from the pointwise envelope to the integrated exterior exponent.

Every function entering Γ has the property that its value plus ux is nonincreasing; maximum, minimum, and contour optimization preserve it. Thus \(2\sqrt x+\Gamma(x)\) decreases strictly after \(x=u^{-2}\). In the relevant regime \(\beta<1<u^{-2}\), its maximum is in the stated compact interval. The bounds concern the whole unsigned exterior integral, not just a scalar sample, although a scalar interval will suffice for the lower estimate below.

## Quartic geometry

The stationary equation (15) has unique roots \(p\in(0,1)\) and \(-q\in(-u,0)\), with p>q. On the remaining negative interval, its root function vanishes at both endpoints and has its sole maximum at \(y^3=u\). Differentiating there yields

\[
\lambda''(-u^{1/3})=-\frac{6(1-u^{2/3})}{1-u^2},
\]

which verifies the splitting coefficient in (17). The quartic has no further real roots outside these intervals, so the other two roots become a conjugate pair above this maximum. Vieta's relation places that pair strictly to the left of \(-u\), as in (18). The turning value is less than one, so the full exterior x≥β lies above the collision.

Eliminating x gives the action identity (19). Substitution of the displayed complex-root expansion verifies its coefficients through \(L^{-3}\) and gives

\[
\Re\Psi_{u,0}(z;x)
=-u(x+\beta)-\frac{\beta^2u}{(1-u^2)x}+O(x^{-2}).
\]

On the complex branch, differentiation of the action uses stationarity and yields the positive derivative of G in the note. Its limit is zero, so G<0 throughout that branch. The positive action has derivative less than −u, while the complex real action has derivative greater than −u. Their strict ordering at x=β and their different limiting slopes prove the unique crossing after β. The earlier crossing with the line \(-u(x+\beta)\) is exactly (22).

The accessible positive residue saddle has the explicit curvature

\[
\Psi''_{u,0}(p;x)
=\frac{2\beta(u+p^3)}{p^3(p+u)}>0.
\]

For fixed x>4β, the admissible circle through p has a unique nondegenerate angular maximum. Its leading term is

\[
A_\nu(t,x)\sim
\frac{(1+u)p^{-\nu}}
{(p+u)\sqrt{2\pi t\,p^2\Psi''_{u,0}(p;x)}}
e^{t\Phi_u(x)},
\]

which is positive. This is an asymptotic for the residue term alone at fixed order and fixed parameters. Neither this computation nor the complex-root locations determines a complex-cycle coefficient for J.

## Envelope barrier

At x=β, both C and D dominate the positive-real minimum S. Hence Γ(β)≥S(β), and the previously proved moderate-u and large-η boundary comparisons remain valid in the correct direction.

In the remaining region, the proof evaluates both candidate upper envelopes at the same exterior point \(x=u^{-2}\). The old D bound exceeds the normalized source maximum by a strict margin. Independently, testing \(\ell_\eta\) at q=1 gives \(\ell_\eta\ge-\beta u\), and therefore

\[
2\sqrt x+\max(C,L)-S_\eta(0)
\ge\frac1u-2\beta u-2\beta\ge\frac{13}{5}>1.
\]

The source increment is at most \(2\sqrt\kappa\le1\). Taking the minimum of the two envelopes preserves a strict gap because both comparisons use the same point x. This proves (23). It is a pointwise strict statement in fixed parameters, not a uniform negative margin for parameters changing with a, and it remains a limitation of an upper envelope.

## Actual denominator

The extension beyond the protected boundary is valid and can be made quantitative. Put d=1−u². For every positive vertical line, the ratio of the positive term in the phase difference to its first negative term is bounded by

\[
\frac{x}{\beta}\frac{d\sigma}{\sigma+u}
\frac{\sigma^2+w}{(\sigma+u)^2+w}
\le\frac{xd}{\beta}.
\tag{1}
\]

It is therefore strictly less than one throughout the nonempty interval \(\beta<x<\beta/d\), uniformly in vertical displacement. On the same interval,

\[
g_x'(z)\ge\beta+\frac{\beta-xd}{z^2}>0.
\tag{2}
\]

For z≤u the additional derivative term is positive; for z>u, use \(z^2(z-u)<(z+u)^3\) to obtain (2). Thus the positive saddle is globally unique and nondegenerate on an explicit interval beyond β. The strict contour maximum and its tail gap hold uniformly on compact subintervals there.

For fixed η>0, the minus/plus exponent ordering and the positive adjacent-order prefactor persist. In fact the earlier ordering proof using \(g_x(z)+g_x(1/z)>0\) applies on this enlarged interval, and \(z_x<z_0\) keeps the prefactor \(z_0/z_x-1\) positive. Rounding remains confined to compact prefactor ranges. At η=0 the separate reciprocal-saddle calculation supplies the positive adjacent-order coefficient; it is not obtained by setting η=0 in the growing-order formula.

Choose a fixed x>β in this interval and integrate the positive leading witness on a compact scalar-row interval around x. That row is exterior, and absolute values prevent cancellation with other rows. The actual denominator therefore has lower exponential rate at least \(2\pi(2\sqrt x+S_\eta(x)-N_\eta)\). Let x decrease to β after taking the large-a bound. Combining this with the exact source exponent gives precisely the limsup upper bound (27), with the correct inequality direction.

The moderate-u boundary gap makes this actual ratio exponentially small for \(u\ge1/5\) and \(\kappa\le1/4\). The large-order gap does so for \(\eta\ge\beta^{3/2}\) and every \(0<\kappa<\beta<1\). These conclusions use a lower bound for the true denominator, rather than a lower bound on a contour upper envelope. They do not resolve \(u<1/5\), \(\eta<\beta^{3/2}\).

The final open-problem list correctly retains the missing homology coefficients, possible Stokes change, adjacent-order cancellation, and an integrated lower estimate through oscillatory zeros. An action comparison or a formal complex saddle expansion alone would not supply any of those facts. No new finite computation is needed for the reviewed analytical conclusions.
