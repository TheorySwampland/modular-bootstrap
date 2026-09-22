#!/usr/bin/env python3
"""Certify finite direct-field approximation errors without evaluating the field.

Run with uv run --no-project --with python-flint==0.9.0 python -B <script>.
Only exact integers and Arb elementary arithmetic are used. No quadrature,
Kloosterman sum, source coefficient, matrix, or inverse seed is evaluated.
"""
import argparse
import hashlib
import json
from math import factorial
from pathlib import Path
import platform
import time

import flint
from flint import arb, ctx


UNIT = Path(__file__).resolve().parents[1]
MANIFEST = {
    "field_error_theorem": ("output/row-field-evaluation.md", "71b59234beb81f2a3e77fbc724851d2c73c8f4d047e2327b22fc8aa7746f6f5c"),
    "row_profile": ("output/row-polynomial-cost.md", "371e2ab1f389dc1e3d9b86ab842ff6deb9f9e3ae8e15b2c50250a57367f68ea9"),
    "regular_kernel": ("output/row-kernel-residual.md", "95220a4f3ba02f1378c8e543ff0963c6336d921807062906504660a99582643f"),
    "canonical_kernel": ("output/concentration-transfer.md", "e4a6e356b124d0d5a48946a10468802ca2fdd9d66476d2ee499e596d1f621b83"),
    "denominator_one_source": ("output/physical-cost-gram.md", "700d796dd8d3e34daea8ef38504dc46e5fccdefed87a875edf8fcd81dda80adf"),
    "actual_vacuum_bound": ("input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md", "693164d0e913ceb18945d403587c750851ce240f2785e285b18798c5f3f95da4"),
}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ball_data(value):
    require(value.is_finite(), "A nonfinite ball cannot enter the certificate.")
    return {"enclosure": value.str(ctx.dps+20, more=True),
            "internal_relative_accuracy_bits": int(value.rel_accuracy_bits())}


def load_dependencies():
    records = {}
    for key, (relative, expected) in MANIFEST.items():
        path = UNIT/relative
        require(path.is_file(), f"Missing dependency: {relative}")
        require(digest(path) == expected, f"Analytic dependency checksum mismatch: {key}")
        records[key] = {"path": relative, "sha256": expected}
    return records


def finite_case(a_int, variant):
    a = arb(a_int)
    pi = arb.pi()
    kappa, beta, gamma = arb(1)/10, arb(1)/5, arb(1)/4
    alpha, upper = arb(9)/40, arb(6)/25
    b, cut_c, energy_u = kappa*a, gamma*a, upper*a
    ordinary = variant == "ordinary"
    degree_l = a_int//(4 if ordinary else 8)
    denominator_cutoff = 256 if ordinary else 2048
    p = degree_l+1
    scalar_degree = degree_l if ordinary else 2*degree_l+1

    require(a_int >= 100 and b >= 2, "The finite source/geometry premises are not met.")
    require(alpha > beta+kappa**2/(4*beta) and upper < gamma and alpha > kappa,
            "The uniform correction shell is not strictly physical/protected.")
    tail_monotonicity_margin = 2*pi*(upper-kappa)/kappa.sqrt()-arb(p)/a
    require(tail_monotonicity_margin > 0, "Tail source-endpoint monotonicity failed.")
    energy_monotonicity_margin = (pi/kappa.sqrt()
                                 -(arb(degree_l)/a)/((alpha-kappa)*(upper-kappa)).sqrt())
    require(energy_monotonicity_margin > 0, "Energy projection endpoint monotonicity failed.")
    scalar_monotonicity_margin = (2*pi-(arb(scalar_degree)/a)
        /((alpha.sqrt()-kappa.sqrt())*(upper.sqrt()-kappa.sqrt())).sqrt())
    if not ordinary:
        require(scalar_monotonicity_margin > 0, "Scalar projection endpoint monotonicity failed.")

    rho_energy = ((alpha+upper-2*kappa+2*((alpha-kappa)*(upper-kappa)).sqrt())
                  /(upper-alpha))
    rho_scalar = ((alpha.sqrt()+upper.sqrt()-2*kappa.sqrt()
                   +2*((alpha.sqrt()-kappa.sqrt())*(upper.sqrt()-kappa.sqrt())).sqrt())
                  /(upper.sqrt()-alpha.sqrt()))
    require(rho_energy > 1 and rho_scalar > 1, "An exterior factor is invalid.")
    energy_projection = (degree_l+1)**2*rho_energy**degree_l
    scalar_projection = ((2*degree_l+2)**2*rho_scalar**(2*degree_l+1))
    if ordinary:
        projection_bound = energy_projection
        projection_choice = "energy"
    elif scalar_projection > energy_projection:
        projection_bound = scalar_projection
        projection_choice = "scalar_sqrt"
    elif energy_projection > scalar_projection:
        projection_bound = energy_projection
        projection_choice = "energy"
    else:
        raise ArithmeticError("The endpoint maximum is not resolved at this precision.")

    # Eq. (17), at the largest shaped-band output energy e=2C.
    tail_point = (33*a**3*(4*pi*kappa.sqrt()*a).exp()
                  *(16*pi**2*(2*cut_c)*(energy_u-b))**p
                  /(factorial(2*p)*(2*p-1)*arb(denominator_cutoff)**(2*p-1)))
    tail_hilbert = (6*cut_c).sqrt()*tail_point

    # Eq. (42a): this is the explicit UPPER mass bound, not the exact mass.
    source_mass_upper = 1536*a*b**2*(2*pi*(a*b).sqrt()).exp()
    source_hilbert = ((8*pi**4/3)*energy_u*arb(24).sqrt()*cut_c*cut_c.sqrt()
                      *source_mass_upper*(1+projection_bound))
    error_sum = tail_hilbert+source_hilbert
    reference_scale = (pi*a).exp()
    normalized_tail = tail_hilbert/reference_scale
    normalized_source = source_hilbert/reference_scale
    normalized_sum = error_sum/reference_scale
    requested_fraction = arb(1)/100
    simple_ceiling = arb(2)*arb(10)**(-25 if ordinary else -15)
    require(error_sum > 0 and normalized_sum < requested_fraction,
            "The total error bound does not fit 0.01 exp(pi a).")
    # The short displayed ceilings are certified for the default a=400 only.
    simple_check = bool(normalized_sum < simple_ceiling)
    if a_int == 400:
        require(simple_check, "The default finite short-form bound failed.")

    return {
        "variant": variant,
        "parameters": {"a": a_int, "L": degree_l, "p": p,
                       "denominator_cutoff": denominator_cutoff,
                       "scalar_coordinate": "E" if ordinary else "sqrt(E)",
                       "scalar_degree": scalar_degree, "kappa": "1/10",
                       "beta": "1/5", "gamma": "1/4", "shell": ["9/40", "6/25"]},
        "certified_error_object": "Q_C F - V_(1,D)" if ordinary else "R_C F - V_(1,D)",
        "full_R_direct_field_error_certified": not ordinary,
        "scalar_rank_term_status": "not covered" if ordinary else "identically zero by the matched scalar sqrt moment",
        "center_evaluated": False,
        "source_and_interpolant_both_use_actual_source": True,
        "endpoint_checks": {
            "tail_monotonicity_margin": ball_data(tail_monotonicity_margin),
            "energy_monotonicity_margin": ball_data(energy_monotonicity_margin),
            "scalar_monotonicity_margin": ball_data(scalar_monotonicity_margin) if not ordinary else None,
            "physical_shell_check": True},
        "rho_energy_at_kappa": ball_data(rho_energy),
        "rho_scalar_at_sqrt_kappa": ball_data(rho_scalar),
        "energy_projection_bound": ball_data(energy_projection),
        "scalar_projection_bound": ball_data(scalar_projection) if not ordinary else None,
        "chosen_projection_bound": projection_choice,
        "source_remainder_mass_upper": ball_data(source_mass_upper),
        "tail_pointwise_bound_at_2C": ball_data(tail_point),
        "tail_hilbert_bound": ball_data(tail_hilbert),
        "source_hilbert_bound": ball_data(source_hilbert),
        "total_hilbert_error_bound": ball_data(error_sum),
        "reference_scale_exp_pi_a": ball_data(reference_scale),
        "normalized_tail_bound": ball_data(normalized_tail),
        "normalized_source_bound": ball_data(normalized_source),
        "normalized_total_bound": ball_data(normalized_sum),
        "requested_fraction": "1/100",
        "fraction_margin": ball_data(requested_fraction-normalized_sum),
        "below_reference_scale": bool(normalized_sum < 1),
        "below_requested_fraction": True,
        "simple_normalized_ceiling": "2e-25" if ordinary else "2e-15",
        "below_simple_ceiling": simple_check,
        "log_error_bound_minus_pi_a": ball_data(error_sum.log()-pi*a),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", type=int, default=400)
    parser.add_argument("--bits", type=int, default=512)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("row-field-error-certificate.json"))
    args = parser.parse_args()
    require(flint.__version__ == "0.9.0" and flint.__FLINT_VERSION__ == "3.6.0",
            "Use python-flint==0.9.0 with FLINT 3.6.0.")
    require(args.bits >= 256, "Use at least 256-bit Arb precision.")
    require(not args.replay or args.replay.resolve() != args.output.resolve(),
            "A replay must not overwrite its input.")
    ctx.prec = args.bits
    ctx.threads = 1
    started = time.monotonic()
    dependencies = load_dependencies()
    cases = {variant: finite_case(args.a, variant) for variant in ("ordinary", "sqrt")}
    result = {
        "format_version": 1,
        "scope": "Finite upper bound on the actual-source direct-field error relative to the exact unevaluated finite-denominator denominator-one center; not a computed field, inverse response, finite energy, threshold, or spectrum certificate",
        "dependency": {"python": platform.python_version(), "python_flint": flint.__version__,
                       "flint": flint.__FLINT_VERSION__, "precision_bits": args.bits, "threads": 1},
        "input": dependencies,
        "verifier_sha256": digest(Path(__file__).resolve()),
        "serialization": "Arb outward decimal balls at ctx.dps+20 digits. Bound fields enclose analytical bound expressions, not unknown exact error norms; comparisons use the complete balls.",
        "formula": {
            "tail": "sqrt(6C) * 33 a^3 exp(4 pi sqrt(kappa) a) [16 pi^2 (2C)(U-b)]^p / ((2p)! (2p-1) D^(2p-1))",
            "source": "(8 pi^4/3) U sqrt(24) C^(3/2) * [1536 a b^2 exp(2 pi sqrt(a b))] * (1+B_a)",
            "total": "tail + source",
            "reference": "exp(pi a), used only as a reference scale"},
        "analytic_premises": [
            "Exact correlated source-minus-Legendre-projection identity and real Rolle denominator-tail theorem",
            "V5 actual vacuum bound and V2/V6 actual-minus-denominator-one source bound, including nonzero-spin continued central uncertainty",
            "Physical endpoint monotonicity and complete shaped-band Hilbert conversion, retaining the scalar origin",
            "The scalar sqrt variant annihilates the rank term; the ordinary variant certifies Q only",
            "The finite-denominator center V_(1,D) is not evaluated; additional numerical evaluation errors would have to be included separately"],
        "source_continued_central_uncertainty_included": True,
        "arbitrary_accuracy_actual_source_evaluation_claimed": False,
        "center_evaluated": False,
        "finite_energy_certified": False,
        "inverse_estimate_used": False,
        "new_integral_count": 0, "matrix_operation_count": 0,
        "finite_kloosterman_evaluation_count": 0,
        "case": cases,
        "elapsed_seconds": time.monotonic()-started,
    }
    if args.replay:
        previous = json.loads(args.replay.read_text())
        require(previous["format_version"] == result["format_version"], "Replay format mismatch.")
        require(previous["verifier_sha256"] == result["verifier_sha256"], "Replay verifier mismatch.")
        require(previous["input"] == result["input"], "Replay dependency mismatch.")
        for name, case in cases.items():
            old = previous["case"][name]
            require(old["parameters"] == case["parameters"], "Replay parameter mismatch.")
            for key in ("tail_hilbert_bound", "source_hilbert_bound", "total_hilbert_error_bound",
                        "normalized_tail_bound", "normalized_source_bound", "normalized_total_bound"):
                require(arb(old[key]["enclosure"]).overlaps(arb(case[key]["enclosure"])),
                        f"Replay enclosure mismatch: {name}/{key}")
        result["replay_source"] = {"path": str(args.replay), "sha256": digest(args.replay)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("Finite row direct-field error certificate: PASS; new integrals: 0")
    for name, case in cases.items():
        print(name, "normalized total error bound:",
              arb(case["normalized_total_bound"]["enclosure"]).str(24))
    print("certificate:", args.output)


if __name__ == "__main__":
    main()
