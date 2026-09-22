#!/usr/bin/env python3
"""One certified scalar direct-field point, using finite polynomial source integrals.

uv run --no-project --with python-flint==0.9.0 python -B <script> [--check-only]
No quadrature, denominator cutoff, Kloosterman matrix, or inverse is evaluated.
"""
import argparse
import hashlib
import json
from math import factorial
from pathlib import Path
import platform
import time

import flint
from flint import arb, arb_poly, ctx, fmpq, fmpq_poly


UNIT = Path(__file__).resolve().parents[1]
DEPENDENCIES = [
    "output/scalar-row-field.md",
    "output/row-field-evaluation.md",
    "output/row-polynomial-cost.md",
    "output/physical-cost-gram.md",
    "input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md",
]


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def data(x, digits=60):
    require(x.is_finite(), "Nonfinite ball")
    return {"ball": x.str(digits, more=True),
            "relative_accuracy_bits": int(x.rel_accuracy_bits())}


def positive_data(x):
    require(x > 0, "Expected a strictly positive bound")
    return {**data(x), "natural_log": data(x.log())}


def legendre(degree):
    x = arb_poly([0, 1])
    ps = [arb_poly([1])]
    if degree:
        ps.append(x)
    for k in range(1, degree):
        ps.append(((2*k+1)*x*ps[-1]-k*ps[-2])*(arb(1)/(k+1)))
    return ps


def integrate_symmetric(poly):
    return sum((2*poly[k]/(k+1) for k in range(0, poly.length(), 2)), arb(0))


def project(poly, left, right, degree):
    """Lebesgue Legendre projection, returned in the original coordinate."""
    c, h = (left+right)/2, (right-left)/2
    shell_poly = poly(arb_poly([c, h]))
    inverse_affine = arb_poly([-c/h, 1/h])
    result = arb_poly([0])
    for k, pk in enumerate(legendre(degree)):
        coefficient = (2*k+1)*integrate_symmetric(shell_poly*pk)/2
        result += coefficient*pk(inverse_affine)
    return result


def moment_table(k, degree):
    """I_r = integral_k^1 x^r/sqrt(x^2-k^2) dx for positive k."""
    require(k > 0 and k < 1, "Nonzero-row source interval required")
    root = (1-k*k).sqrt()
    values = [(1/k).acosh()]
    if degree:
        values.append(root)
    for r in range(2, degree+1):
        values.append(root/r+(r-1)*k*k*values[r-2]/r)
    return values


def pair(poly, k):
    if k == 0:
        # Coordinate y=sqrt(E/b), dE/E=2dy/y; numerator starts at y^4.
        require(poly[0].is_zero(), "Scalar integrand lost its exact zero at the origin")
        return sum((2*poly[r]/r for r in range(1, poly.length())), arb(0))
    moments = moment_table(k, poly.degree())
    return sum((coefficient*moments[r]
                for r, coefficient in enumerate(poly.coeffs())), arb(0))


def sinhc_poly(squared_scale, degree):
    coefficients = [arb(1)]
    for k in range(1, degree+1):
        coefficients.append(coefficients[-1]*squared_scale/((2*k)*(2*k+1)))
    return arb_poly(coefficients)


def source_polynomial(chi, j, b):
    x = arb_poly([0, 1])
    if j == 0:
        # E=b*y^2; q1=32*pi^4*b^2*y^4*chi(b*y^2)^2.
        return 32*arb.pi()**4*b*b*chi(x*x)**2*(x**4)
    k = arb(j)/b
    return 32*arb.pi()**4*b*b*(x*x-k*k)*chi(x+k)*chi(x-k)


def arithmetic_weights(j, cutoff, reciprocal_zeta_odd, zeta_even):
    if j == 0:
        return [None]+[zeta_even[n]*reciprocal_zeta_odd[n]
                       for n in range(1, cutoff+1)]
    divisors = [d for d in range(1, j+1) if j % d == 0]
    return [None]+[sum((arb(d)**(-2*n) for d in divisors), arb(0))
                   *reciprocal_zeta_odd[n] for n in range(1, cutoff+1)]


def kernel_polynomial(j, b, e, cutoff, matched_degree, weights):
    """Polynomial in x=E/b. Terms through matched_degree are exactly omitted."""
    x = arb_poly([0, 1])
    previous, current = arb_poly([1]), x
    result = arb_poly([0])
    coefficient = arb(2)
    k2 = (arb(j)/b)**2
    base = -8*arb.pi()**2*e*b
    for n in range(1, cutoff+1):
        coefficient *= base/((2*n-1)*(2*n))
        if n > matched_degree:
            result += coefficient*weights[n]*current
        previous, current = current, 2*x*current-k2*previous
    return result


def self_check():
    checks = {}
    # Independent exact coefficient formula from product-to-sum, expanded in J.
    x = fmpq_poly([0, 1])
    for j in range(4):
        previous, current = fmpq_poly([1]), x
        for n in range(1, 13):
            direct = fmpq_poly([0])
            for h in range(n//2+1):
                choose = factorial(n)//(factorial(2*h)*factorial(n-2*h))
                direct += choose*x**(n-2*h)*(x*x-j*j)**h
            require(current == direct, "Chebyshev/product-to-sum identity failed")
            previous, current = current, 2*x*current-j*j*previous
    checks["exact_Chebyshev_identity_48_cases"] = True
    # Projection is independently checked on each coordinate's full matched basis.
    tolerance = arb(2)**(-ctx.prec//2)
    for degree, left, right in [(4, arb(9)/4, arb(12)/5),
                                (5, (arb(9)/4).sqrt(), (arb(12)/5).sqrt())]:
        for r in range(degree+1):
            monomial = arb_poly([0]*r+[1])
            error = project(monomial, left, right, degree)-monomial
            require(all(c.contains(0) and abs(c) < tolerance for c in error.coeffs()),
                    "Matched monomial projection is not reproduced")
    checks["energy_and_sqrt_projection_reproduction"] = True
    # Integration recurrence checked against endpoint antiderivatives for r=0,1,2.
    k = arb(3)/10
    moments = moment_table(k, 2)
    root = (1-k*k).sqrt()
    require((moments[2]-(root+k*k*(1/k).acosh())/2).contains(0),
            "Nonzero-row second moment failed")
    require(pair(arb_poly([0, 0, 0, 0, 1]), arb(0)) == arb(1)/2,
            "Scalar sqrt-coordinate measure normalization failed")
    checks["source_moment_measure_normalization"] = True
    # A finite polynomial source agrees with the direct finite sinhc factors.
    chi = sinhc_poly(arb(7), 6)*sinhc_poly(arb(1)/11, 3)
    t, b, j = arb(7)/10, arb(10), 3
    p = source_polynomial(chi, j, b)
    expected = 32*arb.pi()**4*b*b*(t*t-(arb(j)/b)**2)*chi(t+arb(j)/b)*chi(t-arb(j)/b)
    require((p(t)-expected).contains(0), "Finite source polynomial identity failed")
    checks["finite_source_polynomial_identity"] = True
    return checks


def analytic_error(a, b, e, cutoff, degree_l, pa, pap):
    pi = arb.pi()
    alpha, upper, kappa = arb(9)/40, arb(6)/25, arb(1)/10
    energy_u = upper*a
    scalar_degree = 2*degree_l+1
    scale_a = pi*(a.sqrt()+(a-2).sqrt())
    scale_ap = 2*pi*pi/scale_a
    ts, eps = [], []
    for scale, p in [(scale_a, pa), (scale_ap, pap)]:
        t = scale*(2*b).sqrt()
        ratio = t*t/((2*p+4)*(2*p+5))
        require(ratio < 1, "sinhc tail is not in its geometric regime")
        ts.append(t)
        eps.append(t**(2*p+2)/factorial(2*p+3)/(1-ratio))
    product_error = (2*eps[0]*(ts[0]+2*ts[1]).exp()
                     +2*eps[1]*(2*ts[0]+ts[1]).exp())

    # Uniform projection norm on the complete source interval.
    lam_e = (degree_l+1)**2*arb(62)**degree_l
    lam_s = (scalar_degree+1)**2*arb(124)**scalar_degree
    require(lam_s > lam_e, "Update explicit maximum selection")
    lam = lam_s
    m = cutoff+1
    kernel_tail_factor = arb(2*m).zeta()*(16*pi*pi*e)**m/factorial(2*m)
    w_bound = (8*pi**4/3)*e*(b+energy_u*lam)+kernel_tail_factor*(b**m+energy_u**m*lam)
    # Exact finite mass of (E^2-J^2) dω, including +/-J multiplicity.
    sqrt_mass = b*b/2
    require(b == 10, "This bounded pilot fixes b=10")
    for j in range(1, 10):
        jj = arb(j)
        sqrt_mass += b*(b*b-jj*jj).sqrt()-jj*jj*(b/jj).acosh()
    source_polynomial_error = 32*pi**4*sqrt_mass*product_error*w_bound

    # sinhc(x)<=exp(x), and sqrt(E+J)+sqrt(E-J)<=2*sqrt(b).
    # This q1 bound is independent of the signed actual-source envelope.
    q1_mass = 32*pi**4*sqrt_mass*(2*(scale_a+scale_ap)*b.sqrt()).exp()
    field_taylor_error = kernel_tail_factor*q1_mass*(b**m+energy_u**m*lam)

    rho_e = (alpha+upper-2*kappa+2*((alpha-kappa)*(upper-kappa)).sqrt())/(upper-alpha)
    rho_s = (alpha.sqrt()+upper.sqrt()-2*kappa.sqrt()
             +2*((alpha.sqrt()-kappa.sqrt())*(upper.sqrt()-kappa.sqrt())).sqrt())/(upper.sqrt()-alpha.sqrt())
    endpoint_e = (degree_l+1)**2*rho_e**degree_l
    endpoint_s = (scalar_degree+1)**2*rho_s**scalar_degree
    require(endpoint_s > endpoint_e, "Update endpoint maximum selection")
    require(pi/kappa.sqrt()-(arb(degree_l)/a)/((alpha-kappa)*(upper-kappa)).sqrt() > 0,
            "Energy source-endpoint monotonicity failed")
    require(2*pi-(arb(scalar_degree)/a)/((alpha.sqrt()-kappa.sqrt())*(upper.sqrt()-kappa.sqrt())).sqrt() > 0,
            "Scalar source-endpoint monotonicity failed")
    actual_source_error = ((8*pi**4/3)*e*energy_u
                           *1536*a*b*b*(2*pi*(a*b).sqrt()).exp()*(1+endpoint_s))
    return {
        "sinhc_product_uniform_error": product_error,
        "finite_source_polynomial_error": source_polynomial_error,
        "all_denominator_field_Taylor_error": field_taylor_error,
        "actual_minus_q1_complete_field_error": actual_source_error,
        "projection_bound_complete_source": lam,
        "projection_bound_source_endpoint": endpoint_s,
        "residual_polynomial_supremum_bound": w_bound,
        "q1_source_mass_bound": q1_mass,
        "source_weight_mass": sqrt_mass,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=4096)
    parser.add_argument("--cutoff", type=int, default=800)
    parser.add_argument("--source-order", type=int, default=600)
    parser.add_argument("--small-source-order", type=int, default=120)
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("scalar-field-pilot.json"))
    args = parser.parse_args()
    require(flint.__version__ == "0.9.0" and flint.__FLINT_VERSION__ == "3.6.0", "Use the recorded FLINT version")
    require(args.bits >= 512 and args.cutoff >= 12, "Unsupported diagnostic precision/cutoff")
    require(not args.replay or args.replay.resolve() != args.output.resolve(),
            "A replay must not overwrite its input certificate")
    ctx.prec, ctx.threads = args.bits, 1
    started = time.monotonic()
    checks = self_check()
    print("Finite algebra self-check: PASS", flush=True)
    if args.check_only:
        return

    a, b, e, degree_l = arb(100), arb(10), arb(25), 12
    scalar_degree = 25
    scales = arb.pi()*(a.sqrt()+(a-2).sqrt())
    small_scale = 2*arb.pi()**2/scales
    chi = sinhc_poly(scales*scales*b, args.source_order)*sinhc_poly(small_scale*small_scale*b, args.small_source_order)
    reciprocal_zeta_odd = [None]+[1/arb(2*n+1).zeta() for n in range(1, args.cutoff+1)]
    zeta_even = [None]+[arb(2*n).zeta() for n in range(1, args.cutoff+1)]
    print("Source polynomial and arithmetic weights ready", flush=True)
    row_records, total = [], arb(0)
    for j in range(10):
        row_started = time.monotonic()
        weights = arithmetic_weights(j, args.cutoff, reciprocal_zeta_odd, zeta_even)
        kernel = kernel_polynomial(j, b, e, args.cutoff, degree_l, weights)
        if j == 0:
            kernel = kernel(arb_poly([0, 0, 1]))
            projection = project(kernel, (arb(9)/4).sqrt(), (arb(12)/5).sqrt(), scalar_degree)
        else:
            projection = project(kernel, arb(9)/4, arb(12)/5, degree_l)
        residual = kernel-projection
        source = source_polynomial(chi, j, b)
        value = -pair(residual*source, arb(j)/b)
        multiplicity = 1 if j == 0 else 2
        total += multiplicity*value
        require(value.is_finite(), "Nonfinite row result")
        row_records.append({"J_abs": j, "multiplicity": multiplicity,
                            "source_polynomial_degree": source.degree(),
                            "residual_polynomial_degree": residual.degree(),
                            "value_single_signed_row": data(value),
                            "elapsed_seconds": time.monotonic()-row_started})
        print("row", j, "value", value.str(18), "accuracy bits", value.rel_accuracy_bits(),
              "seconds", round(time.monotonic()-row_started, 3), flush=True)

    bounds = analytic_error(a, b, e, args.cutoff, degree_l, args.source_order, args.small_source_order)
    q1_truncation = bounds["finite_source_polynomial_error"]+bounds["all_denominator_field_Taylor_error"]
    actual_uncertainty = q1_truncation+bounds["actual_minus_q1_complete_field_error"]
    q1_enclosure = total+arb(0, q1_truncation.upper())
    actual_enclosure = total+arb(0, actual_uncertainty.upper())
    reference = (arb.pi()*a).exp()
    require(total.rel_accuracy_bits() >= 128, "Increase arithmetic precision for a useful center")
    require(actual_enclosure > arb(113)*arb(10)**193
            and actual_enclosure < arb(114)*arb(10)**193,
            "The advertised positive single-point enclosure is not established")

    # Optional finite norm consequence: use a separate global derivative bound,
    # not a constant rounding interval integrated through the scalar origin.
    energy_u, cut_c = arb(24), arb(25)
    source_exp = (4*arb.pi()*(a*b).sqrt()).exp()
    numerator_upper = 1760*a*a*(scalar_degree+1)**2*arb(124)**scalar_degree*source_exp
    shell_mass_upper = 3*(arb(6)/25)**2*a/(arb(1)/5)
    actual_tv_upper = 3300*a*b*b*source_exp+shell_mass_upper*numerator_upper
    slope_upper = 8*arb.pi()**2*arb(2).zeta()*energy_u*actual_tv_upper
    endpoint_lower = actual_enclosure.lower()
    width = (endpoint_lower/(2*slope_upper.upper())).lower()
    require(width > 0 and width < cut_c/2, "Resolve the width minimum explicitly")
    norm_lower = (endpoint_lower/2)*(width/cut_c).sqrt()
    require(norm_lower > reference, "The claimed finite norm comparison is not certified")
    norm_diagnostic = {
        "actual_source_plus_profile_TV_upper": positive_data(actual_tv_upper),
        "scalar_field_derivative_upper": positive_data(slope_upper),
        "point_value_lower": positive_data(endpoint_lower),
        "certified_interval_width": positive_data(width),
        "interval": "[C-width,C] with C=25; it stays away from the scalar origin",
        "scalar_Hilbert_norm_lower": positive_data(norm_lower),
        "log_norm_lower_minus_pi_a": data(norm_lower.log()-arb.pi()*a),
        "norm_lower_divided_by_exp_pi_a": positive_data(norm_lower/reference),
        "scalar_norm_exceeds_exp_pi_a": True,
        "proof": "|F'(e)|<=8*pi^2*zeta(2)*U*TV(f); F(C)>=A>0; width<=A/(2*slope); F>=A/2 on [C-width,C]; ||F_0||>=A/2*sqrt(width/C).",
        "scope": "A finite lower bound on the direct scalar field norm only; no inverse-energy or asymptotic conclusion.",
    }
    result = {
        "format_version": 1,
        "scope": "One scalar-output point of the direct R_C field of the square-root Legendre profile, plus a finite scalar norm lower bound from a separately proved derivative estimate; exact arithmetic denominator sum, denominator-one vacuum-source center with separate actual-source enclosure. No uniform upper bound, inverse response, energy, threshold, or spectrum certificate.",
        "parameters": {"a": 100, "b": 10, "C": 25, "output_e": 25, "output_J": 0,
                       "L": degree_l, "scalar_sqrt_degree": scalar_degree,
                       "shell_energy": ["45/2", "24"], "field_Taylor_cutoff": args.cutoff,
                       "sinhc_large_order": args.source_order, "sinhc_small_order": args.small_source_order,
                       "physical_source_J": [-10, 10], "evaluated_absolute_J": list(range(10)),
                       "endpoint_rows_plus_minus_10": "zero continuous source mass"},
        "arithmetic": {"python": platform.python_version(), "python_flint": flint.__version__,
                       "FLINT": flint.__FLINT_VERSION__, "precision_bits": args.bits,
                       "threads": 1, "serialization": "Outward Arb balls; analytical error bounds are separately enlarged using their upper endpoints."},
        "source_input": {name: digest(UNIT/name) for name in DEPENDENCIES},
        "script_sha256": digest(Path(__file__).resolve()),
        "self_check": checks,
        "row": row_records,
        "finite_polynomial_center": data(total, 320),
        "center_arithmetic_radius": positive_data(total.rad()),
        "analytic_bound": {key: positive_data(value) for key, value in bounds.items()},
        "complete_q1_source_field_enclosure": data(q1_enclosure, 320),
        "actual_source_field_enclosure": data(actual_enclosure),
        "reference_exp_pi_a": positive_data(reference),
        "normalized_q1_field": data(q1_enclosure/reference),
        "normalized_actual_field": data(actual_enclosure/reference),
        "actual_source_error_normalized": positive_data(bounds["actual_minus_q1_complete_field_error"]/reference),
        "finite_direct_norm_diagnostic": norm_diagnostic,
        "scalar_rank_correction": "exactly zero: scalar sqrt moment is matched",
        "quadrature_count": 0, "Kloosterman_sum_count": 0, "matrix_count": 0,
        "full_inverse_energy_claimed": False, "uniform_scalar_norm_upper_claimed": False,
        "scalar_norm_lower_bound_certified": True,
        "elapsed_seconds": time.monotonic()-started,
    }
    if args.replay:
        previous = json.loads(args.replay.read_text())
        require(previous["script_sha256"] == result["script_sha256"], "Replay script mismatch")
        require(previous["source_input"] == result["source_input"], "Replay analytic input mismatch")
        require(previous["parameters"] == result["parameters"], "Replay parameter mismatch")
        require(previous["arithmetic"]["precision_bits"] <= args.bits, "Replay precision decreased")
        checked = []
        for key in ("finite_polynomial_center", "complete_q1_source_field_enclosure",
                    "actual_source_field_enclosure", "normalized_actual_field"):
            require(arb(previous[key]["ball"]).overlaps(arb(result[key]["ball"])),
                    f"Replay enclosures disagree: {key}")
            checked.append(key)
        for key, value in result["analytic_bound"].items():
            require(arb(previous["analytic_bound"][key]["ball"]).overlaps(arb(value["ball"])),
                    f"Replay analytical bounds disagree: {key}")
            checked.append("analytic_bound/"+key)
        require(len(previous["row"]) == len(result["row"]), "Replay row count mismatch")
        for old, new in zip(previous["row"], result["row"]):
            require(old["J_abs"] == new["J_abs"]
                    and arb(old["value_single_signed_row"]["ball"]).overlaps(
                        arb(new["value_single_signed_row"]["ball"])), "Replay row disagreement")
            checked.append("row/"+str(new["J_abs"]))
        require(arb(previous["finite_direct_norm_diagnostic"]["scalar_Hilbert_norm_lower"]["ball"]).overlaps(
                    arb(norm_diagnostic["scalar_Hilbert_norm_lower"]["ball"])),
                "Replay scalar norm lower bound disagrees")
        checked.append("finite_direct_norm_diagnostic/scalar_Hilbert_norm_lower")
        result["replay"] = {"source": str(args.replay), "sha256": digest(args.replay),
                            "overlap_check": checked, "passed": True}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("q1 full scalar point:", q1_enclosure.str(30), flush=True)
    print("actual full scalar point:", actual_enclosure.str(30), flush=True)
    print("actual / exp(pi a):", (actual_enclosure/reference).str(30), flush=True)
    print("scalar norm lower / exp(pi a):", (norm_lower/reference).str(30), flush=True)
    print("certificate:", args.output, flush=True)


if __name__ == "__main__":
    main()
