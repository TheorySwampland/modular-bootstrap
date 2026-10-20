"""Scalar interval certificate for the 0.11648086 asymptotic gap bound.

New primary, vacuum, and mixed-real continuous covers are stored separately.
The accepted Barnes, positive-kernel, and swapping inputs are unchanged. This
script evaluates the new fifteen-shape family over its entire rounding boxes.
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
SHAPE_FILE = Path(__file__).with_name("upper-measure-candidate.json")
SHAPE_DATA = json.loads(SHAPE_FILE.read_text())
old.SHAPES = [(row["J"], row["B"], F(row["n"])) for row in SHAPE_DATA["shape"]]
old.N0 = sum((n for _, _, n in old.SHAPES), F(0))

SCALES = [F(49999, 50000), F(99999, 100000), F(1)]
MU = F(11648086, 10**8)
GAMMA = F(13916369, 1250000000)
Z_BOUNDARY = F(10404021, 10**8)
WEIGHTS = [F(1965996611722, 10**18), F(982998312400, 10**18), F(0)]
BOX_WIDTH = F(1, 10**24)
HIGH_PROBE = F(452250587, 500000000000000)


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
    damping = 2 + 48 * Lmax * F(999, 1000) * old.N0 - F(511, 250) * Lmax
    vacuum_damping = 2 + 48 * Lmax * F(999, 1000) * old.N0 - F(3, 2) * Lmax
    real_lower = 1 + Lmax * (F(1, 50) - 1)
    assert damping > F(1, 500)
    assert vacuum_damping > F(1, 2)
    assert real_lower >= F(1, 50)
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
            row, iv(0), (mp.mpf(".895"), mp.mpf(".896"))
        )
        assert vacuum_root.a > iv(F(179, 200)).b
        assert vacuum_root.b < iv(F(112, 125)).a
        boundary_map = old.stationary(zb, row)
        gap_margin = iv(MU) - boundary_map
        vacuum_sign = G(vacuum_root) - iv(GAMMA)
        vacuum_phase = old.phase(vacuum_root, iv(0), row)
        vacuum_nome = mp.iv.exp(
            -mp.iv.pi * agm(vacuum_root) / agm(1 - vacuum_root)
        )
        assert gap_margin.a > iv(F(4, 10**10)).b
        assert vacuum_sign.a > iv(F(5, 10**10)).b
        assert vacuum_phase.a > iv(F(43, 500)).b
        assert vacuum_nome.a > iv(F(1377, 10000)).b
        assert vacuum_nome.b < iv(F(1381, 10000)).a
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

    # Recompute the accepted open-endpoint real-vacuum estimate with the new
    # strengths and endpoint. The H_l<128 estimate is established below for
    # the new shape parameters; monotonicity of g(z) is the unchanged input.
    jmax = max(J for J, _, _ in old.SHAPES)
    bmax = max(B for _, B, _ in old.SHAPES)
    assert (1 + F(jmax, 4096))**2 + F(bmax, 4096)**2 < 128
    nmax = iv(Lmax * F(1001, 1000) * old.N0)
    start, end = F(1, 50), F(112, 125)
    constant = nmax * (mp.iv.log(128) + 16 * mp.iv.log(2))
    alpha = iv(F(1, 12)) + 6 * nmax
    small = -alpha * mp.iv.log(1 - iv(start)) + constant
    assert small.b < iv(F(7, 100)).a
    real_upper = []
    for i in range(300):
        left, right = [start + (end - start) * F(i + k, 300) for k in [0, 1]]
        zl = iv(left)
        g = mp.iv.log(16 / zl) - mp.iv.pi * agm(zl) / agm(1 - zl)
        upper = -alpha * mp.iv.log(1 - iv(right)) - g / 6 + constant
        assert upper.b < iv(F(7, 100)).a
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
        assert margin.a > iv(F(26, 10**9)).b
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
    assert sum(gains, iv(0)).a > iv(F(80, 10**9)).b
    norm = 25 * mp.iv.log(10) * nmax - iv(F(43, 500))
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
        "real_phase_slope_lower": "1/1200",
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
        "real_vacuum_cover": {"domain": "(0,0.896]", "middle_cells": 300},
        "normalization_exponent": record(norm),
        "helper_sha256": {
            f"round-{round_index}-checks.py": hashlib.sha256(
                (SOURCE / f"round-{round_index}-checks.py").read_bytes()
            ).hexdigest()
            for round_index in range(16, 21)
        },
        "new_global_cover_performed": True,
        "new_global_cover": ["upper-measure-primary.json", "upper-measure-vacuum.json", "upper-measure-real.json"],
        "shape": SHAPE_DATA["shape"],
        "shape_sha256": hashlib.sha256(SHAPE_FILE.read_bytes()).hexdigest(),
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
