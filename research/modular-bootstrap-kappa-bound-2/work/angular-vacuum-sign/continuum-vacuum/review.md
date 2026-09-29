# Independent review of the continuum seed family

Date: 2026-09-29. Reviewer: `upper_bound_audit/cold_pair/raw_review`. Read the full [continuum report](REPORT.md), [periodic heat-seed proof](heat-seed.md), and their underlying [Fourier functional convention](../../nonlocal-angular-dual/literature/fourier-cone.md). The unit's entry and exact spectral assumptions had been reread for this stage.

**Verdict: pass.** The finite positive periodic-seed obstruction, the Poisson moving-spin obstruction, and the swappable heat-seed obstruction are established with the stated scope. In particular, the heat family really has an exact absolutely swappable modular-functional identity and strictly positive vacuum when `sigma t > 4 pi A`; its failure is negative action at an allowed spin growing with energy. No sign, normalization, alias-cancellation, or limit-quantifier gap was found.

## Continuum identity

The four vacuum evaluations factor into the two hyperbolic-cosine differences with the displayed Fourier convention. Separate evenness in each momentum is sufficient; symmetry under exchanging the momenta is unnecessary. The cosine replacement below `A = 1` preserves strict positivity away from zero. Gaussian decay justifies complex-momentum Fourier evaluation for the stated Gaussian-measure class.

The change of variables `p^2 = E + J`, `q^2 = E - J` has absolute Jacobian `1/(2 sqrt(E^2 - J^2))` in one quadrant, hence the stated factor two over all four quadrants. The expansion `W_A(p) = 4 pi^2 p^2 + O(p^4)` cancels the apparent boundary divergence. The resulting density is a continuous-spin density; no integer-spin summation is implied by this transformation.

A nonnegative nonzero periodic seed vanishing at integer spin has zero seed action at all four vacuum labels. Its transformed vacuum is the strictly positive continuum integral. This sign agrees with the convention `f = Fourier(g) - g` and the exact sum rule `V_A[f] + sum d_alpha f_alpha = 0`.

## Finite harmonic and alias check

Fourier transforming a harmonic replaces the temperatures by the reciprocals of `t - i n` and `t + i n`. This gives the rates and phases in equations (9)–(10), including the minus sign on the sine coefficient.

The smallest nonconstant decay rate is strictly slower than every constant harmonic. At a fixed rate, the frequency determines both temperature and harmonic number uniquely. Since all positive frequencies are strictly between zero and one, integer-spin aliasing is possible only between complementary frequencies. If one is at least one half, its harmonic number must be one; the fixed-rate identity then forces its partner to have harmonic number one at reciprocal temperature. The frequency one half itself can occur only at harmonic one and temperature one.

A first harmonic at the globally slowest rate precludes every higher harmonic at that temperature. Nonnegativity and a zero at the origin then force its seed to be a positive multiple of `1 - cos(2 pi J)`. Thus all potentially aliased cosine coefficients have the same strictly negative sign, and the exceptional sine sequence at frequency one half has zero coefficient. They cannot cancel. The other frequencies are independent exponential sequences.

The leading integer-spin sequence is therefore nonzero and has zero Cesàro mean. Its positive mean square rules out nonnegativity at every integer. The selected negative fixed spin remains an allowed strict-purity label at all sufficiently large real energies. This proves the finite-family theorem, including moving finite degrees, temperatures, and numbers of terms at each fixed central charge.

The fractional-frequency example was also checked. Its phase alignment reduces the physical action to the displayed reciprocal radial kernel. The four vacuum labels have integer spin, so the same reduction applies there; monotonicity of the radial vacuum gives the claimed unfavorable sign. It is correctly presented as a different sign-changing seed, outside the positive periodic-seed theorem.

## Poisson saddle

Multiplying the Poisson series by the squared null factor gives exactly the three coefficient formulas in equation (21). In particular, every coefficient from harmonic two onward equals the stated positive geometric tail, including the boundary harmonic two.

With `N = (4 pi t E/sigma)^(1/3)`, the exponent has the expansion

\[
\sigma n+\frac{2\pi tE}{t^2+n^2}
=\frac32\sigma N+\frac32\sigma u^2+o(1),
\qquad n=N+u\sqrt N.
\]

The denominator contributes `N^(-1)`, and the number of lattice points per unit `u` contributes `sqrt(N)`. These give exactly the reported prefactor `sqrt(2 pi/(3 sigma N))`. The fixed `t` correction in the denominator is lower order and introduces no missing constant exponential factor.

The positive harmonic mass concentrates at `n/N = 1`. Its cosine tends to one at fixed spin and to minus one for a nearest integer to `N/2`. The omitted finite harmonics decay exponentially in energy and cannot alter either sign. The noncompact Poisson representation is correctly distinguished from a proved universally swappable functional: its favorable vacuum value alone supplies no spectral interchange theorem. The supplied nonmodular counting example is used only to demonstrate that Boltzmann convergence does not imply the needed slower-decay bound.

## Heat seed and absolute interchange

Gaussian periodization proves strict positivity of the theta factor, and multiplication by the squared null factor gives equation (2) of the heat note, including its special constant coefficient. Dividing by the eventual leading term `exp(-sigma (n - 2)^2)/2` bounds the two negative corrections by `8 exp(-sigma (2n - 3))`; this proves the stated eventual positivity.

The diagonal modular bound follows directly from ordinary-S crossing, the positivity of the original vacuum, and `P_Z(1/s) <= P_Z(1)`. Combining it with the harmonic coefficient bound leaves a polynomial factor times

\[
\exp\left[-\left(\sigma-\frac{4\pi A}{t}\right)n^2+4\sigma n\right].
\]

This is summable under the strict stated condition. The finitely many remaining harmonics, direct terms, and vacuum evaluations have the separate absolute bounds indicated in the proof. Hence the argument justifies the entire modular sum rule, rather than merely ordinary Fourier integration. No estimate uniform across different candidate spectra is required.

The vacuum integral is strictly positive because the real seed is nonnegative, nonzero on an open set away from the axes, and Gaussian-dominated. Its positivity is not conditional on an unproved spectral swapping claim; the latter has been established separately under the sufficient parameter inequality.

## Heat concentration and scope

For the heat family, the scaled harmonic rate is `-sigma N^2 (v^2 + v^(-2)) + O(N)`, with `N = (2 pi t E/sigma)^(1/4)`. It has a unique maximum at `v = 1`. A nearest integer harmonic supplies the stated lower bound, while every region separated from `v = 1` loses a fixed amount at order `N^2`. The coefficient's finite shift by two changes lower-order terms, not this concentration.

The proof appropriately avoids approximating a lattice sum by a continuum integral at fixed saddle width. Only concentration of `n/N` is required. That concentration makes the phase tend to zero at fixed spin and to π at a nearest integer to `N/2`. Thus the ratios to the positive tail tend to one and minus one respectively, without any assumption on the fractional part of `N`.

The moving spin satisfies `J/E -> 0`, so the negative labels remain strictly inside the pure cone and exceed every finite gap. All parameter limits are taken after fixing the candidate at its chosen central charge. The result therefore applies to central-charge-dependent parameters without claiming an unnecessary parameter-uniform energy threshold.

## Verification

The [verifier](verify.py) was read in full and replayed with

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/continuum-vacuum/verify.py
```

The command exited zero and reported `PASS` at 80 decimal digits. It checked the Poisson coefficients, complex Gaussian continuum normalization, positive sine-square vacuum, and nine diagnostic parameter-energy points in each infinite family. Every diagnostic had positive scalar action and negative moving-spin action, with a bound on the omitted harmonic sum. The heat parameter sets each satisfy the strict swapping inequality. The geometric and Gaussian remainder bounds in the script were checked against their coefficient envelopes.

These are numerical normalization and sign diagnostics, not a substitute for the all-energy asymptotic proofs. The analytic arguments establish the stated global obstructions. No outstanding issue remains within the reviewed families, and none of these results supplies a new κ bound or constructs a modular spectrum.
