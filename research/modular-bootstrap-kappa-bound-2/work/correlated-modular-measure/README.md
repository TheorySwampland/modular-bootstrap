# Correlated modular measure investigation

Date: 2026-09-29. This investigation tested exact two-variable Fourier and automorphic constructions for the [positive integer pure spectrum problem](../../input/problem.md), allowing an infinite indefinite chiral pairing. No admissible family, larger κ interval, or endpoint result was obtained. Three concrete mechanisms were analyzed; each has an explicit mathematical conclusion rather than an inferred general impossibility.

## Hyperbola interpolation

The [hyperbola note](hyperbola.md) constructs two distinct positive unit-primary spectra at any fixed nonzero integer spin with identical Fourier samples on an entire square lattice. Both energies can be arbitrarily high. The equality survives all independent momentum sign reflections and holds even at the sampling density where the classical hyperbola theorem determines finite absolutely continuous shell measures.

An explicit hyperbolic Fourier interpolation kernel was checked against its primary source. Its continuous-density and sample-decay assumptions exclude these atomic ambiguities and the exponentially growing samples of the actual imaginary vacuum. The [independent review](hyperbola-review.md) verifies both the formula and this scope. A different sampling set or a different function space remains possible.

## Imaginary vacuum

The [vacuum recurrence note](vacuum-recurrence.md) tests complex-zero quasicrystals that can place nodes off the real momentum plane. A horizontally almost-periodic signed aggregate cannot have real support together with a finite nonempty off-real part. A genuinely correlated almost-periodic entire map likewise repeats any simple nonreal common zero at unbounded real translations. These results prevent that mechanism from isolating the prescribed imaginary vacuum.

Finite zero surgery has a separate exact obstruction: every nonzero finite complex evaluation divisor transforms into a nonzero smooth density. For the actual vacuum this density is

\[
\prod_{s\in\{\xi_L,\xi_R\}}
\left[\cosh(2\pi\sqrt a\,s)-\cosh(2\pi\sqrt{a-2}\,s)\right],
\qquad a>2.
\]

It cannot be added to a pure-point Fourier pair while preserving a pure-point transform. The [independent review](recurrence-review.md) checks the signed aggregate, common-zero, and finite-divisor arguments. Infinite rearrangements of real atoms and non-almost-periodic analytic functionals remain outside these statements.

## Distributional automorphic completion

The [automorphic note](automorphic.md) gives an exact modular kernel beyond finite circle combinations. If \(F_R\) denotes the invariant circle function and \(\sigma\) is any even tempered distribution, then

\[
\mathcal A_\sigma(\tau)
=\frac12\left\langle\sigma(u),
F_{e^{u/2}}(\tau)-2\cosh(u/2)\right\rangle
\]

is well-defined because the subtracted kernel is Schwartz in rapidity \(u\). It need not arise from an absolutely convergent sum of unsubtracted circle functions. Its spin-one inverse is \((\cosh)_*\sigma\), which determines \(\sigma\) uniquely and forces all other nonzero-spin sectors through explicit divisor pushforwards.

Finite atomic spin-one data, together with an atomic scalar sector, return a finite circle combination. The infinite distribution class has a further constraint: a nonzero one-sign spin-one measure forces at least square-root growth of the completed function on the imaginary axis, with that sign. Therefore a nonzero homogeneous positive-gap spectrum in this class needs both signs already in spin one, even when all other sectors may be signed.

The kernel has only moderate cusp growth, so it cannot supply the exponentially growing polar vacuum without a separate subtraction. Any conclusion about an affine remainder requires checking the assumptions on that remainder. Unrestricted cusp contributions are outside the divisor relation. The [independent automorphic review](automorphic-review.md) records the final verification.

## Remaining construction requirement

The [chiral signature theorem](../chiral-signature/REPORT.md) still requires infinitely many positive and negative channels. These notes add restrictions on specific ways of realizing them: lattice-cross samples do not determine atomic shell data; almost-periodic complex zero sets do not isolate the vacuum; and a broad singular Eisenstein kernel fixes spinning data through circle arithmetic rather than permitting independent shell choices.

A successful construction must still produce a correlated real atomic tail with positive integer physical coefficients, integer spin, local finiteness, convergence at every positive temperature, and full S,T invariance together with the exact vacuum. It must attain \(E_1=\kappa a\) at every sufficiently large real \(a\) for each κ in the claimed interval. None of the results here supplies that family, decides the optimal interval endpoint, or decides attainability at the endpoint.
