# Independent review of the compact positive-tail filter

Date: 2026-09-29. Reviewer: `upper_bound_audit/cold_pair/raw_review`. Reviewed the full [report](REPORT.md), checked its defining identity against the [parity calculation](../../angular-obstruction/parity/REPORT.md), and independently derived the endpoint mechanism and vacuum normalization before reading the completed proof.

**Analytic verdict: pass.** The stated compact filter has a strictly positive complete primary coefficient for every real shifted energy `E >= 160` and every integer spin with `|J| <= E`. The explicit lower bound is valid uniformly on this full domain. The vacuum is positive for sufficiently large central charge, with the reported leading constant, so the construction supplies no new κ bound by itself. No missing hypothesis, sign defect, or unsupported exchange was found.

## Representation check

* The normalized triangular density is the convolution of two uniform densities on `[-b, b]`; its Fourier transform is `sinc(b J)^2`. Expanding the square of `cos(b J) - cos(b)` produces exactly the shifted-triangle coefficients in equation (2). Hence equation (3) holds for every real spin, including the continuous value at zero.
* The multiplier is nonnegative and vanishes at spin `+1` and `-1`. Thus the original odd-spin sum is positive, and the two original vacuum-null terms are annihilated exactly. No parity symmetry of the spectrum is needed.
* On the specified compact contour, the two analytic square-root branches are conjugates and their product is positive. The complex modular identity is evaluated inside the product of right half-planes. Every crossed inverse temperature has real part at least `q/(2t) > 0`; the original and crossed primary sums therefore converge absolutely and uniformly. The density is integrable and the prefactor is bounded. Fubini gives the exact spectral identity, including its vacuum side.

## Uniform certificate check

The outer density is exactly `4 delta/pi^2` on `0 <= delta <= b`. The sum of absolute shift coefficients is `(1 + cos(b))^2 < 4`. Since each triangle has Lipschitz constant `16/pi^2`, the global bound `|f(t - delta)| <= 64 delta/pi^2` follows from `f(t) = 0`.

The cusp endpoint has decay rate π and phase π times the spin. Integer spin cancels the external parity sign exactly. The phase derivative vanishes at the endpoint, so its variation is quadratic in the inward distance. This is the reason the estimate remains uniform when the spin grows proportionally to energy.

For an independent check of equation (13), put `d = delta/t` in `[0, 1]`. The ratio `(alpha(t - delta) - pi)/delta` is

\[
\frac{2(2-d)}{2-2d+d^2}.
\]

Its lower bound by two follows from `d(1 - d) >= 0`; its upper bound by four follows from `2 - 3d + 2d^2 > 0`. The phase difference is exactly the quadratic expression displayed in the report. Thus both estimates hold over the entire integration half-interval, including the center, not merely near the endpoint.

For `E >= 160`, the block `delta <= 10/E` lies inside the positive outer density and has absolute phase error below one for every `|J| <= E`. Its cosine is at least one half. The inner sub-block `delta <= 1/E` gives the stated contribution `sqrt(2) exp(-4)/pi^2`, after factoring out `E^(-2) exp(-pi E)`. The unused part of the positive block may be omitted in a lower bound.

The remaining interval costs at most `672 exp(-20)/pi^2` in the same normalization. This constant follows exactly from integrating the global Lipschitz envelope against `exp(-2 E delta)`. The elementary inequalities in the report imply that the positive coefficient exceeds `1/810`, the error is below `1/10000`, and their difference exceeds `1/1000`.

The ordinary-S contribution obeys `|I_(4 rho)| <= 8 exp(-4 pi E)`. Its comparison with `exp(-pi E)/(2000 E^2)` is valid at energy 160 and thereafter by monotonicity of `E^2 exp(-3 pi E)`. Combining these bounds proves the boxed full-kernel inequality. Both boundary labels `|J| = E` and scalar labels are covered. No finite grid or fixed-spin approximation enters the argument.

As a separate independent calculation, endpoint rescaling gives the stronger leading normalization

\[
\frac{(-1)^J}{2}I_\rho(E,J)
\sim\frac{\sqrt2}{\pi^2}E^{-2}e^{-\pi E},
\]

uniformly over the same allowed spin interval. The global exponential envelope and the quadratic phase estimate justify the uniform dominated limit.

## Vacuum check

The ordinary-S vacuum has its unique maximal exponent at the center of the contour. There the density is positive and the null-descendant product is `(1 - exp(-8 pi))^2`. Expanding its exponent gives `16 pi A - (64/pi) A theta^2 + O(A theta^4)`. The density value, modular prefactor, and Gaussian integral combine to exactly

\[
\left(\tfrac12+\cos^2(\pi/8)-\cos(\pi/8)\right)
(1-e^{-8\pi})^2A^{-1/2}e^{16\pi A}.
\]

This agrees with equation (19). The piecewise-linear center behavior changes only lower-order terms. The second-cusp vacuum is of order `A^(-1/2) exp(4 pi A)` and cannot cancel this positive leading term. The claimed limitation is therefore correct: the functional removes the complete primary tail obstruction, but its vacuum sign does not give a contradiction.

## Verification status

The independent analytic audit was completed before the companion verifier was ready. Its first replay then exposed a structural-expression equality in a symbolic assertion: algebraically equal factored expressions were compared directly rather than by simplifying their difference. The author corrected that assertion; the identity and analytic bound themselves required no change.

The corrected final command `uv run research/modular-bootstrap-kappa-bound-2/work/nonlocal-angular-dual/filter/verify.py` was independently replayed and exited zero. Its output reported three exact symbolic identities, eight rational certificate checks, Fourier-transform samples, endpoint-normalization samples including maximal allowed spin, vacuum-normalization samples, and five-angle formula and positivity samples. The verifier was read to confirm this scope. The saved [verification output](verification.json) reports the same passed checks. No numerical scan is used to establish the global certificate.

## Five-angle extension

The complete [five-angle note](finite-angle.md) was independently read and checked. **Its analytic verdict is also pass.**

* Expanding the squared cosine multiplier gives precisely the five atomic weights. On odd integers it selects the claimed two residue classes with multiplier two and annihilates the other two. The original vacuum correction is therefore removed exactly, and the physical sum remains nonnegative.
* Substitution at the center, inner pair, and endpoint pair gives exactly equation (3), including the middle coefficient `-4 sqrt(2/5)` and the endpoint factor `sqrt(2)/2` times spin parity. The endpoint parity cancels the external cusp parity at every integer spin.
* The total variation is `3/2 + sqrt(2) < 3`; the modular prefactor is at most two. Thus the ordinary-S bound by `6 exp(-4 pi E)` is valid. The remaining cosine can be bounded in absolute value independently of spin, producing the bracket in equation (5).
* The elementary lower bound on that bracket is correct at energy two and improves thereafter. In particular, `exp(3) > 20` follows already by summing the exponential series through degree eight, and the other stated exponential estimates follow as indicated. The strict lower bound by `exp(-pi E)/4`, in addition to the physical direct term, therefore holds for every integer spin and every real energy at least two. It does not require a bounded-spin approximation.
* Spectral swapping now involves only five evaluations at strictly positive crossed real temperatures. The center atom has the uniquely largest vacuum exponent and yields exactly `2 (1 - exp(-8 pi))^2 exp(16 pi A)`. The remaining ordinary-S exponents and all second-cusp exponents are strictly smaller. Hence the stated positive-vacuum limitation is correct.

The finite-angle extension is a stronger explicit primary certificate than the triangular-density construction, while retaining the same unresolved vacuum-sign requirement for any future bounding combination.

This review covers the main report, the five-angle extension, and their companion verifier. It does not certify the separate secondary heat-obstruction note. No outstanding issue remains within the reviewed scope.
