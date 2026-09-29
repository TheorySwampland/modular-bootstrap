# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3,<2"]
# ///
"""Finite-charge HMR diagnostic using exact 3F2 kernels, not asymptotic ones.

Print JSON to stdout and progress to stderr. Quadrature and real-contour
truncation are numerical approximations, without rigorous error intervals.
"""

import argparse
from fractions import Fraction
import json
import sys
import time

import mpmath as mp


parser = argparse.ArgumentParser()
parser.add_argument("--A", type=int, default=100)
parser.add_argument("--order", type=int, default=20)
parser.add_argument("--digits", type=int, default=60)
parser.add_argument("--legacy-grid", action="store_true", help="Reproduce the coarser real panel grid of the first recorded run.")
args = parser.parse_args()
mp.mp.dps = args.digits
start = time.monotonic()
A = mp.mpf(args.A)
c = 24 * A + 1
a = 2 * A
gamma = mp.mpf(113703) / 10**7
J_SHAPE = [21000, 21000, 23000, 23000, 23000, 25000]
B_SHAPE = [6000, 16000, 2500, 6000, 10000, 2500]
N_SHAPE = [Fraction(n, 10**9) for n in (11692, 231413, 121173, 46115, 197463, 57864)]
L_SCALE = [Fraction(5349, 5000), Fraction(10699, 10000), Fraction(107, 100)]
W_FAMILY = [Fraction(601425843, 50000000000000), Fraction(601425843, 10**14), Fraction(0)]


def fraction_mp(x):
    return mp.mpf(x.numerator) / x.denominator


def ceil_fraction(x):
    return -(-x.numerator // x.denominator)


families = [tuple(ceil_fraction((24 * args.A + 1) * scale * strength) for strength in N_SHAPE) for scale in L_SCALE]
unique_families = list(dict.fromkeys(families))
rows = [
    (mp.mpf("-.5"), mp.mpf("1.5"), mp.mpf("1.5"), 1, 2),
    (mp.mpf(".5"), mp.mpf("2.5"), mp.mpf("2.5"), 2, 3),
    (mp.mpf("-.5"), mp.mpf("-.5"), mp.mpf("1.5"), 2, 2),
    (mp.mpf(".5"), mp.mpf(".5"), mp.mpf("2.5"), 3, 3),
    (mp.mpf("1.5"), mp.mpf("1.5"), mp.mpf("3.5"), 4, 4),
]


def log_x(d):
    return mp.loggamma(4 * d + 4) - (8 * d + 5) * mp.log(2) - 3 * mp.loggamma(d + 1) - mp.loggamma(d + 2)


def base_r(z, d):
    w = z * (z - 1)
    root = mp.sqrt(z) * mp.sqrt(z - 1)
    argument = -1 / (4 * w)
    h = [mp.hyper([aa, bb, 2 * d + offset], [d + left, d + right], argument) for aa, bb, offset, left, right in rows]
    beta_kernel = -(2 * z - 1) / root**3 * (h[0] + 9 * h[1] / (16 * w * (d + 1) * (d + 2)))
    alpha_kernel = 2 * (z - 2) * (z + 1) / ((2 * z - 1) * root**3) * (
        h[2] / (d + 1)
        + (2 * d + 3) * (2 * d + 5) * h[3] / (16 * w * (d + 1) * (d + 2) ** 2)
        - 3 * (4 * d + 5) * h[4] / (256 * w**2 * (d + 1) * (d + 2) ** 2 * (d + 3) ** 2)
    )
    return beta_kernel + 8 * gamma * d * alpha_kernel


def shape_log(z, multiplicity):
    s = z * (1 - z)
    j_value = 256 * (1 - s) ** 3 / s**2
    return -2 * sum(multiplicity) * mp.log(s) + sum(
        power * mp.log((j_value - center) ** 2 + width**2)
        for power, center, width in zip(multiplicity, J_SHAPE, B_SHAPE)
    )


def eta_log(tau):
    if mp.re(tau) == 0 and mp.im(tau) < 1:
        u = mp.im(tau)
        return -mp.log(u) / 2 + eta_log(mp.j / u)
    nome = mp.exp(2 * mp.pi * mp.j * tau)
    term = nome
    result = mp.pi * mp.j * tau / 12
    while abs(term) > mp.eps / 100:
        result += mp.log1p(-term)
        term *= nome
    return result


def thermal_geometry(u):
    if u >= 1:
        nome = mp.exp(-mp.pi * u)
        theta3 = mp.jtheta(3, 0, nome)
        z = (mp.jtheta(2, 0, nome) / theta3) ** 4
    else:
        nome = mp.exp(-mp.pi / u)
        theta3_dual = mp.jtheta(3, 0, nome)
        complement = (mp.jtheta(2, 0, nome) / theta3_dual) ** 4
        z = 1 - complement
        theta3 = theta3_dual / mp.sqrt(u)
    if not 0 < z < 1:
        raise ArithmeticError("Real lambda lost an endpoint; raise precision or truncate sooner.")
    jacobian = mp.pi * z * (1 - z) * theta3**4
    return z, jacobian


quadrature = {}


def gauss_nodes(left, right, order):
    if order not in quadrature:
        nodes, weights = mp.gauss_quadrature(order, "legendre")
        quadrature[order] = list(zip(nodes, weights))
    midpoint = (left + right) / 2
    halfwidth = (right - left) / 2
    return [(midpoint + halfwidth * node, halfwidth * weight) for node, weight in quadrature[order]]


def real_node(u, weight, multiplicity, complement_kernel=False):
    z, jacobian = thermal_geometry(u)
    kernel_z = 1 - z if complement_kernel else z
    s = z * (1 - z)
    tau = mp.j * u
    common_log = -c / 12 * mp.log(256 * s) - 2 * eta_log(tau)
    d0 = c / 8 + 3 * sum(multiplicity)
    coeff = []
    for channel in (0, 1):
        d = d0 + 3 * mp.mpf(channel) / 2
        tz = kernel_z / (kernel_z - 1)
        kernel = -base_r(tz, d)
        exponent = (
            (2 * d - 2) * mp.log(1 - kernel_z)
            + shape_log(kernel_z, multiplicity)
            - channel * mp.log(256 * kernel_z * (1 - kernel_z))
            + common_log
            + log_x(d) - log_x(d0)
        )
        coeff.append(mp.re(weight * jacobian * kernel * mp.exp(exponent)))
    return tau, coeff


def arc_node(x, weight, u0, multiplicity):
    tau = x + mp.j * u0
    nome = mp.exp(mp.pi * mp.j * tau)
    theta3 = mp.jtheta(3, 0, nome)
    z = (mp.jtheta(2, 0, nome) / theta3) ** 4
    s = z * (1 - z)
    jacobian = mp.pi * mp.j * s * theta3**4
    common_log = -c / 12 * mp.log(256 * s) - 2 * eta_log(tau) + shape_log(z, multiplicity)
    d0 = c / 8 + 3 * sum(multiplicity)
    coeff = []
    for channel in (0, 1):
        d = d0 + 3 * mp.mpf(channel) / 2
        exponent = common_log - channel * mp.log(256 * s) + log_x(d) - log_x(d0)
        coeff.append(weight * jacobian * base_r(z, d) * mp.exp(exponent))
    return tau, coeff


def prepare(multiplicity, z0, mode):
    u0 = mp.ellipk(1 - z0) / mp.ellipk(z0)
    interior = (".08", ".16", ".3", ".5", ".8", "1.2") if args.legacy_grid else (".04", ".05", ".06", ".08", ".12", ".16", ".3", ".5", ".8", "1.2")
    first_edges = sorted(set([mp.mpf(".03"), u0] + [mp.mpf(x) for x in interior if mp.mpf(".03") < mp.mpf(x) < u0]))
    if mode == "primary":
        second_edges = [u0 + mp.mpf(x) for x in ("0", ".01", ".05", ".2", "1", "5", "20")]
    else:
        second_edges = sorted(set([u0, mp.mpf(24)] + [mp.mpf(x) for x in (".8", "1.2", "2", "4", "8", "16") if u0 < mp.mpf(x) < 24]))
    first = []
    second = []
    for kind, edges, target in (("first", first_edges, first), ("second", second_edges, second)):
        for left, right in zip(edges[:-1], edges[1:]):
            target.extend(real_node(u, weight, multiplicity, kind == "second") for u, weight in gauss_nodes(left, right, args.order))
        print(f"Prepared {mode} {kind}: {len(target)} nodes, elapsed {time.monotonic()-start:.1f}s", file=sys.stderr, flush=True)
    arc = [arc_node(x, weight, u0, multiplicity) for x, weight in gauss_nodes(mp.mpf(0), mp.mpf(1), 3 * args.order)]
    print(f"Prepared {mode} arc: {len(arc)} nodes, elapsed {time.monotonic()-start:.1f}s", file=sys.stderr, flush=True)
    return {"first": first, "second": second, "arc": arc, "u0": u0, "first_edges": first_edges, "second_edges": second_edges}


def action(prepared, energy, vacuum=False):
    dimension = energy + a
    phase = dimension - c / 8
    doubled_integer = mp.nint(2 * phase)
    if 2 * phase == doubled_integer:
        cosine = mp.mpf((-1) ** int(doubled_integer))
    else:
        cosine = mp.cos(2 * mp.pi * phase)

    def factor(tau):
        value = mp.exp(2 * mp.pi * mp.j * tau * energy)
        if vacuum:
            value *= (-mp.expm1(2 * mp.pi * mp.j * tau)) ** 2
        return value

    result = []
    component = []
    for channel in (0, 1):
        first = mp.re(mp.fsum(coeff[channel] * factor(tau) for tau, coeff in prepared["first"]))
        second = mp.re(mp.fsum(coeff[channel] * factor(tau) for tau, coeff in prepared["second"]))
        arc = mp.re(mp.fsum(coeff[channel] * factor(tau) for tau, coeff in prepared["arc"]))
        pieces = [(1 + (-1) ** channel * cosine) * first, -second, arc]
        result.append(mp.fsum(pieces))
        component.append(pieces)
    return mp.fsum(result), component


def signed_log(value):
    if value == 0:
        return {"sign": 0, "log_abs": None}
    return {"sign": int(mp.sign(value)), "log_abs": mp.nstr(mp.log(abs(value)), 40)}


energy_ratio = [mp.mpf(".8038") + mp.mpf(i) / 100000 for i in range(-5, 15)] + [mp.mpf(x) for x in (".804088", ".81", "1", "2", "10", "100")]
tail_label = []
for endpoint_r in (mp.mpf(".1"), mp.mpf(".15")):
    endpoint_t = mp.pi * endpoint_r / (1 + endpoint_r**2)
    peak0 = 8 * mp.pi**2 * (A + mp.mpf(".25")) / endpoint_t**2
    peak1 = 8 * mp.pi**2 * (A + mp.mpf(".75")) / endpoint_t**2
    phase_zero = A + mp.mpf(".625") + mp.nint(peak1 - A - mp.mpf(".625"))
    for label, energy in (("generic_k0_peak", peak0), ("exact_k0_zero_near_k1_peak", phase_zero)):
        energy_ratio.append(energy / A)
        tail_label.append({"endpoint_r": mp.nstr(endpoint_r, 10), "type": label, "E": mp.nstr(energy, 40)})
energy_ratio.append(mp.mpf("102.3919394"))
records = []
for multiplicity in unique_families:
    primary = prepare(multiplicity, mp.mpf(".1067"), "primary")
    vacuum = prepare(multiplicity, mp.mpf(".8933"), "vacuum")
    vacuum_action, vacuum_piece = action(vacuum, -a, True)
    values = []
    for ratio in energy_ratio:
        value, piece = action(primary, ratio * A)
        values.append({
            "E_over_A": mp.nstr(ratio, 20),
            "E": mp.nstr(ratio * A, 30),
            "omega_over_X0": signed_log(value),
            "omega_over_vacuum": signed_log(value / vacuum_action),
            "channel_piece_over_X0": [[signed_log(x) for x in row] for row in piece],
        })
    records.append({
        "multiplicity": list(multiplicity),
        "M": sum(multiplicity),
        "d0": mp.nstr(c / 8 + 3 * sum(multiplicity), 30),
        "log_X0": mp.nstr(log_x(c / 8 + 3 * sum(multiplicity)), 40),
        "vacuum_over_X0": signed_log(vacuum_action),
        "vacuum_channel_piece_over_X0": [[signed_log(x) for x in row] for row in vacuum_piece],
        "primary_u0": mp.nstr(primary["u0"], 30),
        "vacuum_u0": mp.nstr(vacuum["u0"], 30),
        "real_first_thermal_min": "0.03",
        "primary_second_thermal_max": mp.nstr(primary["second_edges"][-1], 30),
        "vacuum_second_thermal_max": "24",
        "value": values,
    })

family_weight = [mp.exp(c * fraction_mp(weight)) for weight in W_FAMILY]
print(json.dumps({
    "status": "NUMERICAL_DIAGNOSTIC_NOT_CERTIFIED",
    "A": args.A,
    "c": int(c),
    "digits": args.digits,
    "real_order_per_panel": args.order,
    "arc_order": 3 * args.order,
    "legacy_real_panel_grid": args.legacy_grid,
    "elapsed_second": time.monotonic() - start,
    "exact_hypergeometric_function": "mpmath 3F2; no large-d truncation",
    "three_family_multiplicity": [list(item) for item in families],
    "three_family_weight": [mp.nstr(item, 30) for item in family_weight],
    "all_family_kernels_identical": len(unique_families) == 1,
    "tail_sample_label": tail_label,
    "combined_normalized_action_note": "When all kernels coincide, the positive family weights cancel exactly in omega/vacuum.",
    "record": records,
}, indent=2))
