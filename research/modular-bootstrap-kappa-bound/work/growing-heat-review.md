# Growing-order heat review

Date: 2026-09-22. Reviewed the stable growing-order extension, equations (27)–(35), in [heat-window.md](heat-window.md), the `large_*` functions in [heat-window.py](heat-window.py), and the 42 growing-order records in [heat-window.json](heat-window.json). The fixed-order result has its separate [review](heat-review.md). The author coordinated the formula freeze and metadata changes before this review was recorded.

## Verdict

The growing-order analytic result passes. For fixed \(\eta>0\), \(0<u<1\), and \(0<\kappa<\beta<1\), the exact normalized witness is a legitimate thermal null functional under the critical weight. Its macroscopic source overlap has the stated positive leading amplitude and exact exponential rate. The explicit contour minimax gives a valid exterior upper rate, hence the variational formula (34) is a necessary relative-error lower rate under the inherited original-source and modular-repair premises.

The floating-point nested optimizer does not certify a numerical value or a one-sided bound for (34). Its negative outputs are exploratory estimates. The analytic validity of (34) and the absence of a certified numerical optimization are separate conclusions; no improved κ range or endpoint result follows from the recorded numerical displays.

## Source saddle

Let

\[
g_x(z)=\beta(z-z^{-1})+\frac{x(1-u^2)z}{(z+u)^2}.
\]

For \(0\le x<\beta\),

\[
g_x'(z)=\beta(1+z^{-2})+
\frac{x(1-u^2)(u-z)}{(z+u)^3}
\ge\beta+\frac{\beta-x}{z^2}>0.
\]

For \(z<u\), the additional term is positive; for \(z\ge u\), the displayed lower bound follows by bounding its magnitude by \(x/z^2\). The limits at zero and infinity have opposite signs, so \(g_x(z)=\eta\) has exactly one positive solution. At that solution,

\[
\partial_z^2\Psi_{u,\eta}(z_x;x)=g_x'(z_x)/z_x>0.
\]

Moreover \(g_x(z_0)>g_0(z_0)=\eta\) for \(x>0\), giving \(z_x<z_0\).

The review supplied the direct source-contour comparison now used in (28)–(29). For \(w>0\), the only positive term in the vertical phase difference, divided by the magnitude of its first negative term, is

\[
\frac{x(1-u^2)\sigma(\sigma^2+w)}
{\beta(\sigma+u)((\sigma+u)^2+w)}<x/\beta<1.
\]

The logarithmic term is nonpositive. Thus the phase is strictly below its real-axis value everywhere else on every positive vertical line. This proves source-saddle dominance throughout \(0<x<\beta\), without an extra restriction on \(\kappa/\beta\). The strict gap is uniform outside a small saddle neighborhood on compact macroscopic source intervals. At vertical infinity the phase tends to minus infinity for fixed \(\eta>0\).

The strict ordering of the two transform exponents is also correct. Reciprocal substitution identifies the plus exponent with the minus exponent at parameter \(-\eta\). Since \(g_x(z)+g_x(1/z)>0\), the corresponding saddles satisfy \(z_\eta z_{-\eta}<1\). Therefore

\[
\partial_\eta(S_\eta-S_{-\eta})
=-\log(z_\eta z_{-\eta})>0.
\]

The exponents agree at zero, so the minus transform strictly dominates for every \(\eta>0,x>0\) in the source regime. This proof also covers \(z_x<1\).

## Growing order and threshold

Write \(\lambda=2\pi a\) and \(\nu_a=\lambda\eta+\delta_a\), with \(0\le\delta_a<1\). The exact Bromwich formula becomes

\[
\frac1{2\pi i}\int
 z^{-\delta_a-1}A_h(z)e^{\lambda\Psi_{h,\eta}(z;x)}\,dz,
\qquad A_h(z)=\frac{1+h}{z+h}.
\]

Thus the growing order is included in the exponential phase, while rounding affects only a uniformly controlled prefactor. No fixed-order large-argument Bessel expansion is being reused outside its regime.

At zero both transforms have the same nondegenerate saddle \(z_0>1\). Their amplitude difference is exactly

\[
A_{1/u}(z_0)-A_u(z_0)
=\frac{(1-u^2)(z_0-1)}{(1+uz_0)(z_0+u)}=D_0>0.
\]

The Gaussian saddle factor is \((2\pi\lambda Q_0)^{-1/2}\), verifying every factor and the positive sign in (30). For the adjacent order, keep the same \(\eta\) and replace the residual power \(\delta_a\) by \(\delta_a+1\). Its normalization acquires \(z_0^{-1}\), while its dominant source contribution acquires \(z_x^{-1}\).

Before adjacent-order subtraction, the leading source term is negative because it is minus the dominant \(T_{-r}\) contribution. The second normalized term multiplies this by \(z_0/z_x>1\). Subtracting it therefore produces the positive factor \(z_0/z_x-1\), giving exactly (31). All remaining factors are positive and bounded away from zero on compact source intervals. The residual powers lie in the compact ranges \([0,1]\) and \([1,2]\), so the saddle errors and prefactor bounds are uniform in rounding.

For each fixed \(a\), the semigroup still multiplies the Laguerre coefficients by a geometric factor. It therefore supplies the exponential decay and derivative convergence used in the critical-weight thermal closure, regardless of how the seed order changes between different values of \(a\). Exact Hankel oddness and the zero value at the threshold hold before taking any asymptotic limit.

## Normalized tail and signed source

The zero-energy saddle applied to the seed itself gives

\[
I_{\nu_a}(4\pi\beta a)
\sim\frac{z_0^{-\delta_a-1}}{\sqrt{2\pi\lambda Q_0}}
 e^{\lambda S_0^{(\eta)}}.
\]

Comparison with (30) yields

\[
\frac{I_{\nu_a}(4\pi\beta a)}{d_{\nu_a,r}}
\longrightarrow\frac1{D_0},
\]

uniformly in the rounding error. The same holds for the adjacent order. As the seed obeys \(0\le f_{\nu,B}\le I_\nu(4\pi B)\), the exact heat-kernel estimates

\[
\int K_r(E,F)\,dF=(1+u)e^{-2\pi uE},
\qquad
\int|K_{-r}(E,F)|\,dF\le(1+u^{-1})e^{-2\pi uE}
\]

prove \(|v_{\beta a,r,\eta}(E)|\le C e^{-2\pi uE}\) for all sufficiently large \(a\), with fixed-parameter constants. Kernel derivative bounds likewise give \(O(E)\) control at zero. These bounds are stronger than the polynomial-prefactor tail asserted in the note.

Consequently the normalized source contribution from \(E\le\delta a\) is exponentially bounded by \(e^{4\pi\sqrt\delta a}\) up to inherited polynomial factors. The main normalized source phase is positive at some small positive \(x\): its value is zero at zero and its finite linear loss is dominated by \(2\sqrt x\). The non-leading vacuum remainder replaces \(2\sqrt x\) by \(\sqrt x\); compactness gives a strict gap between its maximum and the leading one. The theta mass is polynomial under its inherited bound. Together with the positive macroscopic amplitude (31), these facts exclude signed-source cancellation and justify the claimed exact source rate.

The argument still depends on the original denominator-one vacuum factorization and remainder estimates. It neither assumes that the entire signed baseline is positive nor extends to an arbitrary different source without a new overlap proof.

## Exterior minimax

For fixed \(\sigma>0\), the inner real phase in (32) tends to minus infinity as \(w\to\infty\), because \(\eta>0\). Its derivative has numerator

\[
-\beta\sigma B_w^2+x(1-u^2)(\sigma+u)A_w^2
-\frac\eta2 A_wB_w^2,
\]

after multiplication by the positive denominator \(A_w^2B_w^2\). This is precisely the cubic (33). Hence the supremum is attained at zero or a nonnegative stationary root; no endpoint at infinity is missing.

The global comparison with the plus transform is sound. For each reciprocal pair \(z=e^t,1/z\), the positive-real plus phase includes a value no greater than either minus value. Taking infima gives \(S_+\le S_-\le D_{u,\eta}\). The plus phase decreases in vertical displacement, so its positive-real minimum is a valid contour upper bound for its complete transform.

Every contour phase has its \(x\)-slope in \([-1/u,-u]\). Taking a supremum in \(w\) and an infimum in \(\sigma\) preserves both one-sided slope bounds. Therefore \(D_{u,\eta}\) is Lipschitz and

\[
2\sqrt{x_2}+D_{u,\eta}(x_2)
<2\sqrt{x_1}+D_{u,\eta}(x_1)
\quad\text{if }x_2>x_1>1/u^2.
\]

This proves the exact compact localization of the variational exterior maximum. It is not an assertion that the numerical routine has found that maximum.

For the integrated large-\(a\) upper bound, choose an approximately optimal contour at each point of a compact \(x\)-interval. The common slope bounds and a finite subcover give finitely many contours whose phase bounds are uniformly within an arbitrarily prescribed tolerance. On each chosen contour, \(z^{-\delta_a-1}/(z+h)\) has a uniformly bounded absolute integral for \(\delta_a\in[0,1]\). This verifies the needed uniform prefactor estimate. Finally, the global normalized heat bound makes the region \(E/a\) arbitrarily large exponentially negligible against the critical majorant. Thus the pointwise contour infimum legitimately yields the integrated exterior rate and formula (34).

At a unique smooth collection of active optimizers, envelope differentiation gives exactly (35), including its factor \(2\pi\). At branch ties, one should use active-branch directional or envelope derivatives; no global convexity in \(\eta\) has been established. The author was notified of this wording qualification.

## Numerical direction and replay

The cubic coefficients in `large_contour` match (33). The routine evaluates its real stationary candidates using floating-point root classification. `large_envelope` then searches finitely many \(\log\sigma\) values and locally refines selected brackets. `large_rate` searches finitely many exterior points and locally refines selected peaks.

Even if the cubic roots were exact, these nested approximations would not certify the final rate in one direction:

* Restricting the contour minimization can overestimate \(D_{u,\eta}(x)\), which would conservatively enlarge the denominator exponent at that point.
* Restricting the exterior maximization can underestimate its supremum, which would increase the displayed relative rate.
* Floating-point stationary-root classification and local refinement add further uncontrolled numerical error.

These effects do not produce a guaranteed lower bound on (34). A rigorous numerical lower rate would require, in particular, a verified upper bound on the complete exterior supremum. The manuscript's explicit exploration caveat is therefore essential.

Using pinned SciPy 1.17.0 and NumPy 2.5.3, all 42 recorded growing-order points were replayed by evaluating `large_rate` at their saved parameters: 20 coarse points, 16 refinement points, and 6 small-order points. Every numerical field matched exactly. The parameter optimization itself was not independently certified, and replay does not validate a global minimax.

During coordination the author renamed the legacy conservative source diagnostic to `source_vertical_derivative_sufficient_check`. Its current true values remain valid, but that stronger derivative test is not required by the source theorem after (28)–(29). The script's modes now preserve fields generated by the other modes.

## Independent check

The `ring_single` reviewer and its child independently checked the growing-order source saddle, strict transform ordering, normalization, adjacent-order sign, rounding uniformity, and normalized near-zero control. The separate `heat_contour_review` reviewer checked the cubic, plus-transform comparison, Lipschitz tail localization, finite contour cover, and numerical error direction. This review combined those checks with direct derivation and replay. No substantive gap was found in the analytic result, and no reviewed source or fixed-order review file was edited.
