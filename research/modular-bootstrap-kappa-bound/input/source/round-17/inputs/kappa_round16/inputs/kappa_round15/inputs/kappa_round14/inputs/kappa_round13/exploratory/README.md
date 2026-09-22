# Scalar-only exploratory matrix diagnostic

Run `python scalar_probe.py` with NumPy, SciPy and mpmath installed.
This is not part of the standard-library certificate.

The arithmetic central term vanishes for scalar input/output. The denominator
tail is expanded using zeta(2k)/zeta(2k+1) minus its finite totient sum. The
matrix and eigenvalues are computed in double precision. Neither the
quadrature remainder nor floating-point eigensolver error is certified.
At roundoff-scale eigenvalues the printed values are especially inconclusive.
No full-spin coercivity theorem or improved repair exponent is inferred.
