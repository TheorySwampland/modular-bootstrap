# Independent heat-seed and alias review

Date: 2026-09-29. Reviewer: `upper_bound_audit/heat_filter`. This supplemental review independently checked the complete [periodic heat note](heat-seed.md), the [continuum report](REPORT.md), and the [verifier](verify.py). It is separate from the other review in this directory.

**Verdict: pass.** The periodic heat seed has strict positive vacuum and justified absolute modular swapping under the stated sufficient condition, yet its complete physical action has a negative tail at an allowed moving integer spin. The finite-mixture alias theorem and the Poisson moving-spin asymptotic also pass. No new gap certificate or modular spectrum is established.

## Heat seed

The periodized Gaussian formula has the correct normalization: its integer Fourier coefficients are exactly `exp(-sigma n^2)`. It is positive on the real spin axis. Multiplying by `(1 - cos(2 pi J))^2` makes a nonnegative, nonzero seed vanishing at every integer spin, including the four complex-momentum vacuum labels, whose spin differences remain `0, +1, -1`.

Expanding the trigonometric square as `3/2 - 2 cos(theta) + cos(2 theta)/2` gives precisely the displayed constant and cosine coefficients. For positive harmonic index, the coefficient is twice the corresponding complex Fourier coefficient. Its dominant shifted Gaussian is `exp(-sigma (n - 2)^2)/2`. The proposed sufficient index for eventual positivity follows by bounding the two negative shifted terms after division by this dominant term.

The complex Gaussian Fourier transform gives the rates `t/(t^2 + n^2)` and phases `n/(t^2 + n^2)` in the note. On integer spin the direct seed vanishes, so this transformed sum is indeed the physical coefficient of the Fourier-odd functional.

The absolute modular-swapping constant is correct. With the note's normalization `P_Z(s) = sum d exp(-2 pi s E)`, diagonal crossing has prefactor `1/s` and vacuum growth `exp(4 pi A/s)`. Substituting `s_n = t/(t^2 + n^2)` gives a crossed absolute spectral sum growing at most as a polynomial times `exp(4 pi A n^2/t)`. The Gaussian harmonic coefficient contributes `exp(-sigma n^2 + 4 sigma n + O(1))`. Hence `sigma t > 4 pi A` is a sufficient condition for absolute convergence of all required sums. The finitely many harmonics with `s_n > 1` cause no issue. The report correctly avoids claiming that this is the sharp threshold.

The vacuum identity follows by ordinary Gaussian domination against the positive continuous density. The seed is nonnegative and positive on an open set away from the axes, while the vacuum density is strictly positive there; the vacuum action is therefore strictly positive. This is the favorable sign for the convention `vacuum + sum primary action = 0`.

## Moving spin

For `N = (2 pi t E/sigma)^(1/4)`, the logarithm of the eventual positive harmonic weight at `n = Nv` has leading term

\[
-\sigma N^2(v^2+v^{-2}).
\]

Its unique maximal value occurs at `v = 1`. The linear correction from `(n - 2)^2` shifts the dominant harmonic by only a bounded amount, which does not affect `n/N -> 1`. Gaussian bounds on the high-index tail and the reciprocal-square suppression on the low-index side establish the stated concentration. A single lattice term near `N` supplies the required lower bound. The proof does not replace the lattice-scale saddle width by an unjustified continuum Gaussian integral.

At fixed integer spin, the transformed cosine tends to one on this concentrated region. At `J_E = round(N/2)`, its phase tends to π, so it tends to minus one. All finitely many omitted or negative harmonic coefficients have decay exponential in `E`, faster than the positive saddle sum, whose logarithm is of order `-sqrt(E)`. Boundedness of the cosine then proves both normalized limits. Since `J_E/E -> 0`, these negative labels lie in the strict pure cone and exceed every finite gap. The argument applies separately at each central charge even when the chosen parameters depend on it.

## Companion result

The finite-mixture alias proof is valid, including its noncancellation step. At a fixed decay rate, a frequency determines the harmonic and temperature uniquely. With all frequencies strictly between zero and one, the only possible distinct aliases on integer spin are complementary frequencies. Such an alias forces both harmonics to be first harmonics at reciprocal temperatures. Because a first harmonic attaining the minimum decay rate excludes higher harmonics at its temperature, nonnegativity and the zero at spin zero force that seed to be a positive multiple of `1 - cos(2 pi J)`. Both aliased cosine coefficients are therefore negative and cannot cancel. The special frequency one half has no surviving sine loophole for the same reason. The resulting nonzero integer trigonometric sequence has zero mean, so its positive mean square proves that it is negative somewhere.

The continuum vacuum normalization, including the four-quadrant Jacobian and the vanishing boundary density, also checks. The fractional-frequency example reduces exactly to reciprocal-temperature radial crossing and has the reported negative vacuum sign. For the Poisson seed, independent saddle expansion gives width proportional to `sqrt(N)` and coefficient `sqrt(2 pi/(3 sigma N)) exp(-3 sigma N/2)`. Choosing `J = round(N/2)` changes its leading cosine from plus one to minus one. The report properly separates this Fourier asymptotic from the unproved modular swapping of that slower-decaying family.

## Replay

The verifier was independently replayed successfully at 80 decimal digits: all coefficient and continuum-normalization checks passed, as did nine tail-controlled Poisson diagnostics and nine heat diagnostics in strictly swappable parameter sets. Its single output-file write was suppressed during this read-only replay, so the author's saved `verification.json` was preserved. Numerical diagnostics support the implementation; the global sign failures follow from the analytic arguments reviewed above.
