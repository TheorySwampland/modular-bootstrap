# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3,<2"]
# ///
"""Check normalizations independently; print JSON without modifying files."""

import json

import mpmath as mp


mp.mp.dps = 80
PI = mp.pi


def encode(value):
    return mp.nstr(value, 35)


def integrate_even(function):
    return 2 * mp.quad(function, [0, mp.mpf(".5"), 1, 2, 3, 5, 8, mp.inf])


def gaussian_density(nu, s):
    return mp.sqrt(PI / s) * mp.exp(-PI**2 * nu**2 / s)


def coefficients(order):
    denominator = mp.mpf(4) ** order
    return [mp.binomial(2 * order, order) / denominator] + [
        2 * (-1) ** n * mp.binomial(2 * order, order - n) / denominator
        for n in range(1, order + 1)
    ]


def angular_density(nu, s, order):
    coef = coefficients(order)
    return coef[0] * gaussian_density(nu, s) + sum(
        coef[n]
        / 2
        * (gaussian_density(nu - n, s) + gaussian_density(nu + n, s))
        for n in range(1, order + 1)
    )


def angular_transform(energy, spin, s, t, order):
    def integrand(nu):
        denominator = t**2 + nu**2
        return (
            angular_density(nu, s, order)
            / mp.sqrt(denominator)
            * mp.exp(-2 * PI * t * energy / denominator)
            * mp.cos(2 * PI * nu * spin / denominator)
        )

    return integrate_even(integrand)


def marginal_transform(energy, s, t, order):
    """First integrate the original seed in v, then Fourier transform u."""
    coef = coefficients(order)
    frequency = mp.sqrt(2 * energy)

    def integrand(u):
        denominator = PI * t + s * u**2
        angular_integral = sum(
            coef[n] * mp.exp(-PI**2 * n**2 * u**2 / denominator)
            for n in range(order + 1)
        )
        return (
            mp.sqrt(PI / denominator)
            * mp.exp(-PI * t * u**2)
            * angular_integral
            * mp.cos(2 * PI * frequency * u)
        )

    return integrate_even(integrand)


def relative_error(actual, expected):
    return abs(actual - expected) / max(abs(actual), abs(expected), mp.mpf("1e-70"))


s = mp.mpf(2)
t = mp.mpf(".6")
normalization = []
for order in (1, 2):
    spin = mp.mpf(".37")
    actual = integrate_even(
        lambda nu: angular_density(nu, s, order) * mp.cos(2 * PI * nu * spin)
    )
    expected = mp.exp(-s * spin**2) * mp.sin(PI * spin) ** (2 * order)
    error = relative_error(actual, expected)
    assert error < mp.mpf("1e-65")
    normalization.append({"order": order, "relative_error": encode(error)})

scalar_comparison = []
for order, energy in ((1, mp.mpf(".3")), (1, mp.mpf(10)), (2, mp.mpf(10))):
    angular = angular_transform(energy, 0, s, t, order)
    marginal = marginal_transform(energy, s, t, order)
    error = relative_error(angular, marginal)
    assert error < mp.mpf("1e-55")
    scalar_comparison.append(
        {"order": order, "energy": encode(energy), "value": encode(angular), "relative_error": encode(error)}
    )

# Evaluate the explicit analytical all-energy threshold (15a), then check
# one point beyond it against the independently integrated scalar transform.
radius = s / (2 * PI**2) * mp.acosh(mp.exp(PI**2 / s))
radius1 = radius + 1
radius2 = radius + 2
mass_bound = gaussian_density(radius2, s) * (
    mp.exp(-PI**2 / s) * mp.cosh(2 * PI**2 * radius1 / s) - 1
)
rate = lambda radius: 2 * PI * t / (t**2 + radius**2)
threshold = max(mp.mpf(0), mp.log(mp.sqrt(t**2 + radius2**2) / (t * mass_bound))) / (
    rate(radius) - rate(radius1)
)
energy = mp.ceil(threshold) + 1
upper_bound = mp.exp(-rate(radius) * energy) / t - mass_bound / mp.sqrt(
    t**2 + radius2**2
) * mp.exp(-rate(radius1) * energy)
actual = angular_transform(energy, 0, s, t, 1)
assert actual < upper_bound < 0
negative_scalar = {
    "s": encode(s),
    "t": encode(t),
    "tail_sign_radius": encode(radius),
    "analytic_threshold": encode(threshold),
    "checked_energy": encode(energy),
    "scalar_value": encode(actual),
    "analytic_upper_bound": encode(upper_bound),
}

# For sin^4, the angular tail is positive. A scalar value exceeding the
# rigorous row bound demonstrates the opposite side of the theorem.
base_energy = mp.mpf(10)
y = mp.sqrt(2 * base_energy)
scalar = angular_transform(base_energy, 0, s, t, 2)
# Sum of absolute trigonometric coefficients is 1, hence ||mu||_TV <= 1.
row_bound = 2 * y / mp.sqrt(t) * mp.exp(-PI * t * y**2) / (
    1 - mp.exp(-3 * PI * t * y**2)
)
assert scalar > row_bound > 0
row_diagnostic = []
for spin in range(1, 5):
    energy = ((mp.mpf(spin) / y) ** 2 + y**2) / 2
    value = angular_transform(energy, spin, s, t, 2)
    row_diagnostic.append({"spin": spin, "energy": encode(energy), "value": encode(value)})
assert any(mp.mpf(item["value"]) < 0 for item in row_diagnostic)

print(
    json.dumps(
        {
            "status": "PASS",
            "precision_decimal_digit": mp.mp.dps,
            "purpose": "Normalization check only; global sign theorem is analytical.",
            "angular_normalization": normalization,
            "independent_scalar_integral": scalar_comparison,
            "negative_scalar": negative_scalar,
            "positive_scalar": {
                "energy": encode(base_energy),
                "value": encode(scalar),
                "rigorous_row_bound_with_C_equal_1": encode(row_bound),
                "row_diagnostic": row_diagnostic,
            },
        },
        indent=2,
    )
)
