# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath", "numpy", "scipy"]
# ///
"""Bounded endpoint LP; stdout is the complete reproducible numerical record."""

import argparse
from fractions import Fraction
import json
import math

import mpmath as mp
import numpy as np
from scipy.optimize import linprog


def mfrac(x):
    return mp.mpf(x.numerator) / x.denominator


def cospi_fraction(x):
    x %= 2
    if x == 0:
        return mp.mpf(1)
    if x == 1:
        return mp.mpf(-1)
    if x in (Fraction(1, 2), Fraction(3, 2)):
        return mp.mpf(0)
    return mp.cospi(mfrac(x))


class Endpoint:
    def __init__(self, r, charge):
        self.label = r
        self.rfrac = Fraction(r)
        self.r = r = mfrac(self.rfrac)
        self.A = mp.mpf(charge)
        self.anglefrac = 1 / (1 + self.rfrac**2)
        self.phasefrac = (1 + self.rfrac**2) / (2 * (self.rfrac**2 + Fraction(1, 4)))
        self.c = cospi_fraction(self.anglefrac / 2)
        self.w = mp.mpf(".5") + self.c**2
        self.q = mp.pi * (r + 1 / r)
        self.m = mp.pi * r * (1 + r**2) / (r**2 + mp.mpf(".25"))
        self.d = mp.pi * r
        self.t = self.d / (1 + r**2)
        self.R0 = (1 + r**2) / r
        self.Rb = (1 + r**2) / mp.sqrt(r**2 + mp.mpf(".25"))
        self.RL = mp.sqrt(1 + r**2)
        self.cache = {}
        self.logK = self.vacuum_log()

    def vacuum_log(self):
        def f(rate, anglefrac):
            ordinary = mp.exp(8 * self.A * (rate - self.q)) * (
                1 - 2 * mp.exp(-4 * rate) * cospi_fraction(4 * anglefrac)
                + mp.exp(-8 * rate)
            )
            cusp = mp.exp(2 * self.A * rate - 8 * self.A * self.q) / 2 * (
                1 + 2 * mp.exp(-rate) * cospi_fraction(anglefrac) + mp.exp(-2 * rate)
            )
            return ordinary - cusp
        scaled = self.w * self.R0 * f(self.q, Fraction(0))
        scaled -= 2 * self.c * self.Rb * f(self.m, self.phasefrac)
        scaled += self.RL / 2 * f(self.d, Fraction(1))
        assert scaled > 0
        return 8 * self.A * self.q + mp.log(scaled)

    def is_null(self, spin):
        x = self.anglefrac
        return any((x.numerator * (spin + sign)) % (4 * x.denominator) == 0 for sign in (-1, 1))

    def phases(self, spin):
        if spin not in self.cache:
            p = mp.mpf(0) if spin % 2 == 0 or self.is_null(spin) else (
                cospi_fraction(self.anglefrac * spin / 2) - self.c
            )**2
            self.cache[spin] = (p, cospi_fraction(self.phasefrac * spin), cospi_fraction(4 * self.phasefrac * spin))
        return self.cache[spin]

    def log_primary(self, energy, spin):
        p, phase1, phase4 = self.phases(spin)
        parity = -1 if spin % 2 else 1
        rate = self.t if p else self.d
        e = energy
        def crossed(k, phase):
            return (
                self.w * self.R0 * mp.exp(-(k * self.q - rate) * e)
                - 2 * self.c * self.Rb * mp.exp(-(k * self.m - rate) * e) * phase
                + self.RL / 2 * mp.exp(-(k * self.d - rate) * e) * (parity if k == 1 else 1)
            )
        scaled = p if p else mp.mpf(0)
        scaled += -crossed(4, phase4) + parity * crossed(1, phase1) / 2
        if scaled == 0:
            return 0, mp.ninf
        return int(mp.sign(scaled)), mp.log(abs(scaled)) - rate * e - self.logK


def sample(charge, endpoints):
    A = mp.mpf(charge)
    gap = mp.mpf(".8038") * A
    point = set()
    for offset in ("0", ".01", ".1", ".5", "1", "2", "4", "8", "16"):
        e = gap + mp.mpf(offset)
        point.update((mp.nstr(e, 40), j) for j in range(int(mp.floor(e)) + 1))
    for factor in ("1", "1.2", "1.5", "2", "3", "5", "8", "12", "20", "35", "50", "75", "100"):
        e = A * mp.mpf(factor)
        if e <= gap + 16:
            continue
        upper = int(mp.floor(e))
        spins = set(range(13))
        for frac in (".01", ".1", ".25", ".5", ".75", ".9", ".99", "1"):
            base = int(mp.floor(mp.mpf(frac) * e))
            spins.update(base + off for off in (-1, 0, 1))
        for basis in endpoints:
            modulus = 4 * basis.anglefrac.denominator // math.gcd(basis.anglefrac.numerator, 4 * basis.anglefrac.denominator)
            for residue in (-1, 1):
                for j in (modulus + residue, (upper - residue) // modulus * modulus + residue):
                    spins.update(j + off for off in (-2, -1, 0, 1, 2))
        point.update((mp.nstr(e, 40), j) for j in spins if 0 <= j <= upper)
    return sorted(((mp.mpf(e), j) for e, j in point), key=lambda x: (x[0], x[1]))


def nstr(x):
    return mp.nstr(x, 35)


def run(charge, grid):
    endpoints = [Endpoint(r, charge) for r in grid]
    points = sample(charge, endpoints)
    rows = []
    matrix = []
    spread = []
    sign_count = 0
    for e, j in points:
        values = [basis.log_primary(e, j) for basis in endpoints]
        sign_count += sum(sign < 0 for sign, _ in values)
        maximum = max(log for _, log in values)
        logs = [log for _, log in values]
        rows.append(values)
        matrix.append([float(sign * mp.exp(log - maximum)) for sign, log in values])
        spread.append(max(logs) - min(logs))
    matrix = np.asarray(matrix)
    count = len(endpoints)
    lp = []
    for bound in (10, 1000):
        result = linprog(
            np.ones(2 * count), A_ub=np.hstack((-matrix, matrix)),
            b_ub=np.zeros(len(points)), A_eq=np.asarray([[1.] * count + [-1.] * count]),
            b_eq=[-1.], bounds=[(0, bound)] * (2 * count), method="highs",
        )
        record = {"bound": bound, "success": bool(result.success), "message": result.message}
        if result.success:
            coef = [mp.mpf(float(x)) for x in result.x[:count] - result.x[count:]]
            minimum = mp.inf
            negative = 0
            worst = None
            for (e, j), values in zip(points, rows):
                scale = max(log for _, log in values)
                value = mp.fsum(co * sign * mp.exp(log - scale) for co, (sign, log) in zip(coef, values))
                if value < 0:
                    negative += 1
                if value < minimum:
                    minimum = value
                    worst = {"E": nstr(e), "J": j}
            record.update(coefficient=[nstr(x) for x in coef], l1=nstr(sum(map(abs, coef))),
                          vacuum=nstr(sum(coef)), negative_rechecked_row=negative,
                          minimum_row_normalized=nstr(minimum), worst=worst)
        margin_lp = linprog(
            np.asarray([0.] * count + [-1.]), A_ub=np.column_stack((-matrix, np.ones(len(points)))),
            b_ub=np.zeros(len(points)), A_eq=np.asarray([[1.] * count + [0.]]), b_eq=[-1.],
            bounds=[(-bound, bound)] * count + [(None, None)], method="highs",
        )
        margin_record = {"success": bool(margin_lp.success), "message": margin_lp.message}
        if margin_lp.success:
            margin_coef = [mp.mpf(float(x)) for x in margin_lp.x[:-1]]
            normalization = -sum(margin_coef)
            assert normalization > 0
            margin_coef = [x / normalization for x in margin_coef]
            margin_values = [mp.fsum(co * sign * mp.exp(log - max(v[1] for v in values))
                            for co, (sign, log) in zip(margin_coef, values)) for values in rows]
            tail_witness = []
            for factor in (200, 400, 816):
                energy = factor * mp.mpf(charge)
                for spin in (0, 3):
                    values = [basis.log_primary(energy, spin) for basis in endpoints]
                    scale = max(log for _, log in values)
                    total = mp.fsum(co * sign * mp.exp(log - scale) for co, (sign, log) in zip(margin_coef, values))
                    tail_witness.append({"E": nstr(energy), "J": spin, "sign": int(mp.sign(total)),
                                         "logabs": nstr(scale + mp.log(abs(total)))})
            dual = [-mp.mpf(float(x)) for x in margin_lp.ineqlin.marginals]
            assert min(dual) >= 0
            vector = [mp.mpf(0)] * count
            support = []
            for weight, point, values in zip(dual, points, rows):
                if weight == 0:
                    continue
                scale = max(log for _, log in values)
                support.append({"E": nstr(point[0]), "J": point[1], "weight": nstr(weight)})
                for i, (sign, log) in enumerate(values):
                    vector[i] += weight * sign * mp.exp(log - scale)
            center = (max(vector) + min(vector)) / 2
            upper = -center + bound * mp.fsum(abs(x - center) for x in vector)
            margin_record.update(margin=float(margin_lp.x[-1]),
                                 coefficient=[nstr(x) for x in margin_coef], vacuum=nstr(sum(margin_coef)),
                                 negative_rechecked_row=sum(x < 0 for x in margin_values),
                                 minimum_rechecked_row=nstr(min(margin_values)),
                                 outside_band_point=tail_witness,
                                 dual_weight_sum=nstr(sum(dual)), dual_support=support,
                                 dual_center=nstr(center), box_certificate_upper=nstr(upper),
                                 evaluated_box_certificate_passes=bool(upper < 0))
        record["max_min_margin"] = margin_record
        lp.append(record)
    output = {
        "A": str(charge), "gap": nstr(mp.mpf(".8038") * mp.mpf(charge)), "grid": grid,
        "sample_count": len(points), "sample_energy_max": nstr(max(e for e, _ in points)),
        "negative_basis_entry": sign_count,
        "logK": [nstr(b.logK) for b in endpoints],
        "row_log_spread_min": nstr(min(spread)), "row_log_spread_max": nstr(max(spread)),
        "float_zero_entry_count": np.sum(matrix == 0, axis=0).tolist(), "LP": lp,
    }
    if grid[:2] == [".1", ".15"]:
        assert sign_count == 0
        logeps_sample = mp.log(2) + max(values[0][1] - values[1][1] for values in rows)
        cold, warm = endpoints[:2]
        Emax = 100 * mp.mpf(charge)
        logeps_band = mp.log(640) + warm.logK - cold.logK + (warm.d - cold.t) * Emax
        pair = []
        for kind, logeps in (("sampled", logeps_sample), ("entire_finite_band", logeps_band)):
            assert logeps < 0
            # b_c=-1/(1-eps), b_w=eps/(1-eps). Keep cancellation symbolic.
            margins = [mp.expm1(logeps + values[1][1] - values[0][1]) for values in rows]
            def scalar_ratio(energy):
                return logeps + warm.log_primary(energy, 0)[1] - cold.log_primary(energy, 0)[1]
            root = mp.findroot(scalar_ratio, (Emax, Emax * 2))
            witness = root + mp.mpf(charge)
            tail = []
            for rate_basis in (cold, warm):
                saddle = 8 * mp.pi**2 * (mp.mpf(charge) + mp.mpf(".25")) / rate_basis.t**2
                phase_zero = mp.mpf(charge) + mp.mpf(".625") + mp.nint(saddle - mp.mpf(charge) - mp.mpf(".625"))
                for label, energy in (("generic_saddle", saddle), ("nearest_k0_zero", phase_zero)):
                    spin = 3
                    cold_log = cold.log_primary(energy, spin)[1]
                    warm_log = warm.log_primary(energy, spin)[1]
                    relative = mp.expm1(logeps + warm_log - cold_log)
                    tail.append({"r_saddle": rate_basis.label, "kind": label, "E": nstr(energy), "J": spin,
                                 "sign": int(mp.sign(relative)),
                                 "logabs": nstr(cold_log + mp.log(abs(relative)) - mp.log1p(-mp.exp(logeps)))})
            pair.append({
                "kind": kind, "log_epsilon": nstr(logeps), "log10_epsilon": nstr(logeps / mp.log(10)),
                "minimum_sample_margin_relative_to_cold": nstr(min(margins)),
                "scalar_zero_E": nstr(root), "scalar_zero_E_over_A": nstr(root / mp.mpf(charge)),
                "negative_witness_E": nstr(witness), "negative_witness_J": 0,
                "negative_witness_margin_relative_to_cold": nstr(mp.expm1(scalar_ratio(witness))),
                "thermal_repair_tail_point": tail,
                "primary_at_gap_scalar_signed_log": {
                    "sign": 1,
                    "logabs": nstr(cold.log_primary(mp.mpf(".8038") * mp.mpf(charge), 0)[1]
                        + mp.log(mp.expm1(scalar_ratio(mp.mpf(".8038") * mp.mpf(charge))))
                        - mp.log1p(-mp.exp(logeps)))
                },
            })
        output["positive_finite_band_pair"] = pair
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--charge", default="100")
    parser.add_argument("--precision", type=int, default=100)
    parser.add_argument("--near-one", action="store_true")
    args = parser.parse_args()
    mp.mp.dps = args.precision
    grid = [".97", ".975", ".98", ".985", ".99", ".995", "1"] if args.near_one else [".1", ".15", ".2", ".3", ".4", ".6", ".8", "1"]
    print(json.dumps({"precision": args.precision, "result": run(args.charge, grid),
        "scope": "Finite physical sample LP. A positive finite-band pair has an explicit negative scalar tail. No global separator or kappa bound is claimed."}, indent=2))


if __name__ == "__main__":
    main()
