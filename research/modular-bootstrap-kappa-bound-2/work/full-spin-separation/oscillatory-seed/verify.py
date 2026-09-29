# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3,<2"]
# ///
"""Print normalization and residue checks; never rewrite a saved record."""

import json

import mpmath as mp


mp.mp.dps = 80
pi = mp.pi


def encode(value):
    return mp.nstr(value, 35)


def integrate_even(function):
    return 2 * mp.quad(function, [0, mp.mpf(".5"), 1, 2, 3, 5, 8, mp.inf])


def w(nu, z):
    return mp.sqrt(pi / z) * mp.exp(-pi**2 * nu**2 / z)


s = mp.mpf(2)
beta = mp.mpf(1)
epsilon = mp.mpf(".7")
z = s - mp.j * beta
q = pi**2 * s / (s**2 + beta**2)
d = pi**2 * beta / (s**2 + beta**2)
theta = mp.atan(beta / s) / 2


def h(nu):
    return w(nu, s) + epsilon * mp.re(w(nu, z))


def angular_density(nu):
    return h(nu) / 2 - (h(nu - 1) + h(nu + 1)) / 4


angular_check = []
for spin in (mp.mpf(".37"), mp.mpf("1.2")):
    actual = integrate_even(lambda nu: angular_density(nu) * mp.cos(2 * pi * nu * spin))
    expected = mp.exp(-s * spin**2) * mp.sin(pi * spin) ** 2 * (
        1 + epsilon * mp.cos(beta * spin**2)
    )
    error = abs(actual / expected - 1)
    assert error < mp.mpf("1e-65")
    angular_check.append({"spin": encode(spin), "relative_error": encode(error)})

tail_check = []
for n in (8, 9, 16, 17):
    nu = 1 + mp.sqrt((theta + n * pi) / d)
    amplitude = epsilon * abs(w(nu - 1, z)) / 4
    scaled = angular_density(nu) / amplitude
    expected_sign = (-1) ** (n + 1)
    # The explicit envelope bound controls every omitted shifted term.
    error_bound = (
        2 * w(nu, s) + w(nu - 1, s) + w(nu + 1, s)
    ) / (epsilon * abs(w(nu - 1, z))) + 2 * mp.exp(-q * (2 * nu - 1)) + mp.exp(-4 * q * nu)
    assert error_bound < mp.mpf(".01")
    assert abs(scaled - expected_sign) <= error_bound + mp.mpf("1e-70")
    assert scaled * expected_sign > 0
    tail_check.append(
        {
            "n": n,
            "frequency": encode(nu),
            "scaled_density": encode(scaled),
            "rigorous_envelope_error_bound": encode(error_bound),
        }
    )

# Independently integrate the coupled seed after its real Gaussian integral.
t = mp.mpf(".25")
coupled_beta = mp.mpf(2)
a = mp.sqrt(t)
pole = a * (1 - mp.j)
residue_constant = 4 * pi * t ** mp.mpf("1.5") * (1 - mp.j) * mp.exp(2 * pi * mp.j * coupled_beta * t)
residue_check = []
for index in (6, 8):
    y = (mp.arg(residue_constant) + pi / 2 + 2 * pi * index) / (2 * pi * a)
    u = 1 / y

    def integrand(v):
        if v == 0:
            return mp.mpf(0)
        denominator = -mp.expm1(-pi * v**2 / t)
        q_value = v**4 * mp.exp(-pi * coupled_beta * v**2) / denominator
        bracket = 1 - mp.exp(-pi * v**2 / t) * mp.cosh(2 * pi * u * v / t)
        return q_value * mp.exp(-pi * u**2 / t) * bracket * mp.cos(2 * pi * y * v)

    actual = integrate_even(integrand)
    exact_residue = (
        t
        / (2 * pi)
        * pole**3
        * mp.exp(-pi * coupled_beta * pole**2)
        * mp.exp(-pi * u**2 / t)
        * (1 - mp.cosh(2 * pi * u * pole / t))
    )
    residue_term = 4 * pi * mp.exp(-2 * pi * a * y) * mp.im(
        exact_residue * mp.exp(-2 * pi * mp.j * a * y)
    )
    leading_term = 4 * pi / y**2 * mp.exp(-2 * pi * a * y) * mp.im(
        residue_constant * mp.exp(-2 * pi * mp.j * a * y)
    )
    relative_remainder = abs((actual - residue_term) / residue_term)
    assert actual < 0
    assert relative_remainder < mp.mpf(".001")
    residue_check.append(
        {
            "sequence_index": index,
            "row_parameter": encode(y),
            "spin": 1,
            "direct_integral": encode(actual),
            "exact_nearest_pole_contribution": encode(residue_term),
            "leading_asymptotic": encode(leading_term),
            "relative_remainder": encode(relative_remainder),
        }
    )

print(
    json.dumps(
        {
            "status": "PASS",
            "precision_decimal_digit": mp.mp.dps,
            "purpose": "Normalization and residue checks; global conclusions use analytical proofs.",
            "chirped_angular_normalization": angular_check,
            "alternating_tail": tail_check,
            "coupled_residue": residue_check,
        },
        indent=2,
    )
)
