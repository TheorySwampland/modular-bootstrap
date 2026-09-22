# Review of two-variable moment matching

Date: 2026-09-23. Two independent full reads of [two-variable-moment.md](../output/two-variable-moment.md), equations (1)–(29), found no substantive mathematical gap. The reviewed theorem matches the actual all-spin vacuum source on a quadratically growing family of exact modular null rows, at a strictly decaying relative reserve cost. It does not prove a full repair.

## Global row and module review

The first independent reviewer checked the global closure, the energy module, linear independence and restriction consistency. The following points passed.

* The fixed-start rectangle has a real cutoff obstruction: \(\mathsf D_J^{33}v_{64,C}\) contains a nonzero derivative-of-delta term at C for \(|J|<C\). An interior analytic trace is not an ordinary global Hilbert row.
* The corrected starting order \(\nu_0=64+4K\) supports the Laguerre graph order \(m=2K+20\). Coefficient homogeneity in \(\mathsf D^k\), together with the finite-band Euler recurrence, gives weighted row growth at most \((1+j)^{2K+6}\). The resulting scalar summation exponent is at most \(-28\). Scalar-origin convergence follows separately from the first derivative and the exact value zero.
* The exact Bessel differential system and numerator update give \(L=N+65+6K\), polynomial bounds \(\lfloor3L/2\rfloor,\lceil3L/2\rceil\), and constrained Markov dimension \(2L+2\). Only the L-fold zero at x=0 is used. No nonzero-spin threshold zero at x=1 is assumed.
* The positive determinant comparison is uniform in the Bessel parameter and all coefficients of the physical linear combination. The finite graph approximation constants do not enter the quantitative moment-cost bound.
* Independence holds after first interpolating the vanishing relation at \(2K+1\) physical integer-spin nodes on their common open energy interval. The coefficient functions then continue analytically in x. The leading asymptotic of the highest spin coefficient is

\[
\partial_E^{2k}v_{n,C}
\sim-\frac{(2\pi)^{2k}}{d_{n+1}\sqrt{2\pi\lambda}}
 e^{\lambda\sqrt x}x^{n/2+1/4-k},
\]

so distinct highest Bessel orders cannot cancel. This is a fixed-finite-parameter independence proof, not a uniform order asymptotic used in the cost estimate.

Three clarifications from this review were incorporated before freezing: the largest compact P index is \(L_0\), whereas the largest Q index is \(L_0+1\); the integer-spin interpolation step is explicit in the independence argument; and Hahn–Banach only requires the source functional to vanish on the shell-restriction kernel, which the quantitative estimate already proves. Full injectivity follows from independence.

## Cost and source review

The second independent reviewer read the complete proof and checked the tensor estimate, exact constants, actual source, shell geometry and dual extension. No correction was requested.

* The new energy interval has length \(1/50\). Perturbed Chebyshev interpolation gives exactly \(10000D^4\,166^D\), with numerator distortion exponent \(1/(2100D^3)\) and denominator distortion exponent \(1/(49D)\).
* Integer nodes \(j_r=(r-K)\lfloor a/(50K)\rfloor\) remain distinct under \(K\le a/50\). The degree-\(2K\) polynomial extrapolation cost is at most \((12e)^{2K}\). There is no unaccounted factor exponential in \(aK\), and no missing spin-count factor in the tensor bound.
* Energy nodes may depend on the row being estimated: the rowwise norm bound is already uniform in every coefficient, so tensoring remains valid for arbitrary two-variable cancellations.
* The full spinning Jacobian is at least dx. The joint reserve phase uses both spinning square roots, not the larger scalar reserve. The proposed shell lies strictly between the two shaped cutoffs.
* The source estimate is the actual all-spin absolute vacuum bound. Its prefactor is \(33a^3\); no point-evaluation or leading-denominator substitution is present.
* The exact dual prefactor is \(330000\,3^{10}\epsilon_0^{-1}a^{13}D^4\). The Hahn–Banach target sign gives \(\langle f,n_a+r\rangle=0\). The support and endpoint assertions are measure-theoretically correct.
* For \(N=K=\lfloor a/256\rfloor\), \(D/a\to14/256\), and the strict cost rate is less than \(-9/64\).

## Finite arithmetic certificate

The standard-library [checker](../output/verify-two-variable-moment.py) writes [two-variable-moment-certificate.json](../output/two-variable-moment-certificate.json). Its six groups of exact Fraction comparisons verify the two shell square-root bounds, shaped-cutoff separation, source action upper bound, joint phase margin, finite exponential-series inequalities and the final rational rate. The record was generated successfully, and the source text passed a control-byte and diff check.

Run from the repository root:

```sh
uv run --no-project python -B research/modular-bootstrap-kappa-bound/output/verify-two-variable-moment.py
```

These finite comparisons do not establish modular closure, the positive determinant theorem, the actual vacuum estimate or functional-analytic existence. Those are analytical premises or proofs reviewed separately above. The inherited inequality \(\pi>157/50\) is named explicitly in the certificate.

## Scope

The verified conclusion is exact moment matching plus relative reserve control for the specified growing-start rectangular family. The earlier thermal family beginning at order 32 is not included. The result does not establish the true threshold equation, a full Schur-energy upper bound, completeness of the small-eigenvalue span, or a final positive integer spectrum.

The independent verdict is PASS within this scope.
