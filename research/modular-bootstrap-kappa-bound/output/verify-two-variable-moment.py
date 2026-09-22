#!/usr/bin/env python3
"""Exact finite arithmetic for the two-variable moment-cost theorem.

This is not a check of modular closure, interpolation, or moment existence.
The analytic proof supplies these and the inherited bound pi > 157/50.
"""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path


def main():
    checks = []

    low_plus, low_minus = F(237, 500), F(43, 100)
    assert low_plus**2 < F(9, 40)
    assert low_minus**2 < F(37, 200)
    checks.append({
        "name": "shell_square_root_lower_bounds",
        "positive_root_lower": str(low_plus),
        "negative_root_lower": str(low_minus),
        "sum": str(low_plus + low_minus),
    })

    thermal_lower = low_plus + low_minus
    assert thermal_lower == F(113, 125)
    assert thermal_lower**2 > F(4, 5)
    assert 4 * F(21, 100) == F(21, 25) < 1
    checks.append({
        "name": "strict_shaped_shell_containment",
        "lower_thermal_square": str(thermal_lower**2),
        "inner_cutoff_square": "4/5",
        "upper_thermal_square": "21/25",
        "outer_cutoff_square": "1",
    })

    source_first, source_second = F(31623, 100000), F(3873, 20000)
    assert source_first**2 > F(1, 10)
    assert source_second**2 > F(3, 80)
    source_upper = source_first + source_second
    assert source_upper == F(12747, 25000)
    checks.append({
        "name": "source_action_upper_bound",
        "first_root_upper": str(source_first),
        "second_root_upper": str(source_second),
        "M_upper": str(source_upper),
    })

    shell_lower = F(1, 10) + thermal_lower / 2
    assert shell_lower == F(69, 125)
    margin = 4 * F(157, 50) * (shell_lower - source_upper)
    assert margin == F(165321, 312500) > F(1, 2)
    checks.append({
        "name": "joint_phase_margin",
        "inherited_pi_lower": "157/50",
        "shell_F_lower": str(shell_lower),
        "strict_margin_lower": str(margin),
        "comparison": "1/2",
    })

    series_six = sum((F(6)**j / factorial(j) for j in range(6)), F(0))
    series_three = sum((F(3)**j / factorial(j) for j in range(4)), F(0))
    assert series_six == F(899, 5) > 166
    assert series_three == 13 > 12
    checks.append({
        "name": "exponential_series_for_logarithms",
        "exp6_partial_sum": str(series_six),
        "exp3_partial_sum": str(series_three),
        "conclusions": ["log(166) < 6", "log(12e) < 4"],
    })

    slope = F(1, 256)
    rate = 14 * slope * 6 + 2 * slope * 4 - F(1, 2)
    assert slope < F(1, 50)
    assert rate == -F(9, 64)
    checks.append({
        "name": "growing_slope_and_rate",
        "N_and_K_slope": str(slope),
        "spin_admissibility_slope": "1/50",
        "D_slope": str(14 * slope),
        "strict_rate_upper": str(rate),
    })

    record = {
        "scope": (
            "Six groups of exact rational comparisons only. The positive "
            "exponential series, pi > 157/50, modular closure, Bessel module, "
            "cardinal interpolation, actual-source bounds, and Hahn-Banach "
            "existence are supplied by the analytic proof or its stated inputs. "
            "This certificate makes no full-energy or threshold claim."
        ),
        "checks_passed": len(checks),
        "checks": checks,
    }
    path = Path(__file__).with_name("two-variable-moment-certificate.json")
    path.write_text(json.dumps(record, indent=2) + "\n")
    print(f"{len(checks)} exact check groups passed; wrote {path.name}")


if __name__ == "__main__":
    main()
