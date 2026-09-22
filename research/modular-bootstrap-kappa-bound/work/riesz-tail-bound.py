"""Finite all-spin compact-window energy bound; no quadrature is performed.

Run with python-flint 0.9.0. The caller controls ctx.prec. See
riesz-residual.md for the inherited kernel premise and the full derivation.
"""

import argparse
import json
from math import factorial
from pathlib import Path

from flint import arb, ctx


def _tail_form_upper(orders: tuple[int, ...], cutoff: arb) -> arb:
    if not all(isinstance(order, int) and order >= 32 for order in orders):
        raise ValueError("every order must be an integer >= 32")
    if not isinstance(cutoff, (arb, int)):
        raise TypeError("cutoff must be an arb ball or an exact integer")
    cutoff = arb(cutoff)
    if not cutoff >= 2:
        raise ValueError("cutoff must be certified >= 2")

    lam = 4 * arb.pi() * cutoff
    root_l2 = arb(0)
    weighted_l1 = arb(0)
    for k in orders:
        q = k + 1
        p = arb(q) / 2
        amplitude = (lam / 2) ** q / factorial(q)
        transition = (-2 * amplitude.log() / q).exp()
        normalizer = lam.bessel_i(k) - lam.bessel_i(k + 1)
        if not normalizer > 0:
            raise ArithmeticError("increase precision to certify normalizer positivity")
        normalized_amplitude = amplitude / normalizer
        l2_factor = 3 * cutoff * (1 + 2 * q * transition / (q - 1))
        l1_factor = 3 * cutoff**2 * (
            1 + 2 * p * transition / (p - 1)
            + p * transition**2 / (p - 2)
        )
        root_l2 += normalized_amplitude * l2_factor.sqrt()
        weighted_l1 += normalized_amplitude * l1_factor

    kernel_factor = arb(345895983) * (1 + cutoff.log()) / cutoff
    return root_l2**2 + kernel_factor * weighted_l1**2


def compact_window_energy_upper(order: int, cutoff: arb) -> arb:
    """Enclose E_order from above, for integer order >= 32 and cutoff >= 2.

    The returned ball encloses an explicit positive upper-bound expression,
    rather than the window energy itself. Use its upper endpoint in subsequent
    lower-bound certificates. All input arithmetic must already be exact or
    outward-enclosed; passing a binary float cutoff is intentionally rejected.
    """
    return _tail_form_upper((order, order + 1), cutoff)


def single_window_tail_form_upper(order: int, cutoff: arb) -> arb:
    """Bound the exterior form of the value-one window, without adjacent subtraction.

    The compact value-one restriction is not Hilbert at zero. This factor may
    be used only with the separate threshold identity in riesz-threshold.md.
    """
    return _tail_form_upper((order,), cutoff)


def replay_residual(path: Path) -> None:
    """Propagate the saved actual-residual balls; do not repeat their quadrature."""
    data = json.loads(path.read_text())
    a = data["parameters"]["a"]
    if a != 200 or data["parameters"]["N"] != 12:
        raise ValueError("the printed decimal assertions are for a=200, N=12")
    cutoff = arb(a) / 4
    decimal_bound = {
        ("adjacent", 45): "5.62113837536273",
        ("adjacent", 64): "5.61352213130451",
        ("single_threshold", 32): "5.77149592852285",
    }
    for record in data["record"]:
        kind, order = record["kind"], record["order"]
        if kind == "adjacent":
            residual = arb(record["actual_residual"]["enclosure"])
            bound = compact_window_energy_upper(order, cutoff)
        elif kind == "single_threshold":
            residual = arb(record["threshold_residual_s6"]["enclosure"])
            bound = single_window_tail_form_upper(order, cutoff)
            if order == 32:
                assert bound.sqrt() < arb("4.828543865835e-217")
        else:
            raise ValueError(f"unrecognized probe kind: {kind}")
        if not abs(residual) > 0:
            raise ArithmeticError("the actual residual is not certified nonzero")
        rate = (abs(residual).log() - bound.log() / 2) / a
        lower = decimal_bound[(kind, order)]
        assert rate > arb(lower)
        print(f"{kind} n={order}: log(sqrt(Q))/a > {lower}")
        print(f"  enclosing lower-bound expression: {rate.str(45)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--residual", type=Path, help="replay actual-residual ball data")
    args = parser.parse_args()
    ctx.prec = 640 if args.residual else 256
    for order, exponent in ((45, 937), (64, 869), (96, 775)):
        bound = compact_window_energy_upper(order, arb(50))
        log_bound = bound.log()
        assert log_bound < -exponent
        print(f"n={order}: log(energy upper bound) = {log_bound.str(40)}")
    if args.residual:
        replay_residual(args.residual)
