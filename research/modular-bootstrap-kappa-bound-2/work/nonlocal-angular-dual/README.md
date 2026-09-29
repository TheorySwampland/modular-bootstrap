# Nonlocal angular functional

Date: 2026-09-29. This investigation supplies an explicit nonpolynomial angular functional whose complete primary coefficient is uniformly positive at high shifted energy, escaping both the fixed-spin and high-spin sign obstructions in [the earlier finite polynomial analysis](../angular-dual/README.md). Its vacuum contribution is positive at large central charge. It therefore gives a verified representation and a new design mechanism, but no improved upper bound on κ and no nonexistence theorem for the target spectra.

The full target remains [the problem](../../input/problem.md): integer spin, positive integer multiplicity, boundary-inclusive purity, exact gap, full modular invariance, and every sufficiently large real central charge.

## Positive primary coefficient

Write \(A=(c-1)/24\), \(a=2A\), \(x=h-A\), \(y=\bar h-A\), \(E=x+y\), and \(J=x-y\). The [compact angular construction](filter/REPORT.md) uses

\[
p(J)=\left(\cos\frac{\pi J}{8}-\cos\frac\pi8\right)^2
\left(\frac{\sin(\pi J/8)}{\pi J/8}\right)^2.
\]

This is nonnegative on all real spins and vanishes at \(J=\pm1\). It is realized by a signed triangle-spline density on a compact contour at \(u=v=\pi/2\). Compactness gives absolute spectral swapping for every target partition function. The complete coefficient, after both crossed primary sums are moved to the same side, satisfies the exact uniform estimate

\[
\boxed{\mathcal A(E,J)\ge
p(J)\mathbf1_{J\text{ odd}}e^{-\pi E/2}
+\frac{e^{-\pi E}}{2000E^2}>0,
\quad E\ge160,\quad J\in\mathbb Z,\quad |J|\le E.}
\]

The key is the contour endpoint. Its crossed cusp phase is exactly \(\pi J\), canceling the parity factor for every integer spin, and its first angular phase derivative vanishes. The endpoint contribution is consequently positive uniformly from scalar states through \(|J|=E\). This is a global analytic estimate, not positivity inferred from a finite scan.

The simpler [five-angle implementation](filter/finite-angle.md) uses the periodic multiplier \(p_5(J)=(\cos(\pi J/4)-1/\sqrt2)^2\). It satisfies the stronger exact bound

\[
\boxed{\mathcal A_5(E,J)>
p_5(J)\mathbf1_{J\text{ odd}}e^{-\pi E/2}
+\tfrac14e^{-\pi E}>0,
\quad E\ge2,\quad J\in\mathbb Z.}
\]

The estimate in fact needs no relation between \(E\) and \(|J|\), so it covers the full pure domain. This shows that the new mechanism is the angular realization of the filter; an infinite number of evaluations is not itself essential. These angular evaluations are outside the previously excluded finite real-temperature polynomial families. Both implementations passed the same [independent analytic review](filter/review.md).

The complete vacuum is retained, including both null-descendant subtractions. For the continuous triangle-spline filter,

\[
K(A)\sim
\left(\tfrac12+\cos^2\tfrac\pi8-\cos\tfrac\pi8\right)
(1-e^{-8\pi})^2 A^{-1/2}e^{16\pi A}>0.
\]

The identity is \(\sum_\alpha d_\alpha\mathcal A(E_\alpha,J_\alpha)=K(A)\), so these two positive signs are consistent. Negating the functional reverses both signs and supplies no exclusion. A useful gap certificate still needs a negative complete-vacuum value while preserving nonnegative primary coefficients.

## Other representation

The [signed temperature integral](integral/REPORT.md) gives a convergent diagonal Laplace formulation, its exact four-term vacuum value, and necessary scalar/spin-one dilation inequalities. It also gives a two-variable signed-density formulation. These formulas retain the relation between the direct and crossed kernels rather than treating them as independent functions.

For diagonal weights with sufficient absolute convergence, unbounded support, and an eventual fixed nonzero sign, the complete filtered coefficient has negative allowed labels above every finite gap. An escaping signed diagonal weight must therefore have positive and negative tails arbitrarily far out, or use a separately justified convergence regime. The [Bessel example and review](integral/bessel/REPORT.md) verify a concrete noncompact integral and the stronger general obstruction. Requiring the two inverse-Laplace parity densities separately to be nonnegative also forces the zero functional; this stronger condition must not be confused with positivity of their Laplace transforms only on allowed primary labels.

The [Fourier certificate](literature/fourier-cone.md) derives an entire, Fourier-odd Gaussian-superposition class in two real chiral momenta. It proves absolute spectral swapping and gives the correct four complex vacuum evaluations for Virasoro characters. A new candidate would need global positivity on the integer-spin hyperbolas and the appropriate vacuum sign; those properties do not follow from Fourier oddness alone.

## Literature result

The targeted [primary-literature audit](literature/README.md) found no established theorem that improves \(\kappa_*\le0.402044\) for the full target class. Enhanced-current-algebra bounds, numerical large-charge extrapolations, high-energy averaging theorems, and small-charge integrality searches do not supply the required universal conclusion. This is a scoped audit, not an assertion that no other theorem exists.

The [Gliozzi source audit](literature/gliozzi-review.md) preserves a valid finite-support alternating-moment lemma but identifies missing uniform derivative-order control in its claimed universal application, plus an uncontrolled squared-spin term in the preceding argument. It does not prove the claimed conclusion false or construct a modular counterexample.

## Scope and review

The compact positive-kernel proof, its complete-vacuum asymptotic, the signed-integral reduction, and the Fourier representation have independent reviews alongside their reports. Reproducible checks supplement the analytic arguments; global signs are not inferred from sampled energies or spins. Primary HTML snapshots retain their original bytes and recorded hashes. The local attributes file disables whitespace diagnostics only for those archived HTML paths.

The three replay commands, all independently run with exit zero, are:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/nonlocal-angular-dual/filter/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/nonlocal-angular-dual/integral/bessel/verify.py
uv run research/modular-bootstrap-kappa-bound-2/work/nonlocal-angular-dual/literature/verify_fourier.py
```

The secondary [heat-filter obstruction note](filter/heat-obstruction.md) is explicitly marked as not independently reviewed and is not used to establish either positive-kernel theorem.

The [fixed finite angular observation theorem](../finite-sample-asymptotic/REPORT.md) separately shows that one fixed finite set of crossing values cannot asymptotically exclude any fixed \(0<\kappa\le1\), even with charge-dependent algebraic coefficients and integrality. This is consistent with the five-angle filter's positive vacuum. That theorem concerns finite candidate spectra satisfying the selected observations, not full modular spectra; it does not close moving observations, derivative tests, or nonlocal functionals.

The remaining substantive problem is now the vacuum sign together with global primary positivity. The compact construction demonstrates that the earlier radial-tail defect is not an obstruction to every nonpolynomial angular realization. No κ bound, endpoint claim, or canonical result is changed here.
