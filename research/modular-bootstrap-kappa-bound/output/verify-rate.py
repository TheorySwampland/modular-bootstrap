#!/usr/bin/env python3
"""Exact arithmetic supporting rate.md; not a verifier for its analytic premises.

Run: uv run --no-project python -B output/verify-rate.py
The only dependencies are Python's standard library. Output is JSON on stdout.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt
import json

BITS = 256
SCALE = 1 << BITS


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    @classmethod
    def point(cls, value):
        return cls(Q(value), Q(value))

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -as_interval(other)

    def __rsub__(self, other):
        return as_interval(other) + -self

    def __mul__(self, other):
        other = as_interval(other)
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        assert other.lo > 0 or other.hi < 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def sqrt(self):
        assert self.lo >= 0
        lower = isqrt(self.lo.numerator * SCALE*SCALE // self.lo.denominator)
        upper = isqrt(self.hi.numerator * SCALE*SCALE // self.hi.denominator)
        if Q(upper*upper, SCALE*SCALE) < self.hi:
            upper += 1
        return Interval(Q(lower, SCALE), Q(upper, SCALE))

    def display(self):
        return {"lo": str(self.lo), "hi": str(self.hi),
                "lo_display": float(self.lo), "hi_display": float(self.hi)}


def as_interval(value):
    return value if isinstance(value, Interval) else Interval.point(value)


def agm_parameter(m):
    """Enclose AGM(1,sqrt(1-m)) using monotone arithmetic/geometric bounds."""
    m = as_interval(m)
    assert 0 <= m.lo <= m.hi <= 1
    a = Interval.point(1)
    b = (1-m).sqrt()
    for _ in range(12):
        a, b = (a+b)/2, (a*b).sqrt()
        # Round outward to control fraction growth without weakening rigor.
        a = Interval(Q(a.lo.numerator*SCALE//a.lo.denominator, SCALE),
                     Q(-((-a.hi.numerator*SCALE)//a.hi.denominator), SCALE))
    return Interval(b.lo, a.hi)


def derivative_polynomial(p):
    out = [Q(0)] * (len(p)+1)
    for j, coeff in enumerate(p):
        out[j] += (Q(1, 2)+j)*coeff
        out[j+1] -= coeff
    return out


def main():
    checks = {}
    p = [Q(1)]
    polys = [p]
    for _ in range(3):
        p = derivative_polynomial(p)
        polys.append(p)
    checks['first_thermal_derivative'] = polys[1] == [Q(1, 2), -1]
    checks['third_thermal_derivative'] = polys[3] == [Q(1, 8), Q(-13, 4), Q(9, 2), -1]
    checks['threshold_annihilating_cubic'] = [
        -2*polys[3][j]+(polys[1][j]/2 if j < 2 else 0) for j in range(4)
    ] == [0, 6, -9, 2]

    sqrt5 = Interval.point(5).sqrt()
    golden = (5*sqrt5-11)/2
    checks['golden_bracket'] = (golden.lo > Q('0.090169943749474241022934171828')
                               and golden.hi < Q('0.090169943749474241022934171829'))
    # t^2+t=1 implies t^5=5t-3=(5sqrt(5)-11)/2.
    t_power = (Q(0), Q(1))  # Pair u,v represents u+v*t modulo t^2+t-1.
    for _ in range(4):
        u, v = t_power
        t_power = (v, u-v)
    checks['golden_exact_power'] = t_power == (-3, 5)

    # A broad initial bracket is bisected for a reproducible exact enclosure.
    left, right = Q(887, 1000), Q(888, 1000)
    for _ in range(160):
        mid = (left+right)/2
        am = agm_parameter(mid)
        sign = 2*mid-1-2*am*am
        if sign.hi < 0:
            left = mid
        elif sign.lo > 0:
            right = mid
        else:
            raise ArithmeticError('Increase interval precision before further bisection')
    al, ar = agm_parameter(left), agm_parameter(right)
    checks['hmr_root_left_sign'] = (2*left-1-2*al*al).hi < 0
    checks['hmr_root_right_sign'] = (2*right-1-2*ar*ar).lo > 0
    root = Interval(left, right)
    ratio = agm_parameter(root)/agm_parameter(1-root)
    cap = ratio*ratio
    checks['hmr_kappa_bracket'] = (cap.lo > Q('0.41120937610867924514961497677')
                                 and cap.hi < Q('0.41120937610867924514961497678'))
    checks['four_golden_below_hmr_cap'] = 4*golden.hi < cap.lo
    checks['hmr_cap_below_one'] = cap.hi < 1
    # For a linear repair weight exp(lambda*(B-E)), consistency requires
    # lambda >= 2*pi/sqrt(kappa_cap), provided the rest of the construction transfers.
    linear_rate_ratio = Interval.point(1)/cap.sqrt()
    report = {
        'scope': 'Finite exact arithmetic only; no spectrum, kernel, functional positivity, or asymptotic theorem is certified.',
        'precision_bits': BITS,
        'checks': checks,
        'passed': all(checks.values()),
        'golden': golden.display(),
        'hypothetical_q_2pi_endpoint': (4*golden).display(),
        'hmr_elliptic_root': root.display(),
        'hmr_kappa_cap': cap.display(),
        'conditional_linear_rate_over_2pi_minimum': linear_rate_ratio.display(),
        'derivative_polynomial': [[str(x) for x in p] for p in polys],
        'agm_iteration_count': 12,
        'root_bisection_count': 160,
    }
    print(json.dumps(report, indent=2))
    if not report['passed']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
