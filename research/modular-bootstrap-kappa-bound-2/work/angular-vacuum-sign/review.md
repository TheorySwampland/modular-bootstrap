# Independent review of the moving Gaussian filter

Date: 2026-09-29. Reviewer: `upper_bound_audit/cold_pair/raw_review`. Re-read the unit's `ENTRY.md` and [precise problem](../../input/problem.md), then read the complete [moving-filter report](moving-filter/REPORT.md) and [continuous-density derivation](moving-filter/density.md).

**Analytic verdict: pass.** The negative transformed-vacuum action is exact and has the stated normalization. The natural noncompact Gaussian realization has the stated sharp absolute spectral-swapping threshold and an unavoidable negative spin-one primary tail. The distinction between a well-defined vacuum action and a valid complete spectral functional is correctly maintained. No new κ bound follows.

## Density and normalization

The elementary inverse Laplace formula supplies one factor of `1/sqrt(pi)` per coordinate. These cancel the factor π in the modular prefactor. The ordinary-S term uses the Laplace parameter `4 pi^2 A`, giving the `cosh(4 pi sqrt(A x))` difference; the cusp term uses `pi^2 A`, giving the `cosh(2 pi sqrt(A x))` sum. The parity factor one half remains in the cusp density. This proves the two densities with the exact constants displayed in equations (3)–(5) of the density note.

Their small-coordinate expansions give

\[
W_A(x,y)=\frac{-2+O_A(x+y)}{\sqrt{xy}}.
\]

The change from `(x, y)` to total shifted energy and continuous spin has Jacobian one half. After setting `x = y + |J|`, this Jacobian is canceled by `dE = 2 dy`, producing the conditional integrals in equation (9) without any extra factor.

The ordinary-S conditional density is an autocorrelation of an `L^2` function and is bounded by its finite value at zero. The constant part of the cusp density is exactly twice the integral representation of `K_0(t |J|)`. The remaining numerator vanishes linearly at the coordinate origin; its integral has a finite limit as `J` tends to zero. Thus the conditional signed density has the claimed logarithmic coefficient:

\[
W_{A,t}(J)=2\log|J|+O_{A,t}(1).
\]

This singularity is locally integrable, despite its negative infinite value at the single point `J = 0`. There is no discrete mass on a coordinate axis.

## Negative vacuum action

The continuous density has an absolutely integrable Laplace-weighted positive and negative decomposition at fixed positive temperature. The bounded multiplier therefore defines an exact vacuum action, with valid interchange inside this density representation.

Substitution `J = epsilon z` gives the leading term `2 sqrt(pi) epsilon log(epsilon)`. With `s = epsilon^(-2)`, this is precisely

\[
K_s(A,t)=-\frac{\sqrt\pi\log s}{\sqrt s}
+O_{A,t}(s^{-1/2}).
\]

The global remainder argument is sufficient: the cusp correction splits into bounded cross-correlations and an `L^2` autocorrelation, while the residual logarithm is Gaussian-integrable. This limit holds at fixed `A` and `t`; it is not asserted uniformly when these parameters also move.

The explicit finite-parameter negativity criterion was checked separately. The multiplier integral, its lower bound on `|J| <= epsilon`, and the elementary lower bound on `K_0` give exactly the coefficient `9/(4 exp(2))` in equation (18). Differentiating the hyperbolic cosine with respect to its parameter gives the stated bound on `D_A`. Completing the square in the exponent then gives

\[
M_{A,t}\le\frac{64\pi^4}{t^2}e^{16\pi^2A/t}.
\]

The explicit minimum defining epsilon satisfies the strict logarithmic condition in both branches. Hence negativity is available separately for every real `A >= 1` and positive `t`, without relying on a central-charge subsequence or an unproved uniform asymptotic.

The added fixed-temperature large-`A` asymptotic (22) for `M_(A,t)` was also checked. With `y = z^2`, the Gaussian saddle is centered at `2 pi sqrt(A)/t`; the ratio of the two growing hyperbolic-cosine exponentials tends to `exp(-4 pi^2/t)`. Combining their squared factor one quarter with `dy/y = 2 dz/z` gives exactly `sqrt(t)/(4 sqrt(2 pi A))` times the squared descendant factor and `exp(8 pi^2 A/t)`. The stated domain split justifies the limit and suppresses the apparent zero-coordinate singularity. This asymptotic is correctly restricted to fixed positive temperature.

## Angular implementation and swapping

Applying `(partial_theta^2 + 1)^2` to the normalized Gaussian gives the quartic expression in equation (4), including every power of `s`. Fourier transformation gives exactly `(J^2 - 1)^2 exp(-s J^2)`. The angular density is integrable and is positive at sufficiently large absolute angle.

For an individual primary, the crossed angular integral converges absolutely at every positive `s`, `t`, and kernel parameter `q`. The vacuum angular integral also equals the continuous-density action: the absolute double integral is bounded by the angular density's `L^1` norm times the finite positive vacuum-density integrals at `(t, t)`.

This argument does not cover the complete discrete primary sum. Assuming a target spectrum exists, exact diagonal ordinary-S crossing and purity give

\[
P(v,v)\sim\frac{2\pi}{v}e^{8\pi^2A/v}.
\]

The crossed primary sum at inverse temperature `4 pi^2/v` stays bounded, including possible zero shifted-energy states; its vacuum contribution dominates. Thus this is an asymptotic ratio, not an assumed Cardy density estimate.

At large angular magnitude, the absolute spectral-integral integrand for kernel parameter `q` is a positive constant times

\[
|\theta|^5\exp\left[
\left(\frac{8\pi^2A}{qt}-\frac1{4s}\right)\theta^2
\right](1+o(1)).
\]

The fifth power follows from the Gaussian filter's quartic factor, the modular prefactor's inverse first power, and the high-temperature partition prefactor's second power. It proves convergence exactly for `s < qt/(32 pi^2 A)` and divergence at equality as well as above. The cusp parameter `q = pi^2` therefore imposes `s < t/(32 A)`; the ordinary-S parameter is four times larger.

The report correctly limits this to absolute spectral interchange for the specified representation. Its large-`s` negative-vacuum limit eventually leaves that domain at fixed `A` and `t`. Neither the location of the first vacuum sign change nor exclusion of a conditional summation prescription is inferred.

The added statement about the combined crossed remainder is also correct. Its absolute spectral sum lies between the two expressions obtained by adding or subtracting `P(4v, 4v)` from one half of `P(v, v)`, multiplied by the same modular prefactor. The ratio `P(4v, 4v)/P(v, v)` tends to zero. Thus combining the two primarywise crossed contributions does not extend the absolute-swapping domain.

## Vacuum sign in the bounded-temperature window

The subsequently added theorem (11a)–(11d) also passes independent review. It states positivity only when `A >= 4`, `0 < t <= pi/2`, and `0 < s <= t/(32A)`; this bounded-temperature hypothesis is essential to the proved scope.

The rectangle in `(x, J)` has unit Jacobian to `(x, y)`, satisfies `y >= x_0`, and has `x + y <= 2x_0 + 6`. The two hyperbolic-cosine arguments differ by at least `2 pi^2/t >= 4 pi`, giving the claimed lower bound on each ordinary-S density factor. Combining the density exponent with the Laplace weight yields `exp(6R)`, exactly as in (11b). The lower multiplier bound is conservative but valid throughout the stated window.

For the cusp upper bound, separate fourth and second moment maxima give the constant `4240 = 4096 + 128 + 16`, using `t < 2`. Evaluating the unfiltered cusp density at half temperature gives at most `4 pi exp(4R)/t`, proving (11c).

Substituting `t = pi^2 A/R`, using `R + 4t <= 2R`, and minimizing `exp(2R)/R^7` over `R >= 2 pi A` gives the displayed ratio lower bound. The replacement by the stated rational constants is conservative. Its value at `A = 4` exceeds one by exact integer arithmetic and it increases thereafter. Hence the filtered vacuum is strictly positive throughout this closed parameter window, including its endpoint where absolute spectral interchange itself already diverges.

This result does not assert positivity inside every admissible window at arbitrarily large temperatures. In particular, it must not be extrapolated to a temperature growing proportionally to central charge.

## Fixed-spin tail

At any fixed integer spin, both the quartic density and the phase cosine are positive outside a fixed compact angular interval. Possible negative contributions from the compact interval decay exponentially in energy. The positive large-angle saddle lies at angle of order `E^(1/4)` and has logarithmic rate

\[
\log I_{q,s}(E,J)\sim-\sqrt{qtE/s}.
\]

An independent change of variable `v = t^2 + theta^2` reproduces the more precise prefactor in equation (13):

\[
I_{q,s}(E,J)\sim
\frac{\pi(qtE)^{3/4}}{4\sqrt2\,s^{13/4}}
\exp\left(\frac{t^2}{4s}-\sqrt{\frac{qtE}{s}}\right).
\]

The leading integral after this change of variable is proportional to the order-two modified Bessel integral; all omitted prefactor and fixed-spin phase terms are relatively lower order. This independently checks the power of `s`, the power of energy, the factor `4 sqrt(2)`, and the constant exponent shift.

At spin one the physical coefficient is exactly zero, while both crossed integrals are eventually positive. Their coefficients in the complete kernel are both negative. Thus the complete coefficient is negative at every sufficiently large real energy on a strict-purity spin-one ray, above any finite proposed gap. Choosing any finite `s(A)` separately at each central charge does not avoid this tail. A finite correction decaying exponentially at that fixed spin is asymptotically too small to cancel it.

## Scope and verification

This review covers only the moving Gaussian report and its density derivation. The separate moving-endpoint result and continuum periodic-seed report are outside this review. The fixed-parameter limits, absolute-swapping hypothesis, continuous-versus-integer spin distinction, and absence of a new κ bound are all stated with the appropriate scope.

The focused [verifier](moving-filter/verify.py) was read and independently replayed. Its first version tested positivity of both crossed integrals at energies 100 and 1000, outside the eventual positive regime for its chosen ordinary-S parameters; that assertion failed. Direct diagnostic evaluation confirmed the sign at those points and positive values at energies ten thousand, one million, and one hundred million. The author corrected the sample range without changing the theorem, which claims eventual positivity rather than a threshold of 100.

The final command `uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/moving-filter/verify.py` then exited zero and reported `PASS`, including the exact rational comparison for the bounded-temperature vacuum theorem. Its [saved output](moving-filter/verification.json) records the same checks. The ordinary-S asymptotic ratios at the corrected energies are approximately `0.44244`, `0.93851`, and `0.99379`; the cusp ratios also approach one. The inverse-Laplace normalizations and logarithmic singularity checks passed. These computations supplement the analytic proof and do not supply its global quantifiers.

No outstanding issue remains within this review's stated scope.
