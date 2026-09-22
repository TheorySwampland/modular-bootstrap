# Independent heat-tail review

Date: 2026-09-22. Reviewed the complete written derivations of the [closed-cycle lemma](../output/heat-cycle-lemma.md) and [actual heat-tail lower bound](../output/heat-tail-lower.md). The review coordinated a freeze with `review_thermal`, independently derived the contour, normalization, and absolute-pairing steps, and commissioned a separate check of every local-patch and global-gap estimate. It did not rely on the prior reviewers' verdicts. The original transform and source premises are those of [heat-window.md](heat-window.md); the previously reviewed complementary regions are in [heat-saddle.md](../output/heat-saddle.md).

The two notes pass. The explicit closed contour proves that the conjugate saddle pair contributes; adjacent-order normalization leaves a nonzero coefficient; and integration over a fixed scalar energy interval supplies the actual unsigned denominator lower rate. This closes the previously open weak-heat region for the specified single-window family with fixed parameters.

For \(0<\kappa\le1/4\), \(\kappa<\beta<1\), \(0<u\le1/5\), and \(0\le\eta\le\beta^{3/2}\), the displayed bound

\[
\limsup_{a\to\infty}\frac1a\log\mathcal Q_a
\le2\pi\left(\log5-\frac{17}{10}\right)<0
\]

is justified. Together with the two complementary regions in the heat-saddle theorem, this establishes a strictly negative actual-ratio exponent for every fixed member of the stated family throughout κ≤1/4. It does not establish a uniform prefactor across varying parameters, cover arbitrary window combinations, or prove that a repair exists.

## Scaling and exact cycle

With \(x=u^{-2}\), \(R^2=xd/\beta\), \(M=\beta R\), and \(z=R(w-v)\), direct substitution gives the phase and amplitude in the cycle lemma. In particular,

\[
p=\frac{\beta u^2}{d}\le\frac1{24},\qquad
v=u\sqrt p\le\frac1{5\sqrt{24}},\qquad
q=\frac\eta{\beta R}\le\frac{\beta u}{\sqrt d}\le\frac1{\sqrt{24}}.
\]

These imply every coarse box bound on c and α. The amplitude after extracting the growing-order logarithm is exactly \((1+u)R^{-\delta-1}(w-v)^{-\delta-1}/w\), apart from the common \(1/(2\pi i)\) contour factor. No power of R is missing.

Close the upward Bromwich line by the large left semicircle centered at its positive abscissa. Its orientation is counterclockwise. On this arc, the real part of \(\beta z\) is bounded above and the reciprocal phase terms are uniformly bounded for sufficiently large radius T. The arc length is O(T) and the rational factor is \(O(T^{-\nu-2})\), so the closing integral is \(O(T^{-\nu-1})\) and vanishes even for ν=0. Both finite singularities are enclosed. This proves the exact closed-cycle identity before any saddle approximation.

The logarithmic phase need not be globally single-valued. One full turn around \(w=v\) multiplies its exponential by \(e^{-2\pi i\lambda\eta}\) and the residual amplitude by \(e^{-2\pi i\delta}\). Their product is \(e^{-2\pi i\nu}=1\). Thus fractional logarithm extraction introduces no branch contribution into the exact integer-order integral. Near each saddle one can use the principal logarithm, with the product unchanged.

The base contour is a positive radial graph, with minimum radius greater than 0.593, enclosing both 0 and v. Turning on the two translated patches and their tapers continuously keeps \(|w|>0.593-0.01>0.58>v\). The homotopy crosses neither singularity and preserves both winding numbers. Simplicity of the deformed contour is unnecessary. This is an explicit contour representative of the correct integral, not a conjecture about saddle-cycle coefficients.

## Base bound and perturbed saddle

On the base path, direct substitution gives

\[
\Re f_0+q\log c
=-2c\bigl[\Delta\sinh(\Delta/2)
+\alpha(\sinh(\Delta/2)-\Delta/2)\bigr].
\]

The first term contributes at most \(-c\Delta^2\). The possible relative loss from the second is at most \(\alpha|\Delta|\cosh(|\Delta|/2)/24<0.01\), proving (4) in the correct direction. The logarithm difference in H is analytic on this contour because \(|v/w|<1\), and the displayed geometric bound gives \(|H|<0.021\).

On the radius-0.01 disk around each base saddle, the factorization of \(f_0'\) gives its lower bound greater than 0.0189, whereas the derivative perturbation is less than 0.014. Rouché counts exactly one zero including multiplicity, so it gives a simple full saddle, not merely existence of a root. All disks and connecting segments remain away from both singularities.

The critical-value estimate retains the second-order cancellation \(f_0'(w_0)=0\). Bounding the logarithmic series by \(t+t^2/[2(1-t)]\) and integrating the second derivative along the short segment gives loss less than 0.010916. This justifies the stated 0.011 action margin without a sampled saddle computation.

## Local patch and global gap

The bounds \(A_1,A_2,B_2,B_3\) follow by differentiating H and \(f_0\), using

\[
|(w-v)^{-k}-w^{-k}|\le\frac{kv}{s^{k+1}}.
\]

The chain rule for the translated path has both terms: the perturbation of \(f''\) multiplies \((w_b')^2\), and the perturbation of \(f'\) multiplies \(w_b''\). The expression in (11) includes both. The sign in the real base-curvature estimate is also correct: the negative \(P''\) term uses lower bounds on c and \(\sin^2\theta\), while the possibly positive remaining term is bounded in modulus.

The narrow margins were independently recomputed using exact fractions. The displayed decimal values below are only labels for those exact rational expressions.

| Expression | Verified comparison |
| --- | --- |
| Global \(|H|\) bound | \(0.02048709888310482<0.021\) |
| Rouché base derivative | \(0.01895892559552985>0.0189\) |
| Rouché perturbation | \(0.013689999354334148<0.014\) |
| Critical-value loss | \(0.010915068143497587<0.010916\) |
| Curvature perturbation | \(0.32040598331487063<0.320406\) |
| Base curvature | \(-1.573162600576125<-1.5731626\) |
| Combined curvature | \(-1.2527566172612543<-5/4\) |
| Taper increase | \(0.00828493803940199<0.008285\) |
| Taper phase gap | \(0.00577756196059801>0.0057\) |

For example, the exact base-curvature expression differs from −1.5731626 by \(-4609/8000000000000\). Its sign was not inferred from a rounded display. The taper estimate bounds \(f_0'(w_b)\) by integration from the base saddle and then adds both the translation and H corrections. No derivative bound on the taper is needed for this phase comparison; a fixed smooth taper has finite length and suffices for the subsequent integral estimate.

Outside the two neighborhoods, an elementary rational certificate is

\[
\sqrt{1-0.105^2}>0.9944,
\]

\[
0.9944(0.2-0.2^3/6)-0.105(0.2^2/2)
=0.195+\frac{1703}{3750000}>0.195.
\]

The global phase gap is exactly bounded below by

\[
0.99(0.978)(0.195)^2-0.021-0.011
=\frac{9633131}{2000000000}>0.004.
\]

Thus the local negative curvature, taper, and exterior portion of the contour together give strict phase separation everywhere away from the two full saddles. The bounds are genuine analytical estimates on the entire cycle.

## Nonzero contributions and action

On each translated inner patch, \(f'(w_*)=0\) and

\[
\Re\left(f''(w_*)[w_b'(\theta_0)]^2\right)<-5/4.
\]

The local amplitude and \(w_b'(\theta_0)\) are nonzero. The resulting complex Gaussian integral therefore has a nonzero leading coefficient. Reflection reverses the path orientation; combined with the factor \(1/(2\pi i)\), this makes the lower contribution the conjugate of the upper contribution. Their real sum can vanish at individual energies, but neither individual coefficient is missing. The exact contour and its global gap suffice for this conclusion without identifying abstract steepest-descent cycles.

For the sharper tail action, vary only v with p and q fixed. The unique simple saddle in its fixed disk continues analytically throughout this interval. Its critical-value derivative is exactly

\[
\frac p{(w_*-v)^2}+\frac q{w_*-v},
\]

whose absolute bound is \(0.2700188170072231<1/2\). Integrating from v=0, where the real base action is \(-q\log c\ge0\), and using \(Mv=\beta u\) proves the lower bound (6). This is a bound on the actual contributing saddle action.

Every coarse box and phase inequality has a strict margin. For each fixed allowed parameter triple, the construction therefore continues to an open x-interval around \(u^{-2}\). The local Gaussian expansions are uniform on that interval and over the compact rounding-power ranges. No uniformity as the heat parameters themselves approach a boundary is required or claimed.

## Normalization and plus transform

The positive vertical line through z=1 bounds the complete plus transform by exponent \(2\beta-x\), also at growing order: the logarithmic real part is nonpositive and the residual prefactor is absolutely integrable. The zero-energy exponent satisfies N≤2β, and N>0 in both order regimes. Hence the plus contribution's weighted normalized exponent is at most −13 at the chosen exterior point, while the independently derived minus-pair action bound gives a weighted normalized exponent greater than one. There is no cancellation between those exponentially separated terms and no circular use of the desired lower bound.

The adjacent-order coefficient is \(z_0/z_*-1\) in growing order and \((\nu+1/2)/[(\nu+3/2)z_*]-1\) at fixed order. These expressions follow from the ratio of the two zero normalizations and the factor \(z_*^{-1}\) acquired by the adjacent saddle amplitude. They cannot vanish because \(z_*\) is nonreal. All other factors are continuous and nonzero on the compact rounding interval, so their moduli have positive lower bounds at each fixed parameter triple.

The powers of λ are correct: the complex Gaussian contributes \(\lambda^{-1/2}\); division by the fixed-order normalization \(\lambda^{-3/2}\) leaves λ, while division by the growing-order normalization \(\lambda^{-1/2}\) leaves no power. The two regimes are treated separately rather than substituting η=0 into a growing-order amplitude that would degenerate.

## Fixed energy averaging

At \(E=x_0a+s\), \(|s|\le1\), stationarity gives the linear action change \(-2\pi F_u(z_*)s\). The quadratic remainder is O(1/a) after multiplying by λ, and the saddle amplitude changes by O(1/a). This proves the local form (13) with an additive O(1/λ) error after its common exponential and polynomial factor, uniformly in s and rounding.

The energy frequency is nonzero because

\[
\Im[-F_u(z_*)]=\frac{d\Im z_*}{|z_*+u|^2}>0.
\]

For fixed nonreal F, the absolute integral of \(\Re(e^{i\vartheta}e^{-2\pi Fs})\) on \([-1,1]\) is continuous in the phase and never zero. Its minimum is consequently positive. Applying this to the arbitrary phase of \(b_ae^{i\lambda\Theta}\) proves (15) uniformly in the phase and rounding sequences. A pointwise cosine lower bound is neither needed nor asserted.

On this scalar interval, the weight factor after extracting \(a^{-11}e^{2\lambda\sqrt{x_0}}\) converges uniformly to

\[
\frac{\epsilon}{x_0(1+x_0)^{10}}
e^{2\pi s/\sqrt{x_0}},
\]

which is strictly positive. Since \(x_0=u^{-2}>\beta\), the interval is exterior for sufficiently large a. Retaining this scalar interval alone gives the claimed lower bound on the full unsigned denominator; all other spins add nonnegative mass.

The final source comparison has the correct direction. The actual denominator exponent is at least \(2\pi(27/10-\log5)\), whereas the inherited exact source exponent is at most \(4\pi\sqrt\kappa\le2\pi\). Their difference is the upper bound on the actual ratio stated in (2). The inequality \(\log5<17/10\) follows already from the first five positive terms of \(e^{17/10}\).

## Reproducible finite check

The [exact checker](../output/verify-heat-cycle.py) and [JSON certificate](../output/heat-cycle-certificate.json) preserve 38 passing checks. They use standard-library rational arithmetic, exponential Taylor sums with an explicit geometric remainder, reciprocal bounds for negative exponentials, and elementary alternating trigonometric bounds. All decimal inputs are exact fractions. The records also include the critical-action derivative and final logarithmic separation.

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/output/verify-heat-cycle.py
```

The checker verifies finite inequalities used by the proof. It does not certify contour homology, Gaussian asymptotics, source premises, or a spectrum construction. Those conclusions depend on the analytical arguments reviewed above. No floating-point parameter scan enters the result.
