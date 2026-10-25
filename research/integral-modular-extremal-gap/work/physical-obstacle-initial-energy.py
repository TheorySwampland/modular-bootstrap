#!/usr/bin/env -S uv run --with python-flint
"""One saved-model scalar: Q(p_D)=<h_D,P_D^-1 h_D>+tau^2/Gamma.

Only the source polynomial and D Gram moments are assembled.  The inverse
solution is obtained by restricting the saved screened-source polynomial.
No kernel matrix, coefficient certificate, inverse, LDL, or model is rerun.

The exact decomposition is intrinsic-initialization.md (INI-17): q0=-u_D
is supported on D, the unit-threshold anchor has zero response there, and
therefore their Q cross term vanishes.
"""

import importlib.util
import json
from math import factorial
from pathlib import Path

from flint import arb, arb_mat, ctx


DIRECTORY = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("physical_finite_kernel", DIRECTORY / "physical-finite-kernel.py")
KERNEL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(KERNEL)


def main():
    model = json.loads((DIRECTORY / "physical-obstacle-model.json").read_text())
    accepted = json.loads((DIRECTORY / "physical-finite-kernel.json").read_text())
    ctx.dps = model["digits"]
    order = model["order"]
    assert order == 50 and ctx.dps == 300
    coefficient = KERNEL.CoefficientData(DIRECTORY / "physical-niebur-coefficient.json", order)
    D, C, a, pi = arb(51) / 100, arb(153) / 125, arb(17) / 5, arb.pi()
    dimension = 2 * (order + 1)

    # Assemble only the C-normalized scalar and spin-one source coefficients,
    # using exactly the summation order of the accepted finite source builder.
    source_ball = arb_mat(dimension, 1)
    source_ball[0, 0] = 12 * (D * C).sqrt()
    polar_polynomial = KERNEL.chebyshev_values(1 - a, order)
    width_C = (C - arb(1) / 2)**2 / C
    for k in range(1, order + 1):
        denominator = factorial(2 * k) * arb(2 * k + 1).zeta()
        scalar = (-1)**k * (16 * pi**2)**k * arb(2 * k).zeta() / denominator
        scalar_polar = 4 * (-1)**k * (8 * pi**2)**k / denominator
        source_ball[k, 0] = C**k * (
            scalar * ((-a)**k + (2 - a)**k + D**k) - scalar_polar * polar_polynomial[k])
        cross = 2 * (-1)**k * (8 * pi**2)**k / denominator
        source = cross * ((-a)**k + (2 - a)**k + D**k)
        source -= 4 * (-1)**k * coefficient(1, k) * polar_polynomial[k]
        for p, value in enumerate(KERNEL.chebyshev_polynomial(k, width_C)):
            source_ball[order + 1 + p, 0] += source * value
    source_ball[order + 1, 0] -= 2 * coefficient(1, 0)
    source_midpoint = KERNEL.matrix_midpoint(source_ball)

    gram_D = arb_mat(dimension, dimension)
    scalar_power = [arb(1) / 2] + [arb(p) for p in range(1, order + 1)]
    for p in range(order + 1):
        for r in range(order + 1):
            gram_D[p, r] = 1 / (scalar_power[p] + scalar_power[r])
    width_D = (D - arb(1) / 2)**2 / D
    ratio = width_D / 2
    moment = []
    for ell in range(2 * order + 1):
        exponent = arb(ell) + arb(1) / 2
        moment.append(2 * ratio.sqrt() / exponent
                      * (-ratio).hypgeom_2f1(arb(1) / 2, exponent, exponent + 1))
    moment[0] = 2 * (2 * D).log()
    for p in range(order + 1):
        for r in range(order + 1):
            gram_D[order + 1 + p, order + 1 + r] = moment[p + r]

    restriction = [(D / C)**p for p in scalar_power]
    restriction += [(width_D / width_C)**p for p in range(order + 1)]
    source_D = arb_mat([[source_midpoint[i, 0] * restriction[i]] for i in range(dimension)])
    # On D, s_D=h_D-R_D P_D^-1 h_D=P_D^-1 h_D exactly.
    saved_u_D = arb_mat([[arb(model["source_screened"][i + 1]) * restriction[i]]
                         for i in range(dimension)])
    finite_inner_energy = (source_D.transpose() * gram_D * saved_u_D)[0, 0]
    source_error = arb(model["bound"]["source_error_D"]).abs_upper()
    operator_error = arb(model["bound"]["operator_error_D"]).abs_upper()
    u_norm = arb(model["bound"]["u_D_norm"]).abs_upper()
    coercivity = arb(model["bound"]["coercivity_actual_D"])
    residual_bound = source_error + operator_error * u_norm
    linear_error = 2 * source_error * u_norm + operator_error * u_norm**2
    residual_energy_bound = residual_bound**2 / coercivity
    # Variational identity: F=2<h,u>-<u,Pu>+<h-Pu,P^-1(h-Pu)>.
    # The finite exact solve makes its first finite term <hhat,uhat>.
    inner_error = (linear_error + residual_energy_bound).abs_upper()
    inner_energy = finite_inner_energy + arb(0, inner_error)
    tau = arb(accepted["threshold_numerator"])
    capacity = arb(accepted["compact_capacity"])
    assert capacity > 0 and inner_energy > 0
    anchor_energy = tau**2 / capacity
    initial_energy = inner_energy + anchor_energy
    initial_root = initial_energy.sqrt()
    fmt = lambda x: x.str(70)
    repair_upper = arb("1.5444777349706761e13")
    corrected_upper = (initial_energy.upper() + repair_upper.upper()).upper()
    result = {
        "status": "ACTUAL_INITIAL_DENSITY_ENERGY_ENCLOSURE",
        "case": model["case"],
        "input": ["physical-obstacle-model.json", "physical-finite-kernel.json", "physical-niebur-coefficient.json"],
        "identity": "Q(p_D)=<h_D,P_D^-1 h_D>+tau^2/Gamma; q0=-P_D^-1 h_D is Q-orthogonal to the band-preserving unit-threshold anchor.",
        "identity_source": "intrinsic-initialization.md, INI-17",
        "saved_solution_identity": "Restricting saved source_screened to D equals the exact finite u_D; no solve is performed.",
        "inner_energy_finite": fmt(finite_inner_energy),
        "inner_source_error": fmt(source_error), "inner_operator_error": fmt(operator_error),
        "inner_solution_norm_bound": fmt(u_norm), "inner_coercivity": fmt(coercivity),
        "inner_residual_bound": fmt(residual_bound), "inner_linear_energy_error": fmt(linear_error),
        "inner_residual_energy_error": fmt(residual_energy_bound),
        "inner_energy_error": fmt(inner_error), "inner_energy_actual": fmt(inner_energy),
        "anchor_energy_actual": fmt(anchor_energy), "initial_energy_actual": fmt(initial_energy),
        "initial_root_energy_actual": fmt(initial_root),
        "repair_energy_upper_supplied": "1.5444777349706761e13",
        "repair_bound_source": "Parent's completed actual repair certificate; this script does not recompute it.",
        "corrected_total_energy_upper": fmt(corrected_upper),
        "corrected_total_root_energy_upper": fmt(corrected_upper.sqrt().upper()),
        "scope": "Density energy only; the protected atom is kept separate. The corrected-total bound uses Q-orthogonality of the compact minimum initializer to the admitted repair. No charge asymptotic is claimed."
    }
    output = DIRECTORY / "physical-obstacle-initial-energy.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ["inner_energy_actual", "anchor_energy_actual", "initial_energy_actual", "initial_root_energy_actual", "corrected_total_energy_upper", "corrected_total_root_energy_upper"]}, indent=2))


if __name__ == "__main__":
    main()
