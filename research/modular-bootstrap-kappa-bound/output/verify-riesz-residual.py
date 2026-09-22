#!/usr/bin/env python3
"""Validated omitted moments of the exact actual-source Riesz profile.

Reuses a saved Gram certificate and its audited integral implementation.
The result concerns the specified finite profile, not asymptotic feasibility.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import time

import flint
from flint import arb, arb_mat, ctx


def load_model():
    path = Path(__file__).resolve().parents[1]/"output/verify-physical-cost.py"
    spec = importlib.util.spec_from_file_location("physical_cost", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=Path(__file__).resolve().parents[1]/"output/physical-cost-12-certificate.json")
    parser.add_argument("--order", type=int, nargs="+", default=[45, 64])
    parser.add_argument("--bits", type=int, default=512)
    parser.add_argument("--tolerance-bits", type=int, default=400)
    parser.add_argument("--gram-refinement", type=Path)
    parser.add_argument("--reuse-integral", type=Path)
    parser.add_argument("--threshold-window", action="store_true")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("riesz-residual.json"))
    args = parser.parse_args()
    if flint.__version__ != "0.9.0":
        raise RuntimeError("Use python-flint==0.9.0.")
    ctx.prec = args.bits
    ctx.threads = 1
    module, implementation_hash = load_model()
    certificate_bytes = args.certificate.read_bytes()
    certificate_hash = hashlib.sha256(certificate_bytes).hexdigest()
    data = json.loads(certificate_bytes)
    expected = {"order_min": 32, "kappa": "1/10", "beta": "1/5",
                "gamma": "1/4", "shell_x_interval": ["4/25", "1/5"]}
    if any(data["parameters"].get(k) != v for k, v in expected.items()):
        raise ValueError("The saved certificate uses another physical model.")
    a, count = data["parameters"]["a"], data["parameters"]["N"]+1
    if any(n < 32 or n < 32+count for n in args.order):
        raise ValueError("Probe orders must be above the matched order band.")
    model = module.PhysicalCost(a, max(args.order)-31, args.tolerance_bits)
    gram = arb_mat([[arb(x["enclosure"]) for x in row] for row in data["gram"]])
    source = arb_mat([[arb(x["enclosure"])] for x in data["source_q1"]])
    refinement_hash = None
    if args.gram_refinement:
        if args.gram_refinement.exists():
            refinement = json.loads(args.gram_refinement.read_text())
            if refinement["source_certificate_sha256"] != certificate_hash:
                raise ValueError("Gram refinement belongs to another source certificate.")
            gram = arb_mat([[arb(x["enclosure"]) for x in row] for row in refinement["gram"]])
        else:
            for i in range(count):
                for j in range(i, count):
                    gram[i, j] = gram[j, i] = model.gram_entry(32+i, 32+j)
                print("Refined Gram row", i+1, "of", count, flush=True)
            refinement = {
                "scope": "Higher-precision enclosure of the same Gram matrix; the original source vector is reused",
                "source_certificate_sha256": certificate_hash,
                "dependency": {"python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
                               "precision_bits": args.bits, "threads": 1},
                "tolerance_bits": args.tolerance_bits,
                "gram": [[module.ball_data(gram[i, j]) for j in range(count)] for i in range(count)],
                "integral_count": model.calls}
            args.gram_refinement.write_text(json.dumps(refinement, indent=2)+"\n")
        refinement_hash = hashlib.sha256(args.gram_refinement.read_bytes()).hexdigest()
    source_solution = gram.solve(source)
    reused = {}
    reuse_hash = None
    if args.reuse_integral:
        reused_bytes = args.reuse_integral.read_bytes()
        reuse_hash = hashlib.sha256(reused_bytes).hexdigest()
        previous = json.loads(reused_bytes)
        if previous["source_certificate_sha256"] != certificate_hash:
            raise ValueError("Reused integrals belong to another source certificate.")
        if previous["integral_implementation_sha256"] != implementation_hash:
            raise ValueError("Reused integrals have another implementation.")
        reused = {(x.get("kind", "adjacent"), x["order"]): x for x in previous["record"]}
    mass = 1536*a*model.b**2*(2*model.pi*(a*model.b).sqrt()).exp()
    records = []
    start = time.monotonic()
    class SingleWindow(module.PhysicalCost):
        def window(self, x, order):
            q = [(self.c**2*x).hypgeom_0f1(n+1)*self.qscale[n]
                 for n in range(order, order+2)]
            return (x**order*q[0]-q[1])/self.d[order]

        def uniform_window_bound(self, order):
            return (self.iv[order]+self.iv[order+1])/self.d[order]

    single = SingleWindow(a, 1, args.tolerance_bits)
    probes = [("adjacent", n) for n in args.order]
    if args.threshold_window:
        probes.append(("single_threshold", 32))
    for kind, n in probes:
        probe = model if kind == "adjacent" else single
        if (kind, n) in reused:
            rec = reused[kind, n]
            cross = arb_mat([[arb(x["enclosure"])] for x in rec["cross_gram"]])
            row = [arb(x["enclosure"]) for x in rec["source_q1_row"]]
        else:
            cross = arb_mat([[model.integrate(
                lambda x, analytic, i=i: model.k(x, 32+i, analytic)*probe.k(x, n, analytic),
                arb(4)/25, arb(1)/5)] for i in range(count)])
            row = [probe.source_row(n, j) for j in range(a//10+1)]
        projection = gram.solve(cross)
        source_n = row[0]+2*sum(row[1:], arb(0))
        residual_q1 = (cross.transpose()*source_solution)[0, 0]-source_n
        remainder = mass*(probe.uniform_window_bound(n)+sum(
            (abs(projection[i, 0])*model.uniform_window_bound(32+i)
             for i in range(count)), arb(0)))
        actual = residual_q1+arb(0, remainder.upper())
        actual_source = source_n+arb(0, (mass*probe.uniform_window_bound(n)).upper())
        if not (actual.is_finite() and actual_source.is_finite()) or actual_source.contains(0):
            raise ArithmeticError("The residual/source quotient is not informative.")
        relative = actual/actual_source
        result = {"kind": kind, "order": n,
                  "cross_gram": [module.ball_data(cross[i, 0]) for i in range(count)],
                  "projected_coefficient": [module.ball_data(projection[i, 0]) for i in range(count)],
                  "source_q1_row": [module.ball_data(x) for x in row],
                  "source_q1": module.ball_data(source_n),
                  "residual_q1": module.ball_data(residual_q1),
                  "actual_remainder_upper": module.ball_data(remainder),
                  "actual_residual": module.ball_data(actual),
                  "actual_residual_over_source": module.ball_data(relative),
                  "actual_residual_nonzero": not actual.contains(0)}
        if kind == "single_threshold":
            result["threshold_residual_s6"] = module.ball_data(actual+6)
        records.append(result)
        print(kind, "order", n, "relative actual residual", relative, flush=True)
    output = {"scope": "Validated omitted moments of the exact actual-source Riesz profile; no complete energy upper bound or asymptotic claim",
              "source_certificate": str(args.certificate),
              "source_certificate_sha256": certificate_hash,
              "integral_implementation_sha256": implementation_hash,
              "dependency": {"python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
                             "precision_bits": args.bits, "threads": 1},
              "parameters": {"a": a, "N": count-1, "probe_order": args.order,
                             "threshold_window": args.threshold_window,
                             "tolerance_bits": args.tolerance_bits},
              "gram_refinement": str(args.gram_refinement) if args.gram_refinement else None,
              "gram_refinement_sha256": refinement_hash,
              "reused_integral": str(args.reuse_integral) if args.reuse_integral else None,
              "reused_integral_sha256": reuse_hash,
              "residual_convention": "<probe, nu+r> = t^T G^-1 b - b_probe; b_probe=-<probe,nu> is the target moment and need not be positive",
              "record": records, "integral_count": model.calls+single.calls,
              "elapsed_seconds": time.monotonic()-start}
    args.output.write_text(json.dumps(output, indent=2)+"\n")
    print("Saved", args.output, "with", model.calls, "integrals", flush=True)


if __name__ == "__main__":
    main()
