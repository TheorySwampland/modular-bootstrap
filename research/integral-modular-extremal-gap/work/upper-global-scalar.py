"""Scalar certification for the global no-P primary-angular method floor.

The global shape inequality and monotonicity are proved in upper-global.md.
This driver checks only new scalar endpoint signs and uniform-bound constants.
It imports no previous certificate, shape input, or domain-cover producer.
"""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

from flint import arb, ctx


def a(value):
    if isinstance(value, Q):
        return arb(value.numerator) / value.denominator
    return arb(value)


def agm_parameter(parameter):
    """Enclose AGM(1, sqrt(1-parameter)) between its iterates."""
    arithmetic = a(1)
    geometric = (1-parameter).sqrt()
    for _ in range(24):
        arithmetic, geometric = (
            (arithmetic+geometric)/2,
            (arithmetic*geometric).sqrt(),
        )
    return arithmetic.union(geometric)


def scalar(v):
    av, aw = agm_parameter(v), agm_parameter(1-v)
    # K(v)=pi/(2 av), K(1-v)=pi/(2 aw).
    kappa = (2*v-1)/aw**2
    b = a(1)/24-av**2/(12*(2*v-1))
    r = (-arb.pi()*aw/av).exp()
    L = r/(arb.pi()*(1+r)**2)
    mu = (1+(av/aw)**2)/12
    return {
        "b": b, "kappa": kappa, "L": L, "r": r, "t": r**2,
        "mu": mu, "root_function": kappa*b-2*L,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_suffix(".json"),
    )
    args = parser.parse_args()
    ctx.prec = 256
    lo = Q("0.9064542698934443329312335009705685379353")
    hi = Q("0.9064542698934443329312335009705685379354")
    lower, upper = scalar(a(lo)), scalar(a(hi))
    assert lower["root_function"] < 0 < upper["root_function"]
    v = a(lo).union(a(hi))
    enclosed = scalar(v)
    mu_lo = Q("0.11503853318673867387868310979254677435")
    mu_hi = Q("0.11503853318673867387868310979254677438")
    assert a(mu_lo) < enclosed["mu"] < a(mu_hi)
    assert enclosed["mu"] > a(Q("0.11503853"))

    base = scalar(a(Q(9, 10)))
    assert base["b"] > 0
    assert base["root_function"] < 0
    assert base["t"] < a(Q(1, 20000))
    assert arb.pi() > 3

    # Pure rational certificates for the full-series majorant in the proof.
    radius = Q(1, 1000)
    e4_upper = 1+240*radius*(1+11*radius+11*radius**2+radius**3)/(1-radius)**5
    product_log_upper = 24*radius/(1-radius)**2
    assert e4_upper < Q(5, 4)
    assert product_log_upper < Q(1, 40)
    assert Q(5, 4)**3*Q(40, 39) < 3
    b_upper, derivative_upper = Q(3, 361), Q(60, 6859)
    h_lower = 1-2*derivative_upper/(1-b_upper)
    assert h_lower == Q(3341, 3401)
    coefficient_lower = Q(4, 5)+2*(h_lower-1)-Q(4, 35)
    assert coefficient_lower > Q(13, 20)

    record = {
        "status": "PASS",
        "scope": __doc__.strip(),
        "proof": "upper-global.md",
        "method_floor_only": True,
        "spectral_lower_bound_claimed": False,
        "whole_real_P_condition_used": False,
        "angular_or_shape_grid_used": False,
        "old_certificate_replayed": False,
        "root_bracket": [str(lo), str(hi)],
        "root_decimal_bracket": [
            "0.9064542698934443329312335009705685379353",
            "0.9064542698934443329312335009705685379354",
        ],
        "root_endpoint_sign": [
            str(lower["root_function"]), str(upper["root_function"]),
        ],
        "root_scalar_enclosure": {key: str(value) for key, value in enclosed.items()},
        "mu_rational_bracket": [str(mu_lo), str(mu_hi)],
        "mu_decimal_bracket": [
            "0.11503853318673867387868310979254677435",
            "0.11503853318673867387868310979254677438",
        ],
        "uniform_parameter_range": ["9/10", "1 (open)"],
        "base_scalar_at_9_over_10": {key: str(value) for key, value in base.items()},
        "uniform_full_series_bound": {
            "Cauchy_radius": str(radius),
            "allowed_modular_nome_upper": "1/20000",
            "E4_majorant": str(e4_upper),
            "product_log_majorant": str(product_log_upper),
            "F_majorant": "3",
            "b_upper": str(b_upper),
            "B_derivative_upper": str(derivative_upper),
            "Re_H_lower": str(h_lower),
            "mass_coefficient_lower": str(coefficient_lower),
            "mass_coefficient_simpler_strict_lower": "13/20",
        },
        "precision_bits": ctx.prec,
        "AGM_steps": 24,
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({
        "status": record["status"],
        "v": str(v),
        "mu": str(enclosed["mu"]),
        "uniform_mass_coefficient_lower": str(coefficient_lower),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
