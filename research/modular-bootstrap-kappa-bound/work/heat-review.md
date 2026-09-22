# Heat-window review

Date: 2026-09-22. Reviewed the fixed-order result in [heat-window.md](heat-window.md), its [program](heat-window.py), and the fixed-order records in [heat-window.json](heat-window.json), against the thermal closure and original-source hypotheses of [inverse-rate.md](../output/inverse-rate.md). This review does not cover the growing-order extension, which is being developed separately.

## Verdict

The fixed-order proof passes. Under the stated inherited source and exact modular-repair premises, the heat witness gives a valid relative-error lower bound. Its small positive heat parameter strictly improves the cubic witness's logarithmic rate for every fixed \(0<\kappa<\beta<1\). It does not establish an improved feasible interval, a construction upper bound near the golden endpoint, or a global numerical optimization.

The evidence is analytic. The numerical replay separately confirms the recorded finite computations and does not certify saddle asymptotics, contour estimates, or optimization over unsampled parameters.

## Normalization and threshold

The Laguerre squared norm is \(1/(4\pi)\), so the heat kernel is \(4\pi\sum_n r^n\phi_n(E)\phi_n(F)\). Hille–Hardy therefore gives exactly the prefactors in (7) and (8). Analytic continuation \(r\mapsto-r\) replaces \(I_0\) by \(J_0\), and \(HT_r=T_{-r}\).

The zero-energy expansion can be checked without subtracting two uncontrolled leading terms. Put \(q_\pm=\omega+\alpha_\pm=2\omega/(1\mp r)\), with \(K=e^c/\sqrt{2\pi c}\). Integrating the first Watson correction gives

\[
(T_{\pm r}f_{\nu,B})(0)
=K\left[1+\frac{a_{1,\nu}-(\nu-\tfrac12)\omega/q_\pm-\omega^2/q_\pm^2}{c}
+O(c^{-2})\right].
\]

Since \(q_+^{-1}-q_-^{-1}=-r/\omega\) and \(q_+^{-2}-q_-^{-2}=-r/\omega^2\), their difference is

\[
d_{\nu,r}=\frac Kc r(\nu+\tfrac12)(1+O(c^{-1})).
\]

This verifies (11), including its positive sign. Both normalized terms have value one at zero; their difference is exactly threshold-zero and Hankel-odd. Normalizing after heat evolution is essential.

At reciprocal interior saddles, the curvature identity is

\[
\Psi''_{1/u}(1/s)=s^4\Psi''_u(s).
\]

Including this factor gives respective saddle amplitudes proportional to \(s^\nu\) and \(s^{-\nu-1}\), with the same positive common factor. Their ratio is \(s^{2\nu+1}\). Division by the two positive threshold normalizations and adjacent-order subtraction leaves precisely the positive factor in (18). Consequently neither the Hankel subtraction nor the threshold correction removes the source's leading exponential.

## Weighted closure

For \(r^2<\sigma<1\), diagonal Hille–Hardy and \(I_0(t)\le e^t\) give

\[
\sum_{n\ge0}\sigma^n\phi_n(E)^2
\le(1-\sigma)^{-1}e^{-4\pi\delta_\sigma E},
\qquad \delta_\sigma=\frac{1-\sqrt\sigma}{1+\sqrt\sigma}.
\]

Cauchy–Schwarz proves the geometric truncation error in (12). Adjusting a partial sum by its value at zero times \(\phi_1\) retains an exponential bound of this form: the adjustment coefficient is the unadjusted tail evaluated at zero, and \(|\phi_1(E)|\le C_\sigma e^{-2\pi\delta_\sigma E}\). Polynomial bounds on \(\phi_n'\), combined with geometric coefficient decay, give local derivative convergence and a uniform error \(O(E)\) at the scalar origin.

For each fixed \(a,B,r\), the remaining majorant is

\[
C_{a,B,r,\sigma}e^{-2\pi\delta_\sigma E+4\pi\sqrt{aE}},
\]

which is integrable against the all-spin measure away from zero by its polynomial cumulative growth. Only the scalar row occurs for \(E<1\), and the zero-value adjustment handles its \(dE/E\) singularity. Integer spin edges are integrable. These facts justify passing the finite thermal identities to the limiting witness under the critical weight. No uniform coefficient estimate as \(B\to\infty\) is required because that limit is taken later.

## Contour and saddle

The inverse Laplace expression for the compact seed is exact; convolution with the heat kernel gives (13), including its factor \((\omega+\alpha)\omega^\nu\). For \(u<1\), the \(w=y^2\) derivative of (16) can change sign only from negative to positive: the relevant ratio \(((\sigma+u)^2+w)/(\sigma^2+w)\) decreases strictly. Hence there is no interior maximum in \(w\), and the vertical contour supremum is exactly (17).

At the unique positive saddle, comparing the finite and infinite-height contour values gives \(s^2(s+u)>u\). This verifies the transition and shows that every macroscopic source point \(0<x\le\kappa<\beta\) lies in the strict saddle region. The prefactor decays sufficiently fast at vertical infinity to make the contour integral absolutely convergent.

Minimizing the two contour endpoints gives the claimed piecewise envelope. Below the transition, the positive-real saddle is admissible. Above it, the two endpoints intersect at

\[
\sigma=\frac{\beta u}{x(1-u^2)-\beta}.
\]

The denominator is positive in that branch. Substitution gives the rational term in (2). The reciprocal transform has decreasing vertical real part and the simpler bound \(\Phi_u\). Because the selected contour has \(\sigma\asymp x^{-1}\) at large \(x\), its prefactor contributes only powers of \(1+x\); the resulting tail \(-ux+O(x^{-1})\) is uniformly sufficient for the exterior integral. The contour estimate bounds the complete oscillatory function rather than assuming its positive saddle remains dominant everywhere.

## Signed source

The source argument correctly uses positivity only for the denominator-one leading vacuum term on macroscopic energy intervals. On such intervals the witness is uniformly positive by (19). A fixed-width scalar interval near the source maximizer supplies the matching lower rate; all-spin leading terms cannot have a larger exponent because \(\mathcal S(E,J)\le2\sqrt E\).

One useful explicit estimate verifies the low-energy step. For fixed \(\nu,r\), positivity and the kernel integral give

\[
\int_0^\infty K_r(E,F)\,dF=(1+u)e^{-\omega uE},
\]

whereas \(|J_0|\le1\) gives

\[
\int_0^\infty|K_{-r}(E,F)|\,dF
\le(1+u^{-1})e^{-\omega uE}.
\]

Since \(0\le f_{\nu,B}(F)\le I_\nu(c)\) and the denominator has size \(e^c c^{-3/2}\),

\[
|v_{B,r}(E)|\le C_{\nu,r}(1+B)e^{-\omega uE}
\]

for sufficiently large \(B\). Thus the region \(E\le\delta a\) has at most the rate \(4\pi\sqrt\delta\), up to polynomial factors, and the theta contribution has at most polynomial growth under its inherited mass bound. Near zero the scalar vacuum numerator and the exact threshold zero supply integrability.

The main normalized source phase is positive at some small \(x>0\), because \(\Phi_u(0)=2\beta\), \(\Phi_u'(0)=-1\), and \(2\sqrt x\) dominates the linear loss. The non-leading vacuum remainder has the smaller profile \(\sqrt x+\Phi_u(x)\). Compactness, strict pointwise separation for \(x>0\), and the positive main maximum prove a strict gap between their maxima. This excludes signed cancellation and establishes (22), conditional on the vacuum factorization and remainder bounds explicitly inherited by the note.

The exterior all-spin upper bound follows from the same scalar majorant and cumulative measure bound. Dividing the nonzero source pairing by this finite exterior norm gives the stated lower rate. If a proposed repair has infinite relative norm, the necessary lower bound holds trivially; no finiteness of an arbitrary repair is silently inferred.

## Small-parameter gain

Under \(r\mapsto-r\), one has \(u\mapsto1/u\); reciprocal phase symmetry therefore makes the positive-saddle value an even analytic function of \(r\) near zero. The saddle is nondegenerate at \(r=0\), and the displayed expansion is

\[
\Phi_u(x)=2\beta-x-\frac{x^2}{4\beta}r^2+O(r^4).
\]

The source maximizer remains the endpoint \(x=\kappa\). The exterior maximizer satisfies \(x_r=1-r^2/\beta+O(r^4)\). The \(\sigma=1\) contour bound localizes every exterior maximizer in one fixed compact interval, while \(x_c\to\infty\); therefore this maximization is inside the valid positive-saddle branch for small \(r\). Strict concavity gives uniqueness. The scalar exterior row attains the upper exponential rate there.

The resulting improvement is

\[
R_u+2\pi(1-\sqrt\kappa)^2
=\frac{\pi(1-\kappa^2)}{2\beta}r^2+O(r^4)>0
\]

for every sufficiently small fixed positive \(r\). Its negative baseline is not erased for sufficiently small \(r\), so this is a stricter necessary error estimate, not a feasibility or endpoint theorem.

## Computation

The fixed-order script was imported and its `main()` replayed with `__file__` redirected to a temporary directory, using pinned SciPy 1.17.0 and NumPy 2.5.3. This preserved the shared research files during concurrent work. All 28 fixed-order comparison entries and all 58 sampled-envelope entries match the current JSON exactly, as do the dependency and grid metadata.

The positive-saddle objective is strictly concave, validating its endpoint-or-unique-root logic. On the rational branch the stationary equation is exactly

\[
(1-uw)((1-u^2)w^2-\beta)^2
-\beta^2u(1-u^2)w=0.
\]

The script's degree-five coefficients match its expansion. The pole lies below the branch's lower endpoint; for \(w>1/u\), the derivative is strictly negative. Consequently the script includes the lower endpoint and all relevant real stationary candidates within its floating-point root classification. Numerical root classification and local refinement remain nonrigorous, as the note states.

At review time the JSON also contained concurrently added `growing_order_scope` and `growing_order` fields, which the inspected fixed-order `main()` did not generate. The author was notified to keep reproduction coordinated. Those fields, and the growing-order mathematical extension, are excluded from this review.

## Independent check

The `ring_single` reviewer and its independent child checked the heat normalization, zero-value expansion, adjacent-order amplitude, and critical-weight closure. The separate `heat_contour_review` reviewer checked the Bromwich formula, contour supremum, minimax envelope, reciprocal curvature, and small-parameter expansion. This review checked the signed-source argument, all-spin interpretation, code, and replay. No substantive mathematical gap was found in the fixed-order result, and no reviewed source file was changed.
