# Infinite modular measure investigation

Date: 2026-09-29. This route examines infinite Fourier measures and analytic interpolation as direct constructions for [the exact all-real-a spectrum problem](../../input/problem.md). It establishes a concrete interpolation identity and two scoped obstructions. It produces no new admissible spectrum, κ interval, or endpoint result.

## Vacuum interpolation

The [interpolation proof](vacuum-interpolation.md) extends the Radchenko–Viazovska generating identity to imaginary vacuum momenta. For every real a it constructs real coefficients with absolute Gaussian convergence at every positive temperature and proves

\[
(1+\epsilon R)C_a^\epsilon=(1+\epsilon R)u_a,
\quad u_a(z)=e^{-\pi iaz}(1-e^{2\pi iz}),
\quad (Rf)(z)=(-iz)^{-1/2}f(-1/z).
\]

Thus non-tempered vacuum growth does not invalidate analytic interpolation. The two-variable construction has an explicit mixed partial-S residual.

The same note proves that no pure, absolutely convergent signed completion of the prescribed vacuum can have either chiral projection contained in finitely many lattice cosets, even with finitely many exceptions. The complex lightcone limit is the function

\[
K_a(s)=s^{-1/2}\bigl(e^{\pi a/s}-e^{\pi(a-2)/s}\bigr).
\]

A finite-coset support supplies a translation annihilator for this function, contradicting its strictly positive continuous inverse Laplace density. This excludes the fixed interpolation grid before positivity, integer multiplicity, or T invariance enters. It sharpens the existing positive arithmetic obstruction to signed coefficients; it does not exclude arbitrary correlated support.

The [independent interpolation review](vacuum-interpolation-review.md) checks complex continuation, convergence, the residual, and the signed obstruction.

## Integer Fourier measure

The [integer-mass proof](integer-quasicrystal.md) shows that a positive unit-count Lorentz-Fourier eigenmeasure is a self-dual lattice. Adding integral spin makes it a circle lattice with first positive energy at most 1/2 and a compulsory origin atom.

For the explicit nonperiodic Kurasov–Sarnak quasicrystal, Fourier symmetrization instead has masses \((-1)^n2\ell_2/3^n\) along an infinite arithmetic sequence outside the original support. No global scaling makes all masses integers. The [independent review](integer-quasicrystal-review.md) checks the rigidity proof and Fourier normalization.

These restrictions concern homogeneous tempered measures or fixed interpolation grids. The target remains an affine problem with a vacuum source, unbounded positive integer multiplicities, and unrestricted correlated chiral support. A successful infinite construction must accommodate those features while achieving the exact proportional gap for every sufficiently large real a. The present results do not supply that construction.
