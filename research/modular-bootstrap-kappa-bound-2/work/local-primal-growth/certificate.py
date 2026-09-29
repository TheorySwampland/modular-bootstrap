"""Certify the illustrative bulk bound and propagation constants in rate.md.

Run with:
uv run --with python-flint==0.9.0 python <this-file>
"""

import hashlib
import json
from pathlib import Path

from flint import arb, ctx


ROOT = Path(__file__).resolve().parent
ctx.prec = 512


def interval(value):
    return value.str(55)


def run():
    pi = arb.pi()
    a = arb(30)
    b = arb(6)
    anchor = arb(5) / 4
    s = 1 / anchor
    t = arb(9) / 8
    eta = arb(1)

    def vacuum_axis(height):
        return height.sqrt() * (2 * pi * a * height).exp() * (
            1 - (-2 * pi * height).exp()
        ) ** 2

    anchor_q = anchor * (-2 * pi * b * (anchor - 1 / anchor)).exp()
    assert anchor_q < 1
    cap = anchor.sqrt() * (
        vacuum_axis(anchor) - vacuum_axis(1 / anchor)
    ) / (1 - anchor_q)
    pin = t.sqrt() * (-2 * pi * t * b).exp() - (
        -2 * pi * b / t
    ).exp() / t.sqrt()
    assert pin < 0
    pin_residual = vacuum_axis(t) - vacuum_axis(1 / t) + pin
    remaining_cap = cap - (-2 * pi * s * b).exp()
    assert remaining_cap > 0
    assert pin_residual > eta
    assert 1 / t > s
    bulk_ceiling = (
        remaining_cap / (t.sqrt() * (pin_residual - eta))
    ).log() / (2 * pi * (1 / t - s))
    assert bulk_ceiling < arb(42378) / 1000
    assert vacuum_axis(t) > vacuum_axis(1 / t)
    relative_pin = -pin / vacuum_axis(t)
    assert relative_pin > arb("1.9987e-107")
    assert relative_pin < arb("1.9989e-107")

    # The explicit exponent is positive. This geometry is not optimized and
    # these a priori constants do not construct or certify a feasible spectrum.
    strip_half_width = arb(2)
    delta = (arb(9) / 8).log()
    radius = strip_half_width.exp()
    theta = 2 / pi * (
        (pi * delta / (2 * strip_half_width)).sin()
        / (pi**2 / (2 * strip_half_width)).sinh()
    ).atan()
    cutoff_coefficient = theta / ((1 - theta) * 2 * pi * radius)
    assert theta > 0
    assert theta < 1
    assert cutoff_coefficient > 0

    report = {
        "scope": (
            "Necessary bulk-floor bound and explicit cap-free propagation "
            "constants. No feasibility or full modular spectrum is certified."
        ),
        "precision_bits": ctx.prec,
        "a": "30",
        "gap": "6",
        "thermal_s": "4/5",
        "cap_anchor": "5/4",
        "local_thermal_point": "9/8",
        "absolute_residual_tolerance": "1",
        "anchor_q_interval": interval(anchor_q),
        "thermal_cap_interval": interval(cap),
        "bulk_floor_upper_bound_interval": interval(bulk_ceiling),
        "bulk_floor_strictly_below_42_378": True,
        "gap_pin_absolute_contribution_interval": interval(-pin),
        "gap_pin_vacuum_relative_contribution_interval": interval(relative_pin),
        "strip_half_width": "2",
        "log_thermal_half_width": "log(9/8)",
        "propagation_theta_interval": interval(theta),
        "cutoff_coefficient_of_log_inverse_error_interval": interval(
            cutoff_coefficient
        ),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (ROOT / "certificate.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Certified bulk floor < 42.378 and positive cutoff propagation coefficient.")


if __name__ == "__main__":
    run()
