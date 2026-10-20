"""Check the finite constants in source-energy.md; no operator bound is tested."""

from fractions import Fraction as F
from math import acosh, factorial, log, pi, sqrt

kappa, beta, s, z = F(3, 20), F(9, 25), F(1, 4), F(7, 20)
assert z > F(13, 22) ** 2  # Y < 12, hence rho < 24.
assert kappa < F(388, 1000) ** 2
assert sum(F(159, 50) ** n / factorial(n) for n in range(20)) > 24
margin = 4 * F(157, 50) * (F(1, 2) - F(388, 1000)) - F(159, 50) / 3
assert margin == F(2167, 6250)
assert kappa < F(2, 5) ** 2
assert F(1, 10**6) < 3  # pi > 3 implies q = 4*pi + 10^-6 < 5*pi.
assert kappa < F(2, 5) ** 2  # Below the fixed-q maximizer.
remainder_pi_factor = 2 * F(2, 5) + 5 * (beta - kappa / 2)
assert remainder_pi_factor == F(89, 40) < F(12, 5)
assert 5 * beta < F(12, 5)  # Both other rates are below q*beta.
print(f"Exact box margin > {margin}; omitted-source rate < {remainder_pi_factor}*pi.")

# These values are descriptive decimals, not interval certificates.
y = (sqrt(z) + sqrt(s)) / (sqrt(z) - sqrt(s))
rho = y + sqrt(y * y - 1)
print(f"rho = {rho:.12f}")
print(f"box margin = {4*pi*(sqrt(s)-sqrt(kappa))-log(rho)/3:.12f}")
q = 4*pi + 10**-6
print(f"remainder rate = {2*pi*sqrt(kappa)+q*(beta-kappa/2):.12f}")
print(f"atom rate = {q*sqrt(beta*(beta-kappa)):.12f}")
print(f"anchor rate = {q*beta:.12f}")
print(f"energy cap = {4*pi*sqrt(beta):.12f}")

# Exact enclosures and slope comparison in source-ellipse.md.
p_lo, p_hi = F(387, 1000), F(388, 1000)
assert p_lo**2 < kappa < p_hi**2
assert F(591, 1000)**2 < z < F(592, 1000)**2
c_lo, c_hi = F(1091, 2000), F(273, 500)
d_lo, d_hi = F(91, 2000), F(23, 500)
ae_lo, ae_hi = c_lo - p_hi, c_hi - p_lo
assert ae_lo == F(63, 400) and ae_hi == F(159, 1000)
u = beta - kappa
assert p_lo > ae_hi
assert 4 * ae_hi * p_hi < beta
assert ae_hi * beta < p_lo * u
assert ae_lo**2 - d_hi**2 > F(753, 5000)**2
assert F(458, 1000)**2 < u < F(459, 1000)**2
cosh_upper = sum(F(9, 4)**n / factorial(2*n) for n in range(5))
cosh_upper += F(9, 4)**5 / factorial(10) / (1 - F(3, 176))
assert cosh_upper < 3 < ae_lo / d_hi
lambda_upper = 4 * F(22, 7) * (F(1, 2)-p_lo) / F(3, 2)
slope_lower = 4 * F(157, 50) * F(3, 5) * p_lo * F(753, 5000) / F(459, 1000)
assert lambda_upper < slope_lower
assert p_lo + F(3, 5)*F(458, 1000) > F(3, 5)
print(f"Exact ellipse comparison: degree < {lambda_upper} < {slope_lower} < slope.")
c, d = (sqrt(s)+sqrt(z))/2, (sqrt(z)-sqrt(s))/2
g = acosh((c-sqrt(kappa))/d)
be = sqrt((c-sqrt(kappa))**2-d*d)
print(f"exact exponential degree ceiling = {4*pi*(sqrt(s)-sqrt(kappa))/g:.12f}")
print(f"ellipse slope = {q*sqrt(beta)*sqrt(kappa)*be/sqrt(u):.12f}")
print(f"best scalar endpoint envelope = {4*pi*sqrt(kappa)+q*sqrt(beta*u):.12f}")
