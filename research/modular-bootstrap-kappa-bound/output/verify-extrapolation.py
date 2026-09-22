#!/usr/bin/env python3
"""Exact benchmark inequalities for the limiting shell extrapolation model.

Run: uv run --no-project python -B output/verify-extrapolation.py
Only the standard library is required. No physical-window or spectrum verification.
"""
from fractions import Fraction as Q
from math import factorial
import json


def main():
    a_upper, x_lower, b = Q(13417, 10000), Q(10327, 10000), Q(29, 20)
    corner = (a_upper + b - 2*x_lower) / (b - a_upper)
    cosh_lower = sum(Q(13, 5)**(2*k) / factorial(2*k) for k in range(5))
    m_upper = Q(31623 + 19365, 100000)
    # Machin's identity; alternating arctangent lower/upper bounds.
    pi_lower = 16*(Q(1, 5) - Q(1, 3*5**3)) - 4*Q(1, 239)
    reserve_lower = 4*Q(157, 50)*(Q(1833, 4000) + Q(1, 10) - m_upper)
    slope_cost_upper = Q(23, 100)*Q(13, 5)
    checks = {
        'upper_shell_coordinate': a_upper**2 > Q(9, 5),
        'lower_source_coordinate': x_lower**2 < Q(16, 15),
        'positive_coordinate_gap': b > a_upper > x_lower > 1,
        'extrapolation_argument_upper': corner == Q(2421, 361) < Q(27, 4),
        'cosh_taylor_lower': cosh_lower == Q(11838590369, 1750000000) > Q(27, 4),
        'shell_sqrt_lower': Q(1833, 4000)**2 < Q(21, 100),
        'source_first_sqrt_upper': Q(31623, 100000)**2 > Q(1, 10),
        'source_second_sqrt_upper': Q(19365, 100000)**2 > Q(3, 80),
        'pi_lower': pi_lower > Q(157, 50),
        'reserve_lower': reserve_lower == Q(759409, 1250000) > Q(3, 5),
        'linear_order_within_model_budget': slope_cost_upper == Q(299, 500) < Q(3, 5),
    }
    print(json.dumps({
        'scope': 'Exact benchmark arithmetic for limiting moments only; the physical uniform-order transfer, Schur energy and threshold remain unverified.',
        'parameters': {'kappa': '1/10', 'beta': '1/5', 'gamma': '1/4', 'shell_upper': '21/100', 'starting_order': 32, 'order_slope': '23/100'},
        'passed': all(checks.values()),
        'checks': checks,
        'extrapolation_argument_upper': str(corner),
        'eta_upper': '13/5',
        'cosh_taylor_lower': str(cosh_lower),
        'reserve_lower': str(reserve_lower),
        'slope_cost_upper': str(slope_cost_upper),
        'strict_budget_margin_lower': str(reserve_lower-slope_cost_upper),
    }, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
