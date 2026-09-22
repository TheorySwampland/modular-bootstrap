#!/usr/bin/env python3
"""One scalar point for the ordinary degree-50 profile with its exact rank lift.

uv run --no-project --with python-flint==0.9.0 python -B <script>
Imports the frozen scalar pilot's polynomial helpers; no quadrature or inverse.
"""
import argparse
import importlib.util
import json
from math import factorial
from pathlib import Path
import platform
import time

import flint
from flint import arb, arb_poly, ctx


UNIT = Path(__file__).resolve().parents[1]
HELPER = UNIT/"output/scalar-field-pilot.py"
spec = importlib.util.spec_from_file_location("frozen_scalar_pilot", HELPER)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
require, data, positive_data = old.require, old.data, old.positive_data
DEPENDENCIES = [
    "output/scalar-field-pilot.py",
    "output/scalar-row-field.md",
    "output/row-rank-lift.md",
    "output/row-rank-field.md",
    "output/row-field-evaluation.md",
    "output/row-polynomial-cost.md",
    "output/row-cost-refinement.md",
    "input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md",
]


def integral(poly, left, right):
    primitive = poly.integral()
    return primitive(right)-primitive(left)


def half_integral(poly, left, right):
    """Integral poly(x)*sqrt(x) dx; every exponent is an exact half-integer."""
    lo, hi = left*left.sqrt(), right*right.sqrt()
    total = arb(0)
    for r, coefficient in enumerate(poly.coeffs()):
        total += 2*coefficient*(hi-lo)/(2*r+3)
        lo *= left
        hi *= right
    return total


def sqrt_projection(left, right, degree):
    c, h = (left+right)/2, (right-left)/2
    to_shell = arb_poly([-c/h, 1/h])
    projection = arb_poly([0])
    coefficient = []
    for k, legendre in enumerate(old.legendre(degree)):
        pk = legendre(to_shell)
        ck = (2*k+1)*half_integral(pk, left, right)/(right-left)
        coefficient.append(ck)
        projection += ck*pk
    # Orthogonal residual norm, avoiding its ill-conditioned monomial square.
    norm = (right*right-left*left)/2-(right-left)*sum(
        (ck*ck/(2*k+1) for k, ck in enumerate(coefficient)), arb(0))
    require(norm > 0, "The rank residual norm is not certified positive")
    rstar = 1/(arb(31)+arb(960).sqrt())
    n = degree+1
    lower = (arb(25)/384)*h*h*rstar**(2*n)/n**3
    require(norm > lower, "Canonical residual-norm lower bound failed")
    alternative = (right*right-left*left)/2-half_integral(projection, left, right)
    require(norm.overlaps(alternative), "Two residual-norm formulas disagree")
    # Actual orthogonality, including the ordinary scalar mass condition.
    for k in range(degree+1):
        monomial = arb_poly([0]*k+[1])
        error = half_integral(monomial, left, right)-integral(projection*monomial, left, right)
        require(error.contains(0), f"Rank residual is not orthogonal at degree {k}")
    return projection, norm, lower, coefficient


def error_bound(a, b, e, cutoff, n, pa, pap):
    pi, u = arb.pi(), arb(24)
    alpha, v, kappa = arb(9)/40, arb(6)/25, arb(1)/10
    scale = pi*(a.sqrt()+(a-2).sqrt())
    small = 2*pi*pi/scale
    ts, eps = [], []
    for value, degree in [(scale, pa), (small, pap)]:
        t = value*(2*b).sqrt()
        ratio = t*t/((2*degree+4)*(2*degree+5))
        require(ratio < 1, "Source tail ratio is not below one")
        ts.append(t)
        eps.append(t**(2*degree+2)/factorial(2*degree+3)/(1-ratio))
    product_error = (2*eps[0]*(ts[0]+2*ts[1]).exp()
                     +2*eps[1]*(2*ts[0]+ts[1]).exp())
    # New augmented evaluation norm, not the old sqrt-polynomial projection norm.
    # |phi(t)| sqrt(|I|)/sqrt(N_L) <= 192 sqrt(3) N rho(t)^N.
    require(1+192*arb(3).sqrt() < 334, "Augmented evaluation constant failed")
    lam = 334*n*n*arb(62)**n
    m = cutoff+1
    d = arb(2*m).zeta()*(16*pi*pi*e)**m/factorial(2*m)
    w_bound = (8*pi**4/3)*e*(b+u*lam)+d*(b**m+u**m*lam)
    mass = b*b/2
    for j in range(1, 10):
        jj = arb(j)
        mass += b*(b*b-jj*jj).sqrt()-jj*jj*(b/jj).acosh()
    source_poly_error = 32*pi**4*mass*product_error*w_bound
    q1_mass = 32*pi**4*mass*(2*(scale+small)*b.sqrt()).exp()
    taylor_error = d*q1_mass*(b**m+u**m*lam)

    # The actual-minus-q1 source has numerator <=512*a*t*exp(2*pi*sqrt(a*t)).
    # Keep its phase with rho(t)^N before taking the source endpoint.
    rho = (alpha+v-2*kappa+2*((alpha-kappa)*(v-kappa)).sqrt())/(v-alpha)
    margin = pi/kappa.sqrt()-(arb(n)/a)/((alpha-kappa)*(v-kappa)).sqrt()
    require(margin > 0, "New augmented q1-source phase is not increasing")
    endpoint_lam = 334*n*n*rho**n
    source_error = (8*pi**4/3)*e*1536*a*b*b*(2*pi*(a*b).sqrt()).exp()*(b+u*endpoint_lam)
    return {
        "sinhc_product_uniform_error": product_error,
        "finite_source_polynomial_error": source_poly_error,
        "all_denominator_field_Taylor_error": taylor_error,
        "actual_minus_q1_complete_field_error": source_error,
        "augmented_projection_bound_complete_source": lam,
        "augmented_projection_bound_source_endpoint": endpoint_lam,
        "q1_source_endpoint_derivative_margin": margin,
        "finite_residual_supremum_bound": w_bound,
        "q1_source_mass_bound": q1_mass,
        "source_weight_mass": mass,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=4096)
    parser.add_argument("--cutoff", type=int, default=800)
    parser.add_argument("--source-order", type=int, default=600)
    parser.add_argument("--small-source-order", type=int, default=120)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("scalar-rank-pilot.json"))
    args = parser.parse_args()
    require(flint.__version__ == "0.9.0" and flint.__FLINT_VERSION__ == "3.6.0", "Use the recorded FLINT version")
    require(args.bits >= 2048 and args.cutoff >= 50, "Unsupported precision/cutoff")
    require(not args.replay or args.replay.resolve() != args.output.resolve(),
            "A replay must not overwrite its input")
    ctx.prec, ctx.threads = args.bits, 1
    started = time.monotonic()
    a, b, e, u, l, n = arb(100), arb(10), arb(25), arb(24), 50, 51
    left, right = arb(9)/4, arb(12)/5
    checks = old.self_check()
    projection_sqrt, rank_norm, rank_lower, sqrt_coeff = sqrt_projection(left, right, l)
    checks["rank_residual_51_orthogonality_equations"] = True
    checks["rank_residual_two_norm_formulas_and_canonical_lower_bound"] = True
    print("Finite algebra and rank projection self-check: PASS", flush=True)
    print("scaled rank residual norm:", rank_norm.str(18), flush=True)
    scale = arb.pi()*(a.sqrt()+(a-2).sqrt())
    small = 2*arb.pi()**2/scale
    chi = old.sinhc_poly(scale*scale*b, args.source_order)*old.sinhc_poly(small*small*b, args.small_source_order)
    reciprocal_odd = [None]+[1/arb(2*k+1).zeta() for k in range(1, args.cutoff+1)]
    even = [None]+[arb(2*k).zeta() for k in range(1, args.cutoff+1)]
    total, rows = arb(0), []
    rank_pair = None
    for j in range(10):
        row_started = time.monotonic()
        weights = old.arithmetic_weights(j, args.cutoff, reciprocal_odd, even)
        kernel = old.kernel_polynomial(j, b, e, args.cutoff, l, weights)
        projected = old.project(kernel, left, right, l)
        residual = kernel-projected
        row_extra = {}
        if j == 0:
            # Scale factors sqrt(b) in phi and b^2 in its norm cancel in Xi.
            # <K,phi> = <K-Pi K,sqrt(x)>.
            pairing = half_integral(residual, left, right)
            independent_pairing = half_integral(kernel, left, right)-integral(kernel*projection_sqrt, left, right)
            require(pairing.overlaps(independent_pairing), "Two augmented projection pairings disagree")
            rank_pair = pairing/rank_norm
            y = arb_poly([0, 1])
            residual = residual(y*y)-(y-projection_sqrt(y*y))*rank_pair
            row_extra = {"kernel_rank_pairing": data(pairing),
                         "augmented_projection_coefficient": data(rank_pair)}
        source = old.source_polynomial(chi, j, b)
        value = -old.pair(residual*source, arb(j)/b)
        total += (1 if j == 0 else 2)*value
        require(value.rel_accuracy_bits() >= 128, "Insufficient row accuracy")
        rows.append({"J_abs": j, "multiplicity": 1 if j == 0 else 2,
                     "value_single_signed_row": data(value),
                     "source_polynomial_degree": source.degree(),
                     "residual_polynomial_degree": residual.degree(),
                     "elapsed_seconds": time.monotonic()-row_started, **row_extra})
        print("row", j, "value", value.str(18), "accuracy bits", value.rel_accuracy_bits(),
              "seconds", round(time.monotonic()-row_started, 3), flush=True)
    bound = error_bound(a, b, e, args.cutoff, n, args.source_order, args.small_source_order)
    numerical = bound["finite_source_polynomial_error"]+bound["all_denominator_field_Taylor_error"]
    q1_field = total+arb(0, numerical.upper())
    actual_field = total+arb(0, (numerical+bound["actual_minus_q1_complete_field_error"]).upper())
    reference = (arb.pi()*a).exp()
    require(total.rel_accuracy_bits() >= 128, "Insufficient center accuracy")

    # Optional derivative-to-norm implication, conditional only on a positive point.
    # Both source and output are the ACTUAL rank-lifted profile here.
    rho = (arb(53)+20*arb(7).sqrt())/3
    source_exp = (4*arb.pi()*(a*b).sqrt()).exp()
    ordinary = 1760*a*a*n*n*rho**l*source_exp
    lift = 64880640*a*a*arb(n)*arb(n).sqrt()*rho**n*source_exp
    shell_mass = 3*(arb(6)/25)**2*a/(arb(1)/5)
    actual_tv = 3300*a*b*b*source_exp+shell_mass*(ordinary+lift)
    slope = 8*arb.pi()**2*arb(2).zeta()*u*actual_tv
    norm_result = {"actual_profile_TV_upper": positive_data(actual_tv),
                   "scalar_field_derivative_upper": positive_data(slope)}
    if actual_field > 0 or actual_field < 0:
        absolute_lower = abs(actual_field).lower()
        width = (absolute_lower/(2*slope.upper())).lower()
        if width > e/2:
            width = e/2
        require(width > 0 and width <= e/2, "Invalid finite norm interval")
        norm_lower = absolute_lower/2*(width/e).sqrt()
        norm_result.update({
            "point_absolute_lower": positive_data(absolute_lower),
            "interval_width": positive_data(width),
            "scalar_Hilbert_norm_lower": positive_data(norm_lower),
            "norm_lower_divided_by_exp_pi_a": positive_data(norm_lower/reference),
            "log_norm_lower_minus_pi_a": data(norm_lower.log()-arb.pi()*a),
            "norm_exceeds_exp_pi_a": bool(norm_lower > reference)})
    result = {
        "format_version": 1,
        "scope": "Single scalar direct-field point for the ordinary L=50 profile plus its exact scalar rank lift, with actual-source enclosure and a finite derivative-to-norm diagnostic; no inverse-energy or asymptotic conclusion.",
        "parameters": {"a": 100, "b": 10, "C": 25, "output_e": 25, "output_J": 0,
                       "ordinary_degree_all_rows": l, "additional_scalar_basis": "sqrt(E)",
                       "N": n, "shell": ["45/2", "24"], "M": args.cutoff,
                       "sinhc_orders": [args.source_order, args.small_source_order],
                       "evaluated_absolute_J": list(range(10)), "endpoint_rows_10": "zero continuous mass"},
        "arithmetic": {"python": platform.python_version(), "python_flint": flint.__version__,
                       "FLINT": flint.__FLINT_VERSION__, "bits": args.bits, "threads": 1,
                       "serialization": "Outward Arb balls; analytic radii enlarged with their upper endpoints."},
        "script_sha256": old.digest(Path(__file__).resolve()),
        "input": {name: old.digest(UNIT/name) for name in DEPENDENCIES},
        "self_check": checks,
        "scaled_rank_residual_norm": positive_data(rank_norm),
        "scaled_rank_residual_norm_lower_bound": positive_data(rank_lower),
        "rank_residual_coordinate": "psi(x)=sqrt(x)-Pi_50 sqrt(x), x=E/b; N_physical=b^2*integral psi^2 dx",
        "row": rows,
        "finite_polynomial_center": data(total, 320),
        "finite_center_arithmetic_radius": positive_data(total.rad()),
        "analytic_bound": {key: positive_data(value) for key, value in bound.items()},
        "complete_q1_field": data(q1_field, 320),
        "actual_source_field": data(actual_field),
        "actual_field_divided_by_exp_pi_a": data(actual_field/reference),
        "finite_norm_diagnostic": norm_result,
        "quadrature_count": 0, "Kloosterman_sum_count": 0, "matrix_count": 0,
        "rank_overlap_actual_and_q1": "exactly zero by the augmented projection",
        "inverse_energy_claimed": False, "asymptotic_failure_claimed": False,
        "elapsed_seconds": time.monotonic()-started,
    }
    if args.replay:
        previous = json.loads(args.replay.read_text())
        require(previous["script_sha256"] == result["script_sha256"], "Replay script mismatch")
        require(previous["input"] == result["input"], "Replay input mismatch")
        require(previous["parameters"] == result["parameters"], "Replay parameter mismatch")
        require(previous["arithmetic"]["bits"] <= args.bits, "Replay precision decreased")
        checked = []
        for key in ("scaled_rank_residual_norm", "scaled_rank_residual_norm_lower_bound",
                    "finite_polynomial_center", "complete_q1_field", "actual_source_field",
                    "actual_field_divided_by_exp_pi_a"):
            require(arb(previous[key]["ball"]).overlaps(arb(result[key]["ball"])),
                    f"Replay enclosure mismatch: {key}")
            checked.append(key)
        for key, value in result["analytic_bound"].items():
            require(arb(previous["analytic_bound"][key]["ball"]).overlaps(arb(value["ball"])),
                    f"Replay bound mismatch: {key}")
            checked.append("analytic_bound/"+key)
        require(len(previous["row"]) == len(rows), "Replay row count mismatch")
        for first, second in zip(previous["row"], rows):
            require(first["J_abs"] == second["J_abs"]
                    and arb(first["value_single_signed_row"]["ball"]).overlaps(
                        arb(second["value_single_signed_row"]["ball"])), "Replay row mismatch")
            checked.append("row/"+str(second["J_abs"]))
        if "scalar_Hilbert_norm_lower" in norm_result:
            require(arb(previous["finite_norm_diagnostic"]["scalar_Hilbert_norm_lower"]["ball"]).overlaps(
                        arb(norm_result["scalar_Hilbert_norm_lower"]["ball"])), "Replay norm bound mismatch")
            checked.append("finite_norm_diagnostic/scalar_Hilbert_norm_lower")
        result["replay"] = {"source": str(args.replay), "sha256": old.digest(args.replay),
                            "overlap_check": checked, "passed": True}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("q1 complete scalar point:", q1_field.str(30), flush=True)
    print("actual complete scalar point:", actual_field.str(30), flush=True)
    print("actual point / exp(pi a):", (actual_field/reference).str(30), flush=True)
    if "scalar_Hilbert_norm_lower" in norm_result:
        print("norm lower / exp(pi a):", norm_result["norm_lower_divided_by_exp_pi_a"]["ball"], flush=True)
    print("certificate:", args.output, flush=True)


if __name__ == "__main__":
    main()
