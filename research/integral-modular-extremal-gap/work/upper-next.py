"""Scalar interval certificate for the 0.11674782 asymptotic gap bound.

The primary angular constant is newly certified in upper-primary-165.json.
The unchanged vacuum angular and mixed-real certificates, Barnes estimate, and
swapping theorem are proved inputs from the accepted upper-bound audit. This
script checks the changed scalar interfaces over full rounding boxes.
"""

import hashlib
import importlib.util
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp


# Imported helper modules are read-only, including their bytecode cache.
sys.dont_write_bytecode = True
SOURCE = (
    Path(__file__).resolve().parents[2]
    / "modular-bootstrap-kappa-bound-2/work/upper-bound-audit/source"
)
spec = importlib.util.spec_from_file_location(
    "accepted_round20", SOURCE / "round-20-checks.py"
)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
iv, agm, outward = old.iv, old.agm, old.outward

SCALES = [F(61799, 50000), F(123599, 100000), F(309, 250)]
MU = F(11674782, 10**8)
GAMMA = F(11311494, 10**9)
Z_BOUNDARY = F(10602078, 10**8)
WEIGHTS = [F(1387004915225, 10**18), F(693502460741, 10**18), F(0)]
BOX_WIDTH = F(1, 10**24)
HIGH_PROBE = F(313357, 500000000000)


def record(value):
    return outward(value, 40)


def main():
    mp.mp.dps = 160
    mp.iv.dps = 130
    boxes = [
        [
            mp.iv.mpf([iv(L * n).a, (iv(L * n) + iv(BOX_WIDTH)).b])
            for _, _, n in old.SHAPES
        ]
        for L in SCALES
    ]
    for L, row in zip(SCALES, boxes):
        for strength, (_, _, n) in zip(row, old.SHAPES):
            u = strength / iv(L)
            assert u.a > iv(F(999, 1000) * n).b
            assert u.b < iv(F(1001, 1000) * n).a

    Lmax = SCALES[-1]
    damping = 2 + 48 * Lmax * F(999, 1000) * old.N0 - F(33, 20) * Lmax
    vacuum_damping = 2 + 48 * Lmax * F(999, 1000) * old.N0 - Lmax
    real_lower = 1 + Lmax * (F(3141, 10000) - 1)
    assert damping > F(1, 20_000)
    assert vacuum_damping > F(4, 5)
    assert real_lower > F(3, 20)
    # This smaller mixing coefficient lies in the accepted positive-kernel
    # interpolation interval without changing its HMR premise.
    assert 0 < GAMMA < F(113703, 10**7) < F(1, 85)

    totals = [sum(row, iv(0)) for row in boxes]
    thresholds = [iv(F(1, 8)) + 3 * total for total in totals]
    assert thresholds[0].b < thresholds[1].a
    assert thresholds[1].b < thresholds[2].a
    G = lambda z: z * (1 - z) / (4 * (z * (1 - z) + 2))
    zb = iv(Z_BOUNDARY)
    primary_sign = iv(GAMMA) - G(zb)
    primary_nome = mp.iv.exp(-mp.iv.pi * agm(zb) / agm(1 - zb))
    assert primary_sign.a > iv(F(4, 10**10)).b
    assert primary_nome.b < iv(F(1, 128)).a

    family = []
    for index, (L, row) in enumerate(zip(SCALES, boxes), 1):
        vacuum_root, root_proof = old.root_bracket(
            row, iv(0), (mp.mpf(".893"), mp.mpf(".894"))
        )
        assert vacuum_root.a > iv(F(893, 1000)).b
        assert vacuum_root.b < iv(F(447, 500)).a
        boundary_map = old.stationary(zb, row)
        gap_margin = iv(MU) - boundary_map
        vacuum_sign = G(vacuum_root) - iv(GAMMA)
        vacuum_phase = old.phase(vacuum_root, iv(0), row)
        vacuum_nome = mp.iv.exp(
            -mp.iv.pi * agm(vacuum_root) / agm(1 - vacuum_root)
        )
        assert gap_margin.a > iv(F(4, 10**10)).b
        assert vacuum_sign.a > iv(F(5, 10**10)).b
        assert vacuum_phase.a > iv(F(41, 500)).b
        assert vacuum_nome.a > iv(F(271, 2000)).b
        assert vacuum_nome.b < iv(F(137, 1000)).a
        family.append(
            {
                "index": index,
                "scale": str(L),
                "vacuum_root": root_proof,
                "M_at_primary_boundary": record(boundary_map),
                "gap_margin": record(gap_margin),
                "vacuum_sign_margin": record(vacuum_sign),
                "vacuum_phase": record(vacuum_phase),
                "vacuum_nome": record(vacuum_nome),
            }
        )

    # This is the accepted open-endpoint real-vacuum bound with the new,
    # slightly larger strength maximum. The auxiliary H_l<128 estimate and
    # monotonicity of g(z) are unchanged proved inputs.
    nmax = iv(Lmax * F(1001, 1000) * old.N0)
    start, end = F(1, 50), F(447, 500)
    constant = nmax * (mp.iv.log(128) + 16 * mp.iv.log(2))
    alpha = iv(F(1, 12)) + 6 * nmax
    small = -alpha * mp.iv.log(1 - iv(start)) + constant
    assert small.b < iv(F(8, 125)).a
    real_upper = []
    for i in range(300):
        left, right = [start + (end - start) * F(i + k, 300) for k in [0, 1]]
        zl = iv(left)
        g = mp.iv.log(16 / zl) - mp.iv.pi * agm(zl) / agm(1 - zl)
        upper = -alpha * mp.iv.log(1 - iv(right)) - g / 6 + constant
        assert upper.b < iv(F(8, 125)).a
        real_upper.append(upper)

    # Endpoint donors: the high donor uses an explicitly fixed rational
    # probe; its global optimality is neither assumed nor needed.
    endpoint = lambda total: -(1 + 8 * total) * mp.iv.log(2)
    edges = [(0, 1), (1, 2), (2, 0)]
    cycle, gains, margins = [], [], []
    for receiver, donor in edges:
        high = donor < receiver
        guess = (
            6
            * abs(mp.mpf(totals[donor].a) - mp.mpf(totals[receiver].a))
            / mp.mpf(thresholds[donor].a)
        )
        z, root_proof = old.root_bracket(
            boxes[donor],
            thresholds[receiver],
            (guess * mp.mpf(".9"), guess * mp.mpf("1.1")),
            high,
        )
        if high:
            z = iv(HIGH_PROBE)
        gain = old.phase(z, thresholds[receiver], boxes[donor]) - endpoint(
            totals[receiver]
        )
        if high:
            gain += (iv(F(1, 4)) + 6 * totals[donor]) * mp.iv.log(1 - z)
        margin = iv(WEIGHTS[donor]) + gain - iv(WEIGHTS[receiver])
        assert margin.a > iv(F(18, 10**9)).b
        gains.append(gain)
        margins.append(margin)
        cycle.append(
            {
                "edge": f"{receiver + 1}->{donor + 1}",
                "root_bracket": root_proof,
                "uses_fixed_high_probe": high,
                "fixed_high_probe": str(HIGH_PROBE) if high else None,
                "gain": record(gain),
                "weighted_margin": record(margin),
            }
        )
    assert sum(gains, iv(0)).a > iv(F(55, 10**9)).b
    norm = 25 * mp.iv.log(10) * nmax - iv(F(41, 500))
    assert norm.b < -iv(F(3, 100)).b

    result = {
        "scope": __doc__.strip(),
        "status": "PASS",
        "interval_decimal_precision": mp.iv.dps,
        "AGM_steps": 24,
        "mu": str(MU),
        "gamma": str(GAMMA),
        "primary_boundary": str(Z_BOUNDARY),
        "scales": [str(L) for L in SCALES],
        "exponential_weights": [str(w) for w in WEIGHTS],
        "strength_box_width": str(BOX_WIDTH),
        "primary_damping_exact": str(damping),
        "vacuum_damping_exact": str(vacuum_damping),
        "mixed_real_lower_exact": str(real_lower),
        "mixed_real_margin_above_3_over_20": str(real_lower - F(3, 20)),
        "primary_sign_margin": record(primary_sign),
        "primary_nome": record(primary_nome),
        "family": family,
        "thresholds": [record(t) for t in thresholds],
        "cycle": cycle,
        "cycle_sum": record(sum(gains, iv(0))),
        "real_vacuum_small_interval_upper": record(small),
        "real_vacuum_maximum_upper": record(
            max(real_upper, key=lambda x: mp.mpf(x.b))
        ),
        "real_vacuum_cover": {"domain": "(0,0.894]", "middle_cells": 300},
        "normalization_exponent": record(norm),
        "helper_sha256": {
            f"round-{round_index}-checks.py": hashlib.sha256(
                (SOURCE / f"round-{round_index}-checks.py").read_bytes()
            ).hexdigest()
            for round_index in range(16, 21)
        },
        "new_global_cover_performed": True,
        "new_global_cover": "upper-primary-165.json",
        "new_global_cover_sha256": hashlib.sha256(
            Path(__file__).with_name("upper-primary-165.json").read_bytes()
        ).hexdigest(),
        "inherited_positive_HMR_kernel_theorem": True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                key: result[key]
                for key in [
                    "status",
                    "mu",
                    "primary_damping_exact",
                    "mixed_real_lower_exact",
                    "primary_sign_margin",
                    "cycle_sum",
                    "real_vacuum_maximum_upper",
                ]
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
