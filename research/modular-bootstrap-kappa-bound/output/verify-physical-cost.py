#!/usr/bin/env python3
"""Validated finite-scale exact physical-window moment cost.

Run with uv run --no-project --with python-flint==0.9.0 python -B <script>.
Uses validated complex-ball integration; every branch operation forwards the
integrator's analyticity flag. This is not a full modular-repair certificate.
"""
import argparse
import json
from math import factorial
from pathlib import Path
import time

import flint
from flint import acb, arb, arb_mat, ctx


class PhysicalCost:
    def __init__(self, a, count, tolerance_bits):
        self.a = a
        self.count = count
        self.b = arb(a)/10
        self.pi = arb.pi()
        self.lam = self.pi*a
        self.c = self.lam/2
        self.epsilon0 = arb(1)/(2**20*66**6)
        self.orders = list(range(32, 32+count))
        self.iv = {n: self.lam.bessel_i(n) for n in range(32, 34+count)}
        self.d = {n: self.iv[n]-self.iv[n+1] for n in range(32, 33+count)}
        if not all(value > 0 for value in self.d.values()):
            raise ArithmeticError("Normalizer positivity was not enclosed.")
        self.qscale = {n: self.c**n/factorial(n) for n in self.iv}
        self.alpha = self.pi*(arb(a).sqrt()+arb(a-2).sqrt())
        self.alpha_small = 2*self.pi**2/self.alpha
        self.tolerance = arb(2)**(-tolerance_bits)
        self.calls = 0

    def window(self, x, order):
        q = [(self.c**2*x).hypgeom_0f1(n+1)*self.qscale[n]
             for n in range(order, order+3)]
        return ((x**order*q[0]-q[1])/self.d[order]
                -(x**(order+1)*q[1]-q[2])/self.d[order+1])

    def k(self, x, order, analytic):
        weight = (self.epsilon0*(2*self.pi*self.a*(1-x).sqrt(analytic=analytic)).exp()
                  /((1-x)*(self.a*(5-x)/4+1)**10))
        return weight*self.window(x, order)

    def chi(self, v):
        # sinh(z)/z = 0F1(3/2, z^2/4); this expression is entire in v.
        return ((self.alpha**2*v/4).hypgeom_0f1(arb(3)/2)
                *(self.alpha_small**2*v/4).hypgeom_0f1(arb(3)/2))

    def integrate(self, function, left, right):
        self.calls += 1
        value = acb.integral(function, left, right, rel_tol=self.tolerance,
                             abs_tol=self.tolerance, eval_limit=200000,
                             depth_limit=80)
        if not value.is_finite() or not value.imag.contains(0):
            raise ArithmeticError(f"Unusable integral enclosure: {value}")
        return value.real

    def gram_entry(self, first, second):
        def integrand(x, analytic):
            one = self.k(x, first, analytic)
            if first == second:
                return one*one
            return one*self.k(x, second, analytic)
        return self.integrate(integrand, arb(4)/25, arb(1)/5)

    def source_row(self, order, spin):
        if spin == 0:
            def integrand(energy, analytic):
                return (32*self.pi**4*energy*self.chi(energy)**2
                        *self.window(1-4*energy/self.a, order))
            return self.integrate(integrand, 0, self.b)
        if arb(spin) >= self.b:
            return arb(0)
        end = (self.b**2-spin**2).sqrt()

        def integrand(t, analytic):
            energy = (spin**2+t*t).sqrt(analytic=analytic)
            numerator = (32*self.pi**4*t*t/energy
                         *self.chi(energy+spin)*self.chi(energy-spin))
            return numerator*self.window(1-4*energy/self.a, order)
        return self.integrate(integrand, 0, end)

    def uniform_window_bound(self, order):
        return ((self.iv[order]+self.iv[order+1])/self.d[order]
                +(self.iv[order+1]+self.iv[order+2])/self.d[order+1])


def ball_data(value):
    # Saving only display precision can destroy invertibility of a certified
    # but ill-conditioned matrix. Retain the full working precision and guard.
    return {"enclosure": value.str(ctx.dps+20, more=True),
            "internal_relative_accuracy_bits": int(value.rel_accuracy_bits())}


def cost_bounds(model, gram, source):
    inverse = gram.inv()
    if not all(inverse[i, i] > 0 for i in range(model.count)):
        raise ArithmeticError("Inverse diagonal positivity was not enclosed.")
    norm_squared = (source.transpose()*inverse*source)[0, 0]
    if not norm_squared > 0:
        raise ArithmeticError("Quadratic source norm positivity was not enclosed.")
    norm = norm_squared.sqrt()
    remainder_mass = (1536*model.a*model.b**2
                      *(2*model.pi*(model.a*model.b).sqrt()).exp())
    remainder_norm = remainder_mass*sum(
        (model.uniform_window_bound(order)*inverse[i, i].sqrt()
         for i, order in enumerate(model.orders)), arb(0))
    degree = 2*(model.count-1)+66
    markov = arb(6*(degree+1)*(5*degree+model.a+4)*(1+degree**2))
    lower = (norm-remainder_norm)*5
    upper = 2*markov.sqrt()*(norm+remainder_norm)
    profile_upper = (3*markov).sqrt()*(norm+remainder_norm)
    if not lower > 0:
        raise ArithmeticError("The remainder swallowed the finite lower bound.")
    return norm, remainder_norm, lower, upper, profile_upper


def replay(path, precision_bits):
    data = json.loads(path.read_text())
    ctx.prec = max(precision_bits, data["dependency"]["precision_bits"]+64)
    count = data["parameters"]["N"]+1
    model = PhysicalCost(data["parameters"]["a"], count, 32)
    gram = arb_mat([[arb(cell["enclosure"]) for cell in row] for row in data["gram"]])
    source = arb_mat([[arb(cell["enclosure"])] for cell in data["source_q1"]])
    _, _, lower, upper, profile_upper = cost_bounds(model, gram, source)
    budget = arb(data["budget"])
    if not (lower > 0 and upper < budget and profile_upper < budget):
        raise ArithmeticError("Saved matrix data did not reproduce the budget certificate.")
    print("Serialized matrix replay: PASS", flush=True)
    print("Actual cost lower bound:", lower, flush=True)
    print("Actual cost upper bound:", upper, flush=True)
    print("Explicit profile upper bound:", profile_upper, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", type=int, default=200)
    parser.add_argument("--N", type=int, default=4)
    parser.add_argument("--bits", type=int, default=256)
    parser.add_argument("--tolerance-bits", type=int, default=180)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--budget", default="0.001")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.output is None:
        args.output = Path(__file__).with_name(f"physical-cost-{args.N}-certificate.json")
    if flint.__version__ != "0.9.0":
        raise RuntimeError("Use the pinned python-flint==0.9.0 dependency.")
    if args.replay:
        replay(args.replay, args.bits)
        return
    if args.a < 100 or args.N < 0 or args.a % 10:
        raise ValueError("This pilot requires a >= 100 divisible by 10 and N >= 0.")
    ctx.prec = args.bits
    ctx.threads = 1
    started = time.monotonic()
    model = PhysicalCost(args.a, args.N+1, args.tolerance_bits)
    if args.smoke:
        print("G00", model.gram_entry(32, 32), flush=True)
        print("b0 scalar", model.source_row(32, 0), flush=True)
        print("elapsed_seconds", time.monotonic()-started, flush=True)
        return

    count = args.N+1
    gram = arb_mat(count, count)
    for i, first in enumerate(model.orders):
        for j in range(i, count):
            value = model.gram_entry(first, model.orders[j])
            gram[i, j] = gram[j, i] = value
        print(f"Gram row {i+1}/{count} enclosed", flush=True)
    inverse = gram.inv()
    if not all(inverse[i, i] > 0 for i in range(count)):
        raise ArithmeticError("Inverse diagonal positivity was not enclosed.")

    source = arb_mat(count, 1)
    row_records = []
    for i, order in enumerate(model.orders):
        total = arb(0)
        for spin in range(args.a//10+1):
            value = model.source_row(order, spin)
            total += value if spin == 0 else 2*value
            row_records.append({"order": order, "spin": spin,
                                "parity_multiplicity": 1 if spin == 0 else 2,
                                **ball_data(value)})
        source[i, 0] = total
        print(f"Source moment {i+1}/{count} enclosed over every spin", flush=True)

    norm, remainder_norm, lower, upper, profile_upper = cost_bounds(model, gram, source)
    result = {
        "format_version": 2,
        "scope": "Validated finite-a relative cost of exact scalar-shell matching of the actual vacuum-only all-spin source moments; no threshold, full Schur-energy, modular-repair or spectrum certificate",
        "dependency": {"python_flint": flint.__version__,
                       "flint": flint.__FLINT_VERSION__,
                       "precision_bits": args.bits, "threads": 1},
        "serialization": "Arb outward decimal balls at ctx.dps+20 digits; accuracy field describes the internal ball before serialization",
        "integration": "Finite returned balls supply the enclosure; requested tolerance is a goal and is not used as an asserted error bound",
        "parameters": {"a": args.a, "N": args.N, "order_min": 32,
                       "order_max": 32+args.N, "kappa": "1/10",
                       "beta": "1/5", "gamma": "1/4",
                       "shell_x_interval": ["4/25", "1/5"],
                       "tolerance_bits": args.tolerance_bits},
        "analytic_premises": [
            "Exact physical-window and denominator-one vacuum formulas",
            "Positive Gram matrix and polynomial L1/L2 comparison in physical-cost-gram.md",
            "V2/V6 remainder <= 512 a E exp(2 pi sqrt(aE)) on every physical row",
            "Integrated spin measure <= 3 b^2 and positive-series window bounds"
        ],
        "gram": [[ball_data(gram[i,j]) for j in range(count)] for i in range(count)],
        "source_q1": [ball_data(source[i,0]) for i in range(count)],
        "source_q1_row": row_records,
        "quadratic_q1_norm": ball_data(norm),
        "quadratic_remainder_norm_upper": ball_data(remainder_norm),
        "actual_cost_lower_bound": ball_data(lower),
        "actual_cost_upper_bound": ball_data(upper),
        "explicit_profile_upper_bound": ball_data(profile_upper),
        "budget": args.budget,
        "actual_cost_below_budget": bool(upper < arb(args.budget)),
        "explicit_profile_below_budget": bool(profile_upper < arb(args.budget)),
        "actual_cost_below_one": bool(upper < 1),
        "integral_count": model.calls,
        "elapsed_seconds": time.monotonic()-started
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("Actual cost lower bound:", lower, flush=True)
    print("Actual cost upper bound:", upper, flush=True)
    print("Explicit profile upper bound:", profile_upper, flush=True)
    print(f"Wrote {args.output}; {model.calls} validated integrals", flush=True)


if __name__ == "__main__":
    main()
