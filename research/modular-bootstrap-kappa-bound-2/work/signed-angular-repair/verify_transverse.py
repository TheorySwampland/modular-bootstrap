# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Replay the exact transverse Poisson normalization on a T-null Gaussian seed."""

import json
import mpmath as mp

mp.mp.dps = 180
coefficient = [mp.mpf(3) / 8, -mp.mpf(1) / 2, mp.mpf(1) / 8]


def transformed(t, u, v):
    return mp.fsum(
        c / mp.sqrt(t * t + n * n)
        * mp.exp(-mp.pi * t * (u * u + v * v) / (t * t + n * n))
        * mp.cos(2 * mp.pi * n * u * v / (t * t + n * n))
        for n, c in enumerate(coefficient)
    )


def partial(t, u, v):
    value = coefficient[0] * mp.exp(-mp.pi * v * v / t)
    value += mp.fsum(
        coefficient[n] / 2
        * (mp.exp(-mp.pi * (v - n * u) ** 2 / t)
           + mp.exp(-mp.pi * (v + n * u) ** 2 / t))
        for n in (1, 2)
    )
    return mp.exp(-mp.pi * t * u * u) * value / mp.sqrt(t)


records = []
for t in map(mp.mpf, ("0.7", "1", "2")):
    for y in map(mp.mpf, ("4", "6")):
        decay = mp.pi * t / (t * t + 4)
        cutoff = int(mp.ceil(y * mp.sqrt((mp.pi * t * y * y + 240) / decay)))
        row_terms = [transformed(t, mp.mpf(j) / y, y) for j in range(cutoff + 1)]
        row = row_terms[0] + 2 * mp.fsum(row_terms[1:])
        amplitude = mp.fsum(abs(c) / mp.sqrt(t * t + n * n)
                            for n, c in enumerate(coefficient))
        row_tail = (amplitude * mp.exp(-decay * y * y)
                    * y * mp.sqrt(mp.pi / decay)
                    * mp.erfc(mp.sqrt(decay) * cutoff / y))
        rhs_cutoff = 10
        rhs = 2 * y * mp.fsum(partial(t, n * y, y)
                              for n in range(1, rhs_cutoff + 1))
        rhs_tail = (2 * y / mp.sqrt(t)
                    * mp.exp(-mp.pi * t * (rhs_cutoff + 1) ** 2 * y * y)
                    / (1 - mp.exp(-mp.pi * t * (2 * rhs_cutoff + 3) * y * y)))
        bound = (2 * y / mp.sqrt(t) * mp.exp(-mp.pi * t * y * y)
                 / (1 - mp.exp(-3 * mp.pi * t * y * y)))
        roundoff_allowance = mp.mpf("1e-150") * mp.fsum(abs(x) for x in row_terms)
        assert abs(row - rhs) <= row_tail + rhs_tail + roundoff_allowance
        assert abs(row) + row_tail < bound
        scalar = row_terms[0]
        assert scalar > bound
        negative_mass = 2 * mp.fsum(-x for x in row_terms[1:] if x < 0)
        assert negative_mass + row_tail > scalar - bound
        negative_indices = [j for j, value in enumerate(row_terms) if value < 0]
        assert negative_indices
        records.append({
            "t": str(t), "y": str(y), "energy_floor": str(y * y / 2),
            "row_sum": mp.nstr(row, 18),
            "poisson_rhs": mp.nstr(rhs, 18),
            "universal_row_bound": mp.nstr(bound, 18),
            "scalar_over_row_bound": mp.nstr(scalar / bound, 12),
            "negative_mass_over_scalar": mp.nstr(negative_mass / scalar, 12),
            "first_negative_spin": negative_indices[0],
            "row_cutoff": cutoff,
            "absolute_row_tail_bound": mp.nstr(row_tail, 8),
        })

print(json.dumps({
    "status": "PASS", "precision_decimal_digits": mp.mp.dps,
    "seed": "exp(-pi*t*(u^2+v^2))*sin(pi*u*v)^4",
    "check": records,
    "scope": "Tail-controlled normalization and negative-mass diagnostics. The analytic report proves the general Poisson and Hardy conclusions."
}, indent=2))
