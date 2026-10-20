"""New scalar certificate for the two-harmonic global angular method floor.

Global shape pricing is proved in angular-equilibrium.md. No old driver,
measure, or angular cover is imported or replayed by this script.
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
    kappa = (2*v-1)/aw**2
    b = a(1)/24-av**2/(12*(2*v-1))
    r = (-arb.pi()*aw/av).exp()
    L = r/(arb.pi()*(1+r)**2)
    mu = (1+(av/aw)**2)/12
    return {
        "b": b, "kappa": kappa, "L": L, "r": r, "t": r**2,
        "A_nome": r/(1+r)**2, "stationary_product": kappa*b,
        "mu": mu, "root_function": kappa*b-a(Q(17, 15))*L,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_suffix(".json"),
    )
    args = parser.parse_args()
    ctx.prec = 256
    lower_text = "0.8992081206029262515726757223718627886044"
    upper_text = "0.8992081206029262515726757223718627886045"
    lo, hi = Q(lower_text), Q(upper_text)
    left, right = scalar(a(lo)), scalar(a(hi))
    assert left["root_function"] < 0 < right["root_function"]
    enclosed_v = a(lo).union(a(hi))
    enclosed = scalar(enclosed_v)
    mu_lower_text = "0.11603948725134750100680110696483832370"
    mu_upper_text = "0.11603948725134750100680110696483832374"
    assert a(Q(mu_lower_text)) < enclosed["mu"] < a(Q(mu_upper_text))
    assert enclosed["mu"] > a(Q("0.11603948"))

    base = scalar(a(Q(899, 1000)))
    assert base["b"] > 0
    assert base["root_function"] < 0
    assert base["t"] < a(Q(1, 20000))
    assert base["kappa"] > a(Q(8413, 10000))
    assert base["L"] < a(Q(2091, 10**6))
    # New companion concentration proof uses these two weaker base bounds.
    assert base["stationary_product"] > a(Q(23, 10000))
    assert base["A_nome"] < a(Q(33, 5000))

    # The companion mass bound N>1/32000 and C_2>1/500 add this offset.
    mass_offset = Q(1, 16000000)
    strengthened_lower_text = "0.8992078483264318460201531585947448808021"
    strengthened_upper_text = "0.8992078483264318460201531585947448808022"
    slo, shi = Q(strengthened_lower_text), Q(strengthened_upper_text)
    sleft, sright = scalar(a(slo)), scalar(a(shi))
    assert sleft["root_function"]+a(mass_offset) < 0
    assert sright["root_function"]+a(mass_offset) > 0
    strengthened_v = a(slo).union(a(shi))
    strengthened = scalar(strengthened_v)
    strengthened_mu_lower_text = "0.11603952442390553587357316379850371446"
    strengthened_mu_upper_text = "0.11603952442390553587357316379850371450"
    assert a(Q(strengthened_mu_lower_text)) < strengthened["mu"]
    assert strengthened["mu"] < a(Q(strengthened_mu_upper_text))
    assert strengthened["mu"] > a(Q("0.11603952"))

    # Exact infinite-series majorants.
    T, R = Q(1, 20000), Q(1, 1000)
    rho = T/R
    e4_bound = 1+240*R*(1+11*R+11*R**2+R**3)/(1-R)**5
    product_log_bound = 24*R/(1-R)**2
    assert e4_bound < Q(5, 4)
    assert product_log_bound < Q(1, 40)
    assert Q(5, 4)**3*Q(40, 39) < 3
    coefficient = {2: 196884, 3: 21493760, 4: 864299970}
    H = sum(d*T**m for m, d in coefficient.items())+3*rho**5/(1-rho)
    b = sum((m-1)*d*T**m for m, d in coefficient.items())+3*(
        rho**2/(1-rho)**2-sum((m-1)*rho**m for m in coefficient)
    )
    B = sum(Q(m*(m-1), 2)*d*T**m for m, d in coefficient.items())+3*(
        rho**2/(1-rho)**3-sum(Q(m*(m-1), 2)*rho**m for m in coefficient)
    )
    derivative_ratio = B/(T*(1-b))
    assert b < 1
    assert derivative_ratio < 11
    M1 = 1+24*T+H
    M2 = Q(1, 2)+36*T**2+H-coefficient[2]*T**2+H**2/2
    mass_coefficient = (
        Q(8413, 10000)-Q(11, 16)*M1-Q(3, 16)*M2
        -48*Q(17, 30)*Q(2091, 10**6)
    )
    assert mass_coefficient > Q(1, 500)

    # Exact constants for the newly derived localized-Poisson mass bound.
    beta_upper = Q(3, 361)
    poisson_modular_error = 4*beta_upper/(1-beta_upper)+48*T/(1-T)**2
    assert poisson_modular_error < Q(1, 25)
    # First five positive terms of exp(7/10) prove log(8)<21/10.
    exp_sum = Q(1)
    exp_term = Q(1)
    for n in range(1, 5):
        exp_term *= Q(7, 10)/n
        exp_sum += exp_term
    assert exp_sum > 2
    mass_numerator = Q(23, 10000)-Q(3, 16)*Q(33, 5000)
    mass_denominator = (
        Q(112, 15)*(Q(21, 5)+Q(1, 25))
        +Q(9, 2)*Q(33, 5000)+Q(120, 3401)
    )
    assert mass_numerator == Q(17, 16000)
    assert mass_denominator < 32
    assert mass_numerator/32 == Q(17, 512000)
    assert mass_numerator/32 > Q(1, 32000)
    assert Q(1, 32000)*Q(1, 500) == mass_offset

    # Exact dual polynomial factor and cost identities.
    assert 1-Q(2, 3)*Q(11, 16)+Q(2, 15)*Q(3, 16) == Q(17, 30)
    assert 13-1-6 == 6
    assert 13+1-6 == 8

    record = {
        "status": "PASS",
        "scope": __doc__.strip(),
        "proof": "angular-equilibrium.md",
        "method_floor_only": True,
        "spectral_lower_bound_claimed": False,
        "whole_real_P_condition_used": False,
        "shape_or_angular_grid_used": False,
        "old_certificate_replayed": False,
        "angular_kernel_coefficients": {"cos_1": "11/16", "cos_2": "3/16"},
        "dual_cost_ratio_to_previous": "17/30",
        "root_bracket": [str(lo), str(hi)],
        "root_decimal_bracket": [lower_text, upper_text],
        "root_endpoint_sign": [
            str(left["root_function"]), str(right["root_function"]),
        ],
        "root_scalar_enclosure": {key: str(value) for key, value in enclosed.items()},
        "mu_decimal_bracket": [mu_lower_text, mu_upper_text],
        "strengthened_root": {
            "additional_mass_offset": str(mass_offset),
            "proof": "angular-equilibrium-concentration.md",
            "root_bracket": [str(slo), str(shi)],
            "root_decimal_bracket": [strengthened_lower_text, strengthened_upper_text],
            "root_endpoint_sign": [
                str(sleft["root_function"]+a(mass_offset)),
                str(sright["root_function"]+a(mass_offset)),
            ],
            "scalar_enclosure": {key: str(value) for key, value in strengthened.items()},
            "mu_decimal_bracket": [
                strengthened_mu_lower_text, strengthened_mu_upper_text,
            ],
            "rational_floor": "1450494/12500000",
            "rational_floor_decimal": "0.11603952",
        },
        "uniform_parameter_range": ["899/1000", "1 (open)"],
        "base_scalar": {key: str(value) for key, value in base.items()},
        "full_series_bound": {
            "modular_nome_upper": str(T),
            "Cauchy_radius": str(R),
            "F_upper": "3",
            "explicit_F_coefficients": coefficient,
            "E4_majorant": str(e4_bound),
            "product_log_majorant": str(product_log_bound),
            "H_upper": str(H),
            "b_upper": str(b),
            "B_derivative_upper": str(B),
            "B_derivative_ratio_upper": str(derivative_ratio),
            "B_derivative_ratio_simpler_upper": "11",
            "h_minus_E2_strict_lower": "2*t",
            "M1_negative_bound": str(M1),
            "M2_negative_bound": str(M2),
            "mass_coefficient_lower": str(mass_coefficient),
            "mass_coefficient_simpler_strict_lower": "1/500",
        },
        "concentration_bound": {
            "range": ["899/1000", "1 (open)"],
            "Poisson_h": "1/8",
            "Poisson_rho": "7/8",
            "Poisson_sigma": "63/64",
            "Poisson_coefficient": "112/15",
            "modular_error_upper": str(poisson_modular_error),
            "modular_error_simpler_upper": "1/25",
            "exp_7_over_10_five_term_lower": str(exp_sum),
            "mass_numerator_lower": str(mass_numerator),
            "mass_denominator_upper": str(mass_denominator),
            "mass_denominator_simpler_upper": "32",
            "mass_lower": "17/512000",
            "mass_simpler_strict_lower": "1/32000",
        },
        "precision_bits": ctx.prec,
        "AGM_steps": 24,
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({
        "status": record["status"],
        "two_harmonic_v": str(enclosed_v),
        "two_harmonic_mu": str(enclosed["mu"]),
        "strengthened_v": str(strengthened_v),
        "strengthened_mu": str(strengthened["mu"]),
        "mass_coefficient_lower": str(mass_coefficient),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
