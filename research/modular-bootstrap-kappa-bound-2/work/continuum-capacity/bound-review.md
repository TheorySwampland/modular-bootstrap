# Scalar bound review

The scalar verifier passes mathematical and implementation review. Both saved functionals are rigorously rejected as excluding directions; neither diagnostic establishes a continuum capacity upper bound.

This record was written by `/root/adaptive_crossing/scaling_review` on 2026-09-29. The separate subagent `/root/adaptive_crossing/scaling_review/exponential_certificate` reviewed the implementation and independently repeated the physical calculation without importing repository implementations. This record concerns the scalar bound; the partial-tail reconstruction is reviewed separately in [review.md](review.md).

| Artifact | SHA-256 |
| --- | --- |
| [bound.py](bound.py) | `95e47308dc673d13a800cfb2e9f2212d33b490720a12a266bda503ea10102de2` |
| [failed-functional.csv](failed-functional.csv) | `70368415d56b30a5132f20ac80d6db175cdb9fcbb22fbed9ffe3e91f6c7422f4` |
| [failed-functional-diagnostic.json](failed-functional-diagnostic.json) | `0bf2e10c6c55d2917a742d7c06810d517e10a0028bef9ae05b24e3a8cfdd4f6f` |
| [functional.csv](functional.csv) | `cde0ac522ae84b167a7dbde6148beefc6c7e35ee9834086ff12990544466d472` |
| [final-functional-diagnostic.json](final-functional-diagnostic.json) | `04fa2ccfd4e3c60da0d8ef575172d537b4ffe2b29142e3db2e303e6875374652` |

The diagnostic binds the same verifier and functional hashes and the immutable prefix, manifest, and old-tail inputs.

## Criterion

Use the anchor mass $A>0$, $q(E)=e^{-\pi E}d(E)$, and $d(E)=1-2e^{-3\pi E}$ from [the continuum reduction](../prefix-rescue/dual.md). For the saved rational row vector $\ell$, the correct anchor-normalized functional is

\[
\Phi(E,J)=\frac{A}{q(E)}\sum_{i=0}^{150}\ell_i\lambda_i k_i(E,J)
=c+\frac{N_J(E)}{d(E)},
\qquad c=-\frac{A\ell_{\rm anchor}\lambda_{\rm anchor}}{\sqrt2}.
\]

The source is $s=\ell\cdot\beta$. Every feasible positive tail induces a probability measure whose expectation of $\Phi$ is $s$. Thus a valid global bound $U<s$ excludes the requested continuation. For $\ell_{150}>0$, any global bound also gives

\[
\Theta\le1+\frac{U-s}{\ell_{150}\delta},
\qquad \delta=\beta_*-v_0>0.
\]

An anchor shift changes $U$ and $s$ equally. The capacity conversion uses the hashed, previously certified old-tail enclosure for $\delta$; this verifier does not reconstruct that earlier feasibility proof. The global functional bound itself is independent of that proof.

## Enclosure

The 300 nonanchor terms combine into 190 exact rational heights. For each integer spin the code sums signed contributions at each height before bounding a scalar exponential polynomial. On a cell $E=l+wt$, it extracts a common positive exponential and writes the remainder as $\sum_r b_r e^{s_rt}$. Its Taylor coefficient is $\sum_r b_rs_r^k/k!$, so interrow cancellation is retained at every order. The remainder bound

\[
R_n\le\sum_r|b_r|e^{\max(0,s_r)}\frac{|s_r|^{n+1}}{(n+1)!}
\]

is valid on $0\le t\le1$. Conversion to Bernstein coefficients uses the exact factors $\binom jk/\binom nk$; their extrema enclose the polynomial. The signed common-exponential multiplication and positive-denominator division use the correct endpoint directions. In particular, a negative upper numerator is divided by the upper denominator bound.

The complementary reference-margin calculation directly encloses $N_J-(U-c)+2(U-c)e^{-3\pi E}$. This preserves cancellation with the proposed bound as well as with other rows. Intersecting its valid range with the shifted range is safe. Independent tests covered both sign branches, doubled-precision endpoint comparisons, and successful global proofs for nonconstant sparse test functionals. In a tight positive test, the shifted estimate alone exceeded the target by a factor of $28.96$, while the combined calculation proved the bound with 29 checked cells and three exterior-pruned intervals. These were verifier tests, not research exclusion results.

For the exterior, grouped phase coefficient absolute sums bound each $|C_r(J)|$ uniformly over every integer spin. Hence $c+\sum_r B_re^{-\alpha_rL}/d(L)$ bounds $\Phi$ for all $E\ge L$, including unbounded spins. The finite cells cover $0\le J\le\lfloor L\rfloor$ and $\max(28,J)\le E\le L$. Together they cover a closed enlargement of the strict-tail domain. A global success requires every cell and the exterior to pass; count or depth exhaustion returns an unproved result.

## Rejected direction

The saved 1,024-bit diagnostic checked 46,795 strict atoms and refined 24 stationary-point brackets. It found $(E,J)=(1793/64,22)$ with

\[
s=0.8259586763020066632158\ldots,
\qquad
\Phi(E,J)=1.473687034535457798555\ldots\times10^{52}>s.
\]

The independent reviewer reproduced both values at 1,280 bits using exact rational CSV coefficients and a separately coded vacuum expansion. The total pair weight $A/q(E)=1.778466609262666015486\ldots\times10^{202}$ is positive; the atom satisfies $E>28$ and $E\ge|J|$. It obeys the anchor exactly and therefore the shared thermal cap. The source and atom enclosures were strictly separated, and all input hashes matched.

This atom tests the functional's support bound. It does not preserve the other old moments and is not a continuation witness. It already lies in the discovery mesh, so the result does not establish a missing-grid obstruction either. It proves that this bounded-search direction cannot supply the required global separator. The diagnostic correctly skipped global subdivision and reported `global.proved=false`. The actual conditional capacity, its possible boundary at one, and full modular completion remain unresolved by these artifacts.

## Final direction

The reviewer separately checked the final Devex functional at the prescribed exact atom

\[
(E,J)=\left(\frac{32387181728157}{1099511627776},0\right).
\]

This was a single-point check, with no further search. The calculation used 1,280-bit Arb arithmetic, exact rational CSV coefficients, and directly coded physical kernels and the vacuum expansion $\sqrt y[e^{60\pi y}-2\cos(2\pi x)e^{58\pi y}+e^{56\pi y}]$. It imported no repository implementation. The final functional and diagnostic hashes above and the immutable prefix and manifest hashes all matched.

The positive anchor-exact total weight is

\[
A/q(E)=1.64141587872167340060806397623306634\ldots\times10^{204}.
\]

The independently enclosed source and atom value are

\[
s=0.75011665920211242108124634473527245\ldots,
\qquad
\Phi(E,0)=4.08847303952947968187301817088526198\ldots\times10^{40}.
\]

Their difference was strictly positive in interval arithmetic, and both enclosures overlap the saved diagnostic. The exact atom has $E>28$ and $E\ge|J|$, obeys the anchor, and inherits its thermal-cap bound. As with the earlier atom, it need not preserve the other old moments. This independently confirms failure of the final functional as a continuum separator, without proving any lower or upper bound on the actual conditional capacity. The verifier and all numerical artifacts remained unchanged during this spot check.
