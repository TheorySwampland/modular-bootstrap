"""Exact rational interval check for the concrete finite-jet crossing bound.

Run with:
    uv run --no-project work/quantitative-crossing-check.py

Only the Python standard library is used. Every arithmetic operation encloses
its result on a fixed rational grid. Transcendental functions use rational
Taylor sums with explicit tails; Decimal is used only to display endpoints.
This checks constants, not the existence of any spectrum or certificate.
"""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from math import isqrt


DIGITS = 80
SCALE = 10**DIGITS
TERMS = 180


def floor_grid(value):
    return Fraction(value.numerator * SCALE // value.denominator, SCALE)


def ceil_grid(value):
    return -floor_grid(-value)


class Interval:
    def __init__(self, lower, upper=None):
        self.lower = floor_grid(Fraction(lower))
        self.upper = ceil_grid(Fraction(lower if upper is None else upper))
        assert self.lower <= self.upper

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __add__(self, other):
        other = self.coerce(other)
        return Interval(self.lower + other.lower, self.upper + other.upper)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.upper, -self.lower)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        products = (
            self.lower * other.lower,
            self.lower * other.upper,
            self.upper * other.lower,
            self.upper * other.upper,
        )
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        assert not other.lower <= 0 <= other.upper
        return self * Interval(1 / other.upper, 1 / other.lower)

    def __rtruediv__(self, other):
        return self.coerce(other) / self


def sqrt_interval(value):
    value = Interval.coerce(value)
    assert value.lower >= 0

    def floor_sqrt(endpoint):
        scaled_square = endpoint.numerator * SCALE**2 // endpoint.denominator
        return Fraction(isqrt(scaled_square), SCALE)

    return Interval(
        floor_sqrt(value.lower),
        floor_sqrt(value.upper) + Fraction(1, SCALE),
    )


def atan_small(value):
    """Alternating sum for 0 <= value < 1; TERMS is even."""
    assert 0 <= value.lower <= value.upper < 1
    square = value * value
    term, total = value, Interval(0)
    for index in range(TERMS):
        signed = term / (2 * index + 1)
        total += signed if index % 2 == 0 else -signed
        term *= square
    tail = term / (2 * TERMS + 1)
    return Interval(total.lower, total.upper + tail.upper)


def log_above_one(value):
    """Positive atanh series and a geometric upper bound on its tail."""
    assert value.lower > 1
    z = (value - 1) / (value + 1)
    square = z * z
    term, total = z, Interval(0)
    for index in range(TERMS):
        total += 2 * term / (2 * index + 1)
        term *= square
    tail = 2 * term / ((2 * TERMS + 1) * (1 - square))
    return Interval(total.lower, total.upper + tail.upper)


def show(name, value):
    # The display is rounded outward too, although the assertions below compare
    # the tighter exact Fraction endpoints.
    with localcontext() as context:
        context.prec = 27
        context.rounding = ROUND_FLOOR
        lo = Decimal(value.lower.numerator) / Decimal(value.lower.denominator)
        context.rounding = ROUND_CEILING
        hi = Decimal(value.upper.numerator) / Decimal(value.upper.denominator)
    print(f"{name}: [{lo}, {hi}]")


def main():
    assert TERMS % 2 == 0
    root3 = sqrt_interval(3)
    pi = 16 * atan_small(Interval(Fraction(1, 5))) - 4 * atan_small(
        Interval(Fraction(1, 239))
    )
    # t = y = 1/2, s = 6/5. The conformal map has exponent 3/2,
    # A = (1 + sqrt(3))^(3/2), and phi = 3 atan(7 / (5 sqrt(3))).
    radial_scale = (1 + root3) * sqrt_interval(1 + root3)
    z = 7 / (5 * root3)
    one_plus_z_squared = 1 + z * z
    sin_phi = z * (3 - z * z) / (
        one_plus_z_squared * sqrt_interval(one_plus_z_squared)
    )
    scale_squared = radial_scale * radial_scale
    q_squared = (
        (1 + scale_squared - 2 * radial_scale * sin_phi)
        / (1 + scale_squared + 2 * radial_scale * sin_phi)
    )
    q = sqrt_interval(q_squared)
    exponent = 11 * pi / 24
    threshold = exponent / log_above_one(1 / q)
    conservative_decay = 4 * log_above_one(Interval(Fraction(40, 27))) - Fraction(
        36, 25
    )

    assert q_squared.upper < Fraction(27, 40) ** 2
    assert exponent.upper < Fraction(36, 25)
    assert conservative_decay.lower > Fraction(13, 100)
    for name, value in (
        ("q", q),
        ("Lambda", exponent),
        ("Lambda/log(1/q)", threshold),
        ("4 log(40/27) - 1.44", conservative_decay),
    ):
        show(name, value)
    print("PASS: q < 0.675, Lambda < 1.44, and 4 log(40/27) - 1.44 > 0.13")
    print(f"Arithmetic: outward rational grid 10^-{DIGITS}; {TERMS} series terms.")


if __name__ == "__main__":
    main()
