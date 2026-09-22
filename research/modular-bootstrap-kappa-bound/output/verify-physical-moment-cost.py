#!/usr/bin/env python3
"""Exact finite constants for physical-moment-cost.md.

Run: uv run --no-project python -B <path/to/verify-physical-moment-cost.py>
Uses standard-library rational arithmetic. The Markov interpolation theorem,
all-spin vacuum estimate and functional duality are separate analytic premises.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json


def main():
    checks = []

    def check(name, left, relation, right):
        left, right = Q(left), Q(right)
        passed = {"<": left < right, "<=": left <= right,
                  "==": left == right, ">": left > right}[relation]
        checks.append({"name": name, "left": str(left), "relation": relation,
                       "right": str(right), "passed": passed})
        if not passed:
            raise AssertionError(name)

    kappa, gamma = Q(1, 10), Q(1, 4)
    source_sqrt_upper = Q(31623, 100000)
    mixed_sqrt_upper = Q(19365, 100000)
    shell_sqrt_lower = Q(1833, 4000)
    check("source_sqrt_upper", source_sqrt_upper**2, ">", kappa)
    check("mixed_sqrt_upper", mixed_sqrt_upper**2, ">", gamma*(gamma-kappa))
    check("source_action_upper", source_sqrt_upper+mixed_sqrt_upper,
          "==", Q(12747, 25000))
    check("shell_sqrt_lower", shell_sqrt_lower**2, "<", Q(21, 100))
    check("shell_mixed_sqrt_exact", gamma*(gamma-Q(21, 100)), "==", Q(1, 100))
    pi_lower = 16*(Q(1, 5)-Q(1, 3*5**3))-4*Q(1, 239)
    check("machin_pi_lower", pi_lower, ">", Q(157, 50))
    w_lower = 4*Q(157, 50)*(shell_sqrt_lower+Q(1, 10)
                            -source_sqrt_upper-mixed_sqrt_upper)
    check("reserve_lower_exact", w_lower, "==", Q(759409, 1250000))
    check("reserve_exponent_above_three_fifths", w_lower, ">", Q(3, 5))

    # n! >= 3! * 4**(n-3) for n >= 3 bounds the tail of exp(1).
    e_upper = Q(5, 2)+Q(1, 6)/(1-Q(1, 4))
    check("exponential_one_upper", e_upper, "<", 3)
    exp_six_lower = sum(Q(6)**k/factorial(k) for k in range(8))
    check("exponential_six_taylor_exact", exp_six_lower, "==", Q(10505, 35))
    check("logarithmic_cost_upper", 84*3, "<", exp_six_lower)
    check("linear_order_rate_margin", 2*Q(1, 24)*6-w_lower, "<", -Q(1, 10))

    left, right = Q(4, 25), Q(1, 5)
    check("shell_interval_length", right-left, "==", Q(1, 25))
    check("small_value_set_minimum_measure", right-left-Q(1, 50), "==", Q(1, 50))
    check("lagrange_numerator_and_separation", (1-left)*50, "==", 42)
    check("binomial_lagrange_factor", 2*42, "==", 84)
    check("all_spin_source_prefactor", 1100*3*kappa**2, "==", 33)
    check("moment_dual_prefactor", 33*50, "==", 1650)
    check("shell_polynomial_denominator", 1+Q(21, 100)+1, "<", 3)
    check("source_action_increasing_range", kappa, "<", gamma/(1+gamma))
    check("shell_action_turning_point", gamma/(1+gamma), "==", Q(1, 5))
    check("chebyshev_patch_reciprocal", 100/(right-left), "==", 2500)
    check("cardinal_distortion_exponent", Q(1, 49)+Q(1, 1000), "<", Q(1, 10))
    check("cardinal_distortion_geometric_bound", 1/(1-Q(1, 10)), "<", 2)
    check("chebyshev_growth_base", 1680, "<", 41**2)
    check("refined_source_prefactor", 33*5000, "==", 165000)
    exp_nine_halves_lower = sum(Q(9, 2)**k/factorial(k) for k in range(8))
    check("refined_logarithmic_taylor_exact", exp_nine_halves_lower,
          "==", Q(1178747, 14336))
    check("refined_logarithmic_cost_upper", 82, "<", exp_nine_halves_lower)
    check("refined_linear_order_rate_margin", 2*Q(1, 16)*Q(9, 2)-w_lower,
          "<", -Q(3, 80))
    check("explicit_source_scale", kappa*100, ">", 2)

    result = {
        "format_version": 1,
        "arithmetic": "Python standard-library fractions.Fraction",
        "scope": "Finite arithmetic in the physical growing-moment cost proof; no numerical Bessel, optimizer, complete energy or spectrum certification",
        "analytic_premises_not_computed": [
            "Machin identity with alternating arctangent bounds",
            "Exponential power series with the displayed positive tail bounds",
            "Exact Bessel module and confluent Markov interpolation determinant",
            "Inherited all-spin vacuum and cumulative spin-measure estimates",
            "Weighted L1/L-infinity duality and exact moment attainment"
        ],
        "parameters": {"kappa": "1/10", "beta": "1/5", "gamma": "1/4",
                       "shell_upper": "21/100", "starting_order": 32,
                       "order_slope": "1/16", "coarser_order_slope": "1/24",
                       "a_minimum": 100, "interpolation_degree": "2N+66"},
        "check_count": len(checks),
        "all_passed": all(item["passed"] for item in checks),
        "checks": checks
    }
    target = Path(__file__).with_name("physical-moment-cost-certificate.json")
    target.write_text(json.dumps(result, indent=2)+"\n")
    print(f"{len(checks)} exact rational checks passed; wrote {target.name}")


if __name__ == "__main__":
    main()
