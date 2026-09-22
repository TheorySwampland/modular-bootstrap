#!/usr/bin/env python3
"""Exact arithmetic for row-cost-refinement.md; no source integration."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial
from pathlib import Path


checks: list[dict[str, str | bool]] = []


def check(name: str, lhs: F, relation: str, rhs: F) -> None:
    passed = {"<": lhs < rhs, ">": lhs > rhs, "=": lhs == rhs}[relation]
    if not passed:
        raise AssertionError(f"{name}: {lhs} {relation} {rhs}")
    checks.append(
        {"name": name, "lhs": str(lhs), "relation": relation,
         "rhs": str(rhs), "passed": passed}
    )


def exp_lower(x: F, degree: int = 12) -> F:
    return sum((x**j / factorial(j) for j in range(degree + 1)), F(0))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("row-cost-refinement-certificate.json"),
    )
    args = parser.parse_args()
    kappa, alpha, upper = F(1, 10), F(9, 40), F(6, 25)
    pi_lower = F(314159, 100000)
    # Eight alternating terms end with a negative term and bound arctan(1/5)
    # below. The first term bounds arctan(1/239) above.
    atan5_lower = sum(
        (F((-1)**j, (2 * j + 1) * 5**(2 * j + 1)) for j in range(8)),
        F(0),
    )
    machin_lower = 16 * atan5_lower - F(4, 239)
    check("Machin lower bound for pi", machin_lower, ">", pi_lower)
    check("pi lower exceeds three", pi_lower, ">", F(3))

    # Joint ordinary-energy source phase has derivative greater than 14.
    check("sqrt kappa below one third", kappa, "<", F(1, 3)**2)
    check("source-to-shell product", (alpha-kappa)*(upper-kappa), "=", F(7, 400))
    check("product square root exceeds one eighth", F(7, 400), ">", F(1, 8)**2)
    check("row derivative lower margin", F(18)-F(4), "=", F(14))

    # Joint scalar half-power source phase has derivative greater than 17/2.
    check("sqrt alpha exceeds 47/100", alpha, ">", F(47, 100)**2)
    check("sqrt upper exceeds 48/100", upper, ">", F(48, 100)**2)
    check("sqrt kappa below 8/25", kappa, "<", F(8, 25)**2)
    scalar_product_lower = (F(47, 100)-F(8, 25))*(F(48, 100)-F(8, 25))
    check("scalar product lower value", scalar_product_lower, "=", F(3, 125))
    check("scalar product exceeds one forty-ninth", scalar_product_lower, ">", F(1, 49))
    check("scalar derivative lower margin", F(12)-F(7, 2), "=", F(17, 2))

    # Strict ordinary-row reserve gap.
    ap_lower, am_lower, k_upper = F(570087, 10**6), F(353553, 10**6), F(316228, 10**6)
    check("sqrt(alpha+kappa) lower", ap_lower**2, "<", alpha+kappa)
    check("sqrt(alpha-kappa) lower", am_lower**2, "<", alpha-kappa)
    check("sqrt(kappa) upper for row gap", k_upper**2, ">", kappa)
    row_gap_lower = 2*pi_lower*(ap_lower+am_lower-2*k_upper)
    check("row reserve gap lower", row_gap_lower, ">", F(3659, 2000))
    check("sqrt seven upper", F(7), "<", F(53, 20)**2)
    check("row extrapolation upper algebra", (F(53)+20*F(53, 20))/3, "=", F(106, 3))
    check("row exponential positive sum", exp_lower(F(713, 200)), ">", F(106, 3))
    check("row half-degree margin", F(3659, 2000)-F(713, 400), "=", F(47, 1000))

    # Strict scalar reserve gap.
    a_lower, k_upper_fine = F(4743416, 10**7), F(3162278, 10**7)
    check("sqrt alpha lower for scalar gap", a_lower**2, "<", alpha)
    check("sqrt kappa upper for scalar gap", k_upper_fine**2, ">", kappa)
    scalar_gap_lower = 4*pi_lower*(a_lower-k_upper_fine)
    check("scalar reserve gap lower", scalar_gap_lower, ">", F(19869, 10000))
    a_upper, v_lower, k_lower = F(474342, 10**6), F(489897, 10**6), F(316227, 10**6)
    check("sqrt alpha upper for extrapolation", a_upper**2, ">", alpha)
    check("sqrt upper lower for extrapolation", v_lower**2, "<", upper)
    check("sqrt kappa lower for extrapolation", k_lower**2, "<", kappa)
    check("rational scalar interval positive", v_lower, ">", a_upper)
    w_upper = (a_upper+v_lower-2*k_lower)/(v_lower-a_upper)
    rho_upper = F(1066, 25)
    check("rational w upper value", w_upper, "=", F(331785, 15555))
    check("scalar extrapolation comparison", w_upper, "<", (rho_upper+1/rho_upper)/2)
    check("scalar exponential positive sum", exp_lower(F(3753, 1000)), ">", rho_upper)
    check("scalar half-degree margin", F(19869, 10000)-F(3753, 2000), "=", F(69, 625))
    check("scalar margin exceeds 11/100", F(69, 625), ">", F(11, 100))
    check("scalar margin exceeds row margin", F(69, 625), ">", F(47, 1000))

    # Inherited density-conversion constant used by both representatives.
    check("ordinary row conversion factor", upper/(upper-alpha), "=", F(16))
    check("scalar conversion rational comparison", F(16*61**2-15*63**2), "=", F(1))
    check("scalar conversion factor below sixteen", F(63, 4), "<", F(16))

    result = {
        "description": "Exact rational arithmetic for row-cost-refinement.md",
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "Python standard-library Fraction; no floating-point check",
        "scope": "Finite constants only; analytic source, interpolation, and phase proofs remain separate.",
        "new_source_integral_count": 0,
        "exp_positive_sum_degree": 12,
        "strict_row_margin": str(F(47, 1000)),
        "strict_scalar_margin": str(F(69, 625)),
        "check_count": len(checks),
        "checks": checks,
        "all_passed": True,
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"Passed {len(checks)} exact comparisons; wrote {args.output}")


if __name__ == "__main__":
    main()
