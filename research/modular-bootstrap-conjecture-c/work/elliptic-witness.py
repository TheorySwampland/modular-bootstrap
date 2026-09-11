#!/usr/bin/env python3
"""Illustrate the integer, second-order ST truncation witness.

This experiment does not construct a modular-invariant torus spectrum.
Run with: uv run --no-project python <path-to-this-file> [--output <path>]
Only Python's standard library is used.
"""

import argparse
import json
from decimal import Decimal, ROUND_HALF_EVEN, localcontext
from pathlib import Path


PI_LITERAL = (
    "3.141592653589793238462643383279502884197169399375105820974944592307"
    "816406286208998628034825342117067982148086513282306647"
)
PRECISION = 90


def experiment():
    with localcontext() as context:
        context.prec = PRECISION
        context.rounding = ROUND_HALF_EVEN
        pi = +Decimal(PI_LITERAL)
        beta = Decimal(3).sqrt() * pi
        central_charge = Decimal(13)
        a = (central_charge - 1) / 12
        b = 1 / (2 * beta)
        threshold = a + b
        k = 2 * b * b
        r = (-beta).exp()
        v = 1 + r
        first_vacuum = v * v * threshold - 2 * r * v
        second_vacuum = (
            v * v * (threshold * threshold - k)
            - 4 * r * v * (threshold - 1)
        )

        def multiplicity_map(u, spacing):
            """Return smooth multiplicities and their analytic Jacobian."""
            x = u - threshold
            z = x + spacing
            even_ratio = x - k / x
            odd_ratio = z + (1 - k) / z
            even_ratio_u = 1 + k / (x * x)
            odd_ratio_z = 1 - (1 - k) / (z * z)
            denominator = odd_ratio - even_ratio
            odd_moment = (
                second_vacuum + first_vacuum * even_ratio
            ) / denominator
            even_moment = first_vacuum + odd_moment
            odd_moment_u = (
                first_vacuum * even_ratio_u
                - odd_moment * (odd_ratio_z - even_ratio_u)
            ) / denominator
            odd_moment_s = -odd_moment * odd_ratio_z / denominator
            even_weight = even_moment / x
            odd_pair_weight = odd_moment / z
            even_weight_u = (odd_moment_u - even_weight) / x
            even_weight_s = odd_moment_s / x
            odd_weight_u = (odd_moment_u - odd_pair_weight) / z
            odd_weight_s = (odd_moment_s - odd_pair_weight) / z
            even_exp = (beta * u).exp()
            odd_exp_half = (beta * (u + spacing)).exp() / 2
            even_count = even_weight * even_exp
            odd_count = odd_pair_weight * odd_exp_half
            jacobian = (
                (
                    even_exp * (even_weight_u + beta * even_weight),
                    even_exp * even_weight_s,
                ),
                (
                    odd_exp_half * (odd_weight_u + beta * odd_pair_weight),
                    odd_exp_half * (odd_weight_s + beta * odd_pair_weight),
                ),
            )
            return (even_count, odd_count), jacobian

        initial_u = Decimal(10)
        initial_spacing = Decimal(1)
        initial_counts, _ = multiplicity_map(initial_u, initial_spacing)
        integer_targets = tuple(
            int(value.to_integral_value(rounding=ROUND_HALF_EVEN))
            for value in initial_counts
        )
        targets = tuple(Decimal(value) for value in integer_targets)
        u, spacing = initial_u, initial_spacing
        history = []
        tolerance = Decimal("1e-80")
        for iteration in range(10):
            counts, jacobian = multiplicity_map(u, spacing)
            residual = tuple(
                (value - target) / target
                for value, target in zip(counts, targets)
            )
            error = max(abs(value) for value in residual)
            history.append(
                {
                    "iteration": iteration,
                    "max_relative_multiplicity_residual": str(error),
                }
            )
            if error < tolerance:
                break
            j00, j01 = (entry / targets[0] for entry in jacobian[0])
            j10, j11 = (entry / targets[1] for entry in jacobian[1])
            determinant = j00 * j11 - j01 * j10
            step_u = (residual[0] * j11 - j01 * residual[1]) / determinant
            step_spacing = (
                j00 * residual[1] - residual[0] * j10
            ) / determinant
            u -= step_u
            spacing -= step_spacing
        else:
            raise ArithmeticError("Newton iteration did not reach its tolerance.")

        odd_dimension = u + spacing
        # Recompute every spectral moment from actual integer multiplicities.
        # Do not reuse the analytically solved continuous Boltzmann weights.
        spectrum = [
            (u, 0, integer_targets[0]),
            (odd_dimension, 1, integer_targets[1]),
            (odd_dimension, -1, integer_targets[1]),
        ]
        moment_x = Decimal(0)
        moment_y = Decimal(0)
        moment_xy = Decimal(0)
        moment_hessian = Decimal(0)
        for dimension, spin, multiplicity in spectrum:
            weight = Decimal(multiplicity) * (-beta * dimension).exp()
            signed_weight = weight if spin % 2 == 0 else -weight
            shifted_dimension = dimension - threshold
            moment_x += signed_weight * spin
            moment_y += signed_weight * shifted_dimension
            moment_xy += signed_weight * spin * shifted_dimension
            moment_hessian += signed_weight * (
                shifted_dimension * shifted_dimension + spin * spin - k
            )
        residuals = {
            "x": moment_x / first_vacuum,
            "y": (first_vacuum - moment_y) / first_vacuum,
            "xy": moment_xy / second_vacuum,
            "yy_minus_xx": (
                second_vacuum + moment_hessian
            ) / second_vacuum,
        }

        def reduced_thermal(y):
            inverse_temperature = 2 * pi * y
            vacuum_factor = (1 - (-inverse_temperature).exp()) ** 2
            primary_sum = sum(
                Decimal(multiplicity)
                * (-inverse_temperature * dimension).exp()
                for dimension, _, multiplicity in spectrum
            )
            return y.sqrt() * (inverse_temperature * a).exp() * (
                vacuum_factor + primary_sum
            )

        thermal_y = Decimal(2)
        thermal_value = reduced_thermal(thermal_y)
        thermal_inverse = reduced_thermal(1 / thermal_y)
        thermal_defect = thermal_value - thermal_inverse
        relative_defect = thermal_defect / max(
            abs(thermal_value), abs(thermal_inverse)
        )
        assert all(value > 0 for value in integer_targets)
        assert u > 9 and spacing > 0 and odd_dimension > 1
        assert max(abs(value) for value in residuals.values()) < Decimal("1e-75")
        assert abs(relative_defect) > Decimal("0.9")

        result = {
            "status": (
                "Numerical illustration of a second-order ST truncation witness; "
                "not a modular-invariant torus spectrum or a proof certificate."
            ),
            "arithmetic": {
                "implementation": "Python standard-library decimal",
                "precision_decimal_digits": PRECISION,
                "rounding": "ROUND_HALF_EVEN",
                "pi_literal": PI_LITERAL,
            },
            "central_charge_each_chirality": str(central_charge),
            "elliptic_parameter": {
                "beta": str(beta),
                "a": str(a),
                "b": str(b),
                "D": str(threshold),
                "A": str(first_vacuum),
                "B": str(second_vacuum),
            },
            "initial_value": {
                "u": str(initial_u),
                "s": str(initial_spacing),
                "smooth_even_multiplicity": str(initial_counts[0]),
                "smooth_each_odd_multiplicity": str(initial_counts[1]),
            },
            "solution": {
                "u": str(u),
                "s": str(spacing),
                "u_minus_initial": str(u - initial_u),
                "s_minus_initial": str(spacing - initial_spacing),
                "newton_history": history,
            },
            "spectrum": [
                {
                    "dimension": str(dimension),
                    "spin": spin,
                    "h": str((dimension + spin) / 2),
                    "hbar": str((dimension - spin) / 2),
                    # Strings preserve integers exactly in JavaScript consumers.
                    "integer_multiplicity": str(multiplicity),
                }
                for dimension, spin, multiplicity in spectrum
            ],
            "normalized_ST_residual": {
                key: str(value) for key, value in residuals.items()
            },
            "normalization": {
                "K0": "sqrt(y0) * exp(beta*a), y0=sqrt(3)/2",
                "x": "F_x / (2*pi*i*K0*A)",
                "y": "F_y / (2*pi*K0*A)",
                "xy": "F_xy / (-(2*pi)^2*i*K0*B)",
                "yy_minus_xx": "(F_yy-F_xx) / ((2*pi)^2*K0*B)",
            },
            "thermal_crossing": {
                "y": str(thermal_y),
                "F_y": str(thermal_value),
                "F_inverse_y": str(thermal_inverse),
                "signed_absolute_defect": str(thermal_defect),
                "signed_defect_divided_by_max_absolute_value": str(relative_defect),
            },
            "limitation": (
                "Reported dimensions are finite-precision approximations. "
                "Small residuals do not certify an exact root or full modular "
                "invariance. The separate analytic argument proves existence "
                "for sufficiently large dimensions, without specifying this "
                "numerical point as an interval-certified exact root."
            ),
        }
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_suffix(".json"),
        help="destination JSON file; defaults to this script's sibling",
    )
    arguments = parser.parse_args()
    result = experiment()
    arguments.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {arguments.output}")
    print("Normalized ST residual:", result["normalized_ST_residual"])
    print(
        "Thermal relative crossing defect:",
        result["thermal_crossing"]["signed_defect_divided_by_max_absolute_value"],
    )


if __name__ == "__main__":
    main()
