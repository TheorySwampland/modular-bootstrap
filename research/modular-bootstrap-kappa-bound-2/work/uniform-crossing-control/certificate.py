"""Certify the numerical budgets in interpolation.md, not spectral feasibility.

Run with:
uv run --with python-flint==0.9.0 python <this-file>
"""

import hashlib
import json
from pathlib import Path

from flint import arb, ctx


ROOT = Path(__file__).resolve().parent
ctx.prec = 512


def rational(numerator, denominator=1):
    return arb(numerator) / denominator


def interval(value):
    return value.str(55)


def run():
    pi = arb.pi()
    a = arb(30)
    b = arb(6)
    t = arb(2)
    s = rational(1, 2)
    d = rational(3, 4)
    d_inverse = rational(10, 13)
    y_complex = rational(37, 32)
    y_min = rational(7, 8)
    y_max = rational(9, 8)
    assert d > s and d_inverse > s

    q_gap = t * (-2 * pi * (t - 1 / t) * b).exp()
    assert q_gap < 1

    def vacuum_axis(height):
        return height.sqrt() * (2 * pi * a * height).exp() * (
            1 - (-2 * pi * height).exp()
        ) ** 2

    cap = t.sqrt() * (vacuum_axis(t) - vacuum_axis(1 / t)) / (1 - q_gap)
    bound = (
        (2 * pi * a * y_complex).exp() * (1 + (-2 * pi * d).exp()) ** 2
        + cap * (-2 * pi * (d - s) * b).exp()
        + (
            (2 * pi * a / d).exp()
            * (1 + (-2 * pi * d_inverse).exp()) ** 2
            + cap * (-2 * pi * (d_inverse - s) * b).exp()
        )
        / d
    )

    results = []
    for exponent in (0, 6, 18, 30):
        epsilon = rational(1, 10**exponent)
        degree = 1
        # rho_x=rho_y=2 gives 32 B 2^(-degree) before sqrt(y_max).
        while not y_max.sqrt() * 32 * bound * (arb(2) ** (-degree)) < epsilon / 2:
            degree += 1
        # Rational tolerance is slightly below epsilon sqrt(7)/(8 m^2 sqrt(9)).
        sample_tolerance = epsilon / (10 * degree**2)
        sample_error = (
            y_max.sqrt()
            * 4
            * degree**2
            * sample_tolerance
            / y_min.sqrt()
        )
        interpolation_error = (
            y_max.sqrt() * 32 * bound * (arb(2) ** (-degree))
        )
        assert sample_error < epsilon / 2
        assert interpolation_error < epsilon / 2
        assert sample_error + interpolation_error < epsilon
        results.append(
            {
                "uniform_absolute_tolerance": f"1e-{exponent}",
                "degree_each_coordinate": degree,
                "tensor_sample_count": (degree + 1) ** 2,
                "sample_absolute_tolerance_exact": f"1/{10**exponent * 10 * degree**2}",
                "sample_absolute_tolerance_interval": interval(sample_tolerance),
                "sample_error_budget_interval": interval(sample_error),
                "interpolation_error_budget_interval": interval(interpolation_error),
                "total_uniform_error_budget_interval": interval(
                    sample_error + interpolation_error
                ),
                "budget_proved_strictly_below_target": True,
            }
        )

    report = {
        "scope": (
            "Conditional a priori interpolation budget only. No candidate spectrum "
            "is supplied or certified to satisfy the thermal cap and node residuals."
        ),
        "a": "30",
        "gap": "6",
        "kappa": "1/5",
        "anchor_t": "2",
        "thermal_s": "1/2",
        "patch": {"x": ["-1/8", "1/8"], "y": ["7/8", "9/8"]},
        "ellipse_radius_each_coordinate": "2",
        "precision_bits": ctx.prec,
        "gap_q_interval": interval(q_gap),
        "thermal_cap_interval": interval(cap),
        "log10_thermal_cap_interval": interval(cap.log() / arb(10).log()),
        "complex_crossing_bound_interval": interval(bound),
        "log10_complex_crossing_bound_interval": interval(bound.log() / arb(10).log()),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "case": results,
    }
    (ROOT / "certificate.json").write_text(json.dumps(report, indent=2) + "\n")
    for case in results:
        print(
            case["uniform_absolute_tolerance"],
            "degree",
            case["degree_each_coordinate"],
            "samples",
            case["tensor_sample_count"],
            "certified conditional budget",
        )


if __name__ == "__main__":
    run()
