"""Whole-interval polynomial and scalar certificate for a new angular dual.

This verifies a new rational angular polynomial, not a shape dictionary.
Exact Bernstein subdivision covers both positivity intervals. Arb certifies
only new base scalars and the resulting method-floor root.
"""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from math import comb
from pathlib import Path

from flint import arb, ctx


def a(value):
    if isinstance(value, Q):
        return arb(value.numerator)/value.denominator
    return arb(value)


def agm_parameter(parameter):
    arithmetic, geometric = a(1), (1-parameter).sqrt()
    for _ in range(24):
        arithmetic, geometric = (
            (arithmetic+geometric)/2, (arithmetic*geometric).sqrt(),
        )
    return arithmetic.union(geometric)


def scalar(v, cost, offset):
    av, aw = agm_parameter(v), agm_parameter(1-v)
    kappa = (2*v-1)/aw**2
    b = a(1)/24-av**2/(12*(2*v-1))
    r = (-arb.pi()*aw/av).exp()
    L = r/(arb.pi()*(1+r)**2)
    return {
        "v": v, "b": b, "kappa": kappa, "r": r, "t": r**2,
        "L": L, "A_nome": r/(1+r)**2,
        "stationary_product": kappa*b,
        "mu": (1+(av/aw)**2)/12,
        "root_function": kappa*b+a(offset)-2*a(cost)*L,
    }


def polynomial_add(first, second, scale=Q(1)):
    out = first[:]+[Q(0)]*max(0, len(second)-len(first))
    for index, value in enumerate(second):
        out[index] += scale*value
    while len(out)>1 and out[-1] == 0:
        out.pop()
    return out


def chebyshev(degree):
    values = [[Q(1)], [Q(0), Q(1)]]
    for n in range(2, degree+1):
        twice_x_previous = [Q(0)]+[2*x for x in values[-1]]
        values.append(polynomial_add(twice_x_previous, values[-2], Q(-1)))
    return values[:degree+1]


def bernstein_on_initial_interval(power):
    """Power coefficients in x become Bernstein coefficients on x=2s-1."""
    degree = len(power)-1
    transformed = [
        sum(power[j]*comb(j, k)*2**k*(-1)**(j-k)
            for j in range(k, degree+1))
        for k in range(degree+1)
    ]
    return [
        sum(transformed[k]*Q(comb(i, k), comb(degree, k))
            for k in range(i+1))
        for i in range(degree+1)
    ]


def split_bernstein(values):
    levels = [values]
    while len(levels[-1])>1:
        previous = levels[-1]
        levels.append([(previous[k]+previous[k+1])/2
                       for k in range(len(previous)-1)])
    return (
        [level[0] for level in levels],
        [level[-1] for level in reversed(levels)],
    )


def positive_cover(power):
    pending = [(Q(-1), Q(1), bernstein_on_initial_interval(power), 0)]
    leaves, visited, maximum_depth = [], 0, 0
    while pending:
        left, right, values, depth = pending.pop()
        visited += 1
        lower = min(values)
        maximum_depth = max(maximum_depth, depth)
        if lower > 0:
            leaves.append({
                "interval": [str(left), str(right)],
                "Bernstein_lower": str(lower), "depth": depth,
            })
            continue
        if depth >= 30:
            raise ArithmeticError("Exact polynomial positivity was not resolved.")
        low, high = split_bernstein(values)
        middle = (left+right)/2
        pending.extend([
            (middle, right, high, depth+1), (left, middle, low, depth+1),
        ])
    return {
        "complete": True, "domain": ["-1", "1"],
        "power_coefficient": [str(value) for value in power],
        "visited": visited, "leaf_count": len(leaves), "pending": 0,
        "maximum_depth": maximum_depth,
        "minimum_lower": str(min(Q(leaf["Bernstein_lower"]) for leaf in leaves)),
        "leaf": leaves,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--candidate", type=Path,
        default=Path(__file__).with_name("angular-variational-candidate.json"),
    )
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_suffix(".json"),
    )
    args = parser.parse_args()
    ctx.prec = 256
    candidate = json.loads(args.candidate.read_text())
    alpha = [Q(value) for value in candidate["alpha"]]
    M = Q(candidate["pricing_M"])
    degree = len(alpha)
    cheb = chebyshev(degree)
    regular_kernel, potential = [Q(0)], [Q(0)]
    for n, coefficient in enumerate(alpha, 1):
        regular_kernel = polynomial_add(regular_kernel, cheb[n], coefficient)
        potential = polynomial_add(potential, cheb[n], coefficient/n)
    numerator = polynomial_add(
        polynomial_add([Q(1)], regular_kernel),
        [Q(0)]+regular_kernel, Q(-1),
    )
    pricing = polynomial_add([M], potential, Q(-1))
    kernel_cover = positive_cover(numerator)
    pricing_cover = positive_cover(pricing)

    # New uniform full-modular error and scalar coefficient.
    T, R, beta = Q(1, 20000), Q(1, 1000), Q(501599, 10**9)
    rho = T/R
    d = {2: 196884, 3: 21493760, 4: 864299970}
    exact_beta_bound = sum((m-1)*c*T**m for m, c in d.items())+3*(
        rho**2/(1-rho)**2-sum((m-1)*rho**m for m in d)
    )
    derivative_bound = sum(Q(m*(m-1), 2)*c*T**m for m, c in d.items())+3*(
        rho**2/(1-rho)**3-sum(Q(m*(m-1), 2)*rho**m for m in d)
    )
    assert exact_beta_bound < beta < 1
    assert derivative_bound/(T*(1-exact_beta_bound)) < 11
    e4_bound = 1+240*R*(1+11*R+11*R**2+R**3)/(1-R)**5
    assert e4_bound < Q(5, 4)
    assert 24*R/(1-R)**2 < Q(1, 40)
    assert Q(5, 4)**3*Q(40, 39) < 3
    cost = 1+sum(Q(2*(-1)**n, 4*n*n-1)*c for n, c in enumerate(alpha, 1))
    sigma1 = [sum(d for d in range(1, n+1) if n%d == 0)
              for n in range(1, degree+1)]
    error = sum(
        abs(c)*(beta/(1-beta)+Q(24*sigma1[n-1], n)*T**n)
        for n, c in enumerate(alpha, 1)
    )
    mass_coefficient = Q(83638, 100000)-M-error-48*cost*Q(21549, 10**7)
    assert cost > 0
    assert mass_coefficient > Q(1, 1000)
    assert cost == Q(candidate["cost_ratio"])
    assert error == Q(candidate["modular_error_upper"])
    assert mass_coefficient == Q(candidate["uniform_mass_coefficient_lower"])

    # Localized Poisson mass estimate at the new base parameter v0=0.896.
    v0 = Q(112, 125)
    offset = Q(1, 80000000)
    base = scalar(a(v0), cost, offset)
    assert base["t"] < a(T)
    assert base["b"] > 0
    assert base["kappa"] > a(Q(83638, 100000))
    assert base["L"] < a(Q(21549, 10**7))
    assert base["stationary_product"] > a(Q(17, 10000))
    assert base["A_nome"] < a(Q(17, 2500))
    poisson_error = 4*Q(3, 361)/(1-Q(3, 361))+48*T/(1-T)**2
    assert poisson_error < Q(1, 25)
    mass_numerator = Q(17, 10000)-Q(3, 16)*Q(17, 2500)
    mass_denominator = (
        Q(112, 15)*(Q(21, 5)+Q(1, 25))
        +Q(9, 2)*Q(17, 2500)+Q(120, 3401)
    )
    assert mass_numerator == Q(17, 40000)
    assert mass_denominator < 32
    assert mass_numerator/32 > Q(1, 80000)
    assert Q(1, 80000)*Q(1, 1000) == offset

    # Rigorous bracket refinement for the new strengthened critical value.
    lo, hi = v0, Q(9, 10)
    assert scalar(a(lo), cost, offset)["root_function"] < 0
    assert scalar(a(hi), cost, offset)["root_function"] > 0
    while hi-lo > Q(1, 10**40):
        middle = (lo+hi)/2
        value = scalar(a(middle), cost, offset)["root_function"]
        if value < 0:
            lo = middle
        elif value > 0:
            hi = middle
        else:
            raise ArithmeticError("An undecidable root midpoint requires more precision.")
    root = scalar(a(lo).union(a(hi)), cost, offset)
    rational_floor = Q("0.11628307")
    assert root["mu"] > a(rational_floor)
    record = {
        "status": "PASS",
        "scope": __doc__.strip(),
        "proof": "angular-variational.md",
        "method_floor_only": True,
        "spectral_lower_bound_claimed": False,
        "whole_real_P_condition_used": False,
        "shape_grid_used": False,
        "certificate_uses_sampled_angular_values": False,
        "old_certificate_replayed": False,
        "degree": degree,
        "alpha": [str(value) for value in alpha],
        "pricing_M": str(M),
        "cost_ratio": str(cost),
        "modular_error_upper": str(error),
        "uniform_mass_coefficient_lower": str(mass_coefficient),
        "mass_coefficient_simpler_strict_lower": "1/1000",
        "kernel_positive_cover": kernel_cover,
        "pricing_positive_cover": pricing_cover,
        "full_modular_bound": {
            "T": str(T), "R": str(R), "F_at_R_upper": "3",
            "exact_beta_upper": str(exact_beta_bound),
            "beta_simpler_upper": str(beta),
            "log_factor_coefficient_upper": str(beta/(1-beta)),
            "B_derivative_upper": str(derivative_bound),
            "h_minus_E2_strict_lower": "2*t",
        },
        "uniform_parameter_range": [str(v0), "1 (open)"],
        "base_scalar": {key: str(value) for key, value in base.items()},
        "concentration_bound": {
            "Poisson_h": "1/8",
            "Poisson_modular_error_upper": str(poisson_error),
            "mass_numerator_lower": str(mass_numerator),
            "mass_denominator_upper": str(mass_denominator),
            "mass_denominator_simpler_upper": "32",
            "mass_lower": str(mass_numerator/32),
            "mass_simpler_strict_lower": "1/80000",
        },
        "root_additional_mass_offset": str(offset),
        "root_bracket": [str(lo), str(hi)],
        "root_endpoint_sign": [
            str(scalar(a(lo), cost, offset)["root_function"]),
            str(scalar(a(hi), cost, offset)["root_function"]),
        ],
        "root_scalar": {key: str(value) for key, value in root.items()},
        "rational_method_floor": str(rational_floor),
        "rational_method_floor_decimal": "0.11628307",
        "precision_bits": ctx.prec, "AGM_steps": 24,
        "candidate_sha256": hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({
        "status": record["status"],
        "cost_ratio": float(cost),
        "modular_error_upper": float(error),
        "mass_coefficient_lower": float(mass_coefficient),
        "kernel_cover_leaves": kernel_cover["leaf_count"],
        "pricing_cover_leaves": pricing_cover["leaf_count"],
        "root_v": str(root["v"]),
        "root_mu": str(root["mu"]),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
