#!/usr/bin/env python3
"""Exact rational certificate for physical-window-moment.md.

Run with: uv run --no-project python <path/to/verify-physical-window.py>
Uses only the Python standard library. It checks the finite arithmetic
in the analytical proof, not Bessel values, minors, or asymptotic transfer.
"""
from fractions import Fraction as F
import json
from pathlib import Path


def fraction_data(value):
    value = F(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def main():
    checks = []

    def check(name, lhs, relation, rhs):
        lhs, rhs = F(lhs), F(rhs)
        passed = {"<": lhs < rhs, "<=": lhs <= rhs, "==": lhs == rhs,
                  ">": lhs > rhs, ">=": lhs >= rhs}[relation]
        if not passed:
            raise AssertionError(f"Failed exact check: {name}")
        checks.append({"name": name, "lhs": fraction_data(lhs),
                       "relation": relation, "rhs": fraction_data(rhs),
                       "passed": passed})

    check("sqrt_shell_upper_squared", F(1, 5), "<", F(9, 20) ** 2)
    check("gap_ratio_at_minimum_order", F(2 * 32 + 3, 2 * 32 + 1), "==", F(67, 65))
    b_bound = F(9, 20) + F(68, 3 * 200) + F(23, 150)
    check("uniform_b_bound", b_bound, "==", F(43, 60))
    check("uniform_b_below_three_quarters", b_bound, "<", F(3, 4))
    check("power_bound_for_lower_sandwich", F(1, 5) ** 33, "<", F(1, 125))
    lower_sandwich = 1 - F(67, 65) * F(3, 4) - F(3, 4) * F(1, 125)
    check("positive_sandwich_margin", lower_sandwich, ">", F(1, 5))
    check("compact_term_below_hankel_term", F(3, 4) * F(1, 5) ** 32, "<", 1)

    c_max = F(1, 4)
    check("hypergeometric_exponential_remainder", 1 / (1 - c_max**2), "<", 2)
    denominator_lower = 1 - c_max - F(5, 2) * c_max**2
    check("normalizer_denominator_lower", denominator_lower, "==", F(19, 32))
    check("normalizer_above_one_half", denominator_lower, ">", F(1, 2))
    check("single_ratio_remainder_constant", (1 + F(5, 2) + F(5, 2)) / F(1, 2), "<=", 14)
    check("adjacent_remainder_constant", 2 * 14, "==", 28)

    h = F(1, 5**32)
    c = 2 * h
    check("counterexample_small_parameter", c, "<", c_max)
    check("lower_endpoint_power_ratio", F(4, 5) ** 32, "<", F(1, 625))
    check("counterexample_h_bound", h, "<", F(1, 10**8))
    check("counterexample_negative_linear_margin", F(1, 625) - F(1, 561), "<", -F(1, 10000))
    check("counterexample_positive_correction", F(4, 5) ** 32 * F(718, 25) / 561, "<", 1)
    check("counterexample_quadratic_margin", 113 * h, "<", F(1, 10000))
    endpoint_upper = h * (F(1, 625) - F(1, 561)) + 113 * h**2
    endpoint_lower = h * (F(4, 5) - F(1, 561)) - 112 * h**2
    check("counterexample_left_value_upper_negative", endpoint_upper, "<", 0)
    check("counterexample_right_value_lower_positive", endpoint_lower, ">", 0)
    check("counterexample_singleton_order_band", F(23, 100) * 4 * h / 3, "<", 1)

    result = {
        "format_version": 1,
        "arithmetic": "Python standard-library fractions.Fraction; exact rational arithmetic",
        "analytic_premises_not_computed": [
            "pi > 3",
            "Bessel series, recurrence and Riccati comparisons proved in physical-window-moment.md",
            "Scalar comparison applies for a >= 200 and 32 <= n <= 32 + 23a/100",
            "Hypergeometric remainder and exact normalized-window expansion proved in the note",
            "No determinant sign, Chebyshev property, or growing-dimension conditioning is certified"
        ],
        "parameters": {
            "a_minimum": 200, "order_minimum": 32,
            "order_slope": fraction_data(F(23, 100)),
            "x_interval": [fraction_data(F(4, 25)), fraction_data(F(1, 5))],
            "counterexample_lambda": fraction_data(4 * h),
            "counterexample_a": "counterexample_lambda / pi"
        },
        "check_count": len(checks),
        "all_passed": all(item["passed"] for item in checks),
        "checks": checks
    }
    output_path = Path(__file__).with_name("physical-window-certificate.json")
    output_path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"{len(checks)} exact rational checks passed; wrote {output_path.name}")


if __name__ == "__main__":
    main()
