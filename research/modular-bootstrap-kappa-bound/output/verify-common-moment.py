#!/usr/bin/env python3
"""Validate one finite common-moment augmentation, reusing all saved integrals.

Run with uv run --no-project --with python-flint==0.9.0 python -B <script>.
The only new integral is beta_w = integral_I k_w(x)^2 dx for w_32.
Replay uses that saved ball and performs no quadrature. This is not a
certificate of the true threshold, complete Schur energy, or a spectrum.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import time

import flint
from flint import arb, arb_mat, ctx


UNIT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_ball(record):
    return arb(record["enclosure"])


def ball_data(value):
    if not value.is_finite():
        raise ArithmeticError("A nonfinite ball cannot enter this certificate.")
    return {"enclosure": value.str(ctx.dps+20, more=True),
            "internal_relative_accuracy_bits": int(value.rel_accuracy_bits())}


def vector_data(vector):
    return [ball_data(vector[i, 0]) for i in range(vector.nrows())]


def matrix_data(matrix):
    return [[ball_data(matrix[i, j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows())]


def load_input(args):
    paths = {"physical_model": UNIT/"output/verify-physical-cost.py",
             "source_certificate": args.source_certificate,
             "gram_refinement": args.gram_refinement,
             "residual_certificate": args.residual_certificate}
    hashes = {key: digest(path) for key, path in paths.items()}
    source = json.loads(paths["source_certificate"].read_text())
    gram = json.loads(paths["gram_refinement"].read_text())
    residual = json.loads(paths["residual_certificate"].read_text())
    expected = {"a": 200, "N": 12, "order_min": 32, "order_max": 44,
                "kappa": "1/10", "beta": "1/5", "gamma": "1/4",
                "shell_x_interval": ["4/25", "1/5"]}
    if any(source["parameters"].get(key) != value
           for key, value in expected.items()):
        raise ValueError("This diagnostic is restricted to the specified finite model.")
    if any(data["source_certificate_sha256"] != hashes["source_certificate"]
           for data in (gram, residual)):
        raise ValueError("An input belongs to another source certificate.")
    if residual["gram_refinement_sha256"] != hashes["gram_refinement"]:
        raise ValueError("Residual and refined Gram certificates are inconsistent.")
    if residual["integral_implementation_sha256"] != hashes["physical_model"]:
        raise ValueError("The saved integrals use another physical implementation.")
    if any(data["dependency"]["python_flint"] != "0.9.0"
           for data in (source, gram, residual)):
        raise ValueError("The saved inputs use an unexpected backend version.")
    probes = [record for record in residual["record"]
              if record["kind"] == "single_threshold" and record["order"] == 32]
    if len(probes) != 1:
        raise ValueError("Exactly one saved w_32 probe is required.")
    probe = probes[0]
    if len(gram["gram"]) != 13 or len(source["source_q1"]) != 13 or len(probe["cross_gram"]) != 13:
        raise ValueError("Unexpected matrix or vector dimension.")
    spec = importlib.util.spec_from_file_location("physical_cost", paths["physical_model"])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    records = {key: {"path": str(path), "sha256": hashes[key]}
               for key, path in paths.items()}
    return module, source, gram, probe, records


def compute(module, source_record, gram_record, probe, beta_w):
    count = 13
    model = module.PhysicalCost(200, count, 32)
    gram = arb_mat([[read_ball(cell) for cell in row] for row in gram_record["gram"]])
    source = arb_mat([[read_ball(cell)] for cell in source_record["source_q1"]])
    alpha = arb_mat([[read_ball(cell)] for cell in probe["cross_gram"]])
    c_w1 = read_ball(probe["source_q1"])
    threshold = arb(6)
    inverse = gram.inv()
    if not all(inverse[i, i] > 0 for i in range(count)):
        raise ArithmeticError("The original inverse diagonal is not certified positive.")
    projection = inverse*alpha
    source_solution = inverse*source
    delta = beta_w-(alpha.transpose()*projection)[0, 0]
    if not delta > 0:
        raise ArithmeticError(f"Schur complement positivity is unresolved: {delta}")
    residual_q1 = threshold-c_w1+(alpha.transpose()*source_solution)[0, 0]
    base_squared = (source.transpose()*source_solution)[0, 0]
    if not base_squared > 0:
        raise ArithmeticError("The base norm square is not certified positive.")
    correction_squared = residual_q1**2/delta
    augmented_squared = base_squared+correction_squared
    base_norm = base_squared.sqrt()
    augmented_norm = augmented_squared.sqrt()

    mass = 1536*model.a*model.b**2*(2*model.pi*(model.a*model.b).sqrt()).exp()
    window_bound = [model.uniform_window_bound(order) for order in model.orders]
    single_bound = (model.iv[32]+model.iv[33])/model.d[32]
    base_error = mass*sum((window_bound[i]*inverse[i, i].sqrt()
                           for i in range(count)), arb(0))
    residual_error = mass*(single_bound+sum(
        (abs(projection[i, 0])*window_bound[i] for i in range(count)), arb(0)))
    augmented_error = (base_error**2+residual_error**2/delta).sqrt()
    augmented_diagonal = [inverse[i, i]+projection[i, 0]**2/delta
                          for i in range(count)]+[1/delta]
    triangle_error = mass*sum((bound*diagonal.sqrt() for bound, diagonal in
                              zip(window_bound+[single_bound], augmented_diagonal)), arb(0))
    lower_norm = augmented_norm-augmented_error
    upper_norm = augmented_norm+augmented_error
    if not lower_norm > 0:
        raise ArithmeticError("The actual-source remainder swallowed the norm lower bound.")
    degree = 2*12+67
    markov = arb(6*(degree+1)*(5*degree+200+4)*(1+degree**2))
    profile_upper = (3*markov).sqrt()*upper_norm
    cost_lower = 5*lower_norm
    cost_upper = 2*markov.sqrt()*upper_norm

    augmented_gram = arb_mat(count+1, count+1)
    for i in range(count):
        for j in range(count):
            augmented_gram[i, j] = gram[i, j]
        augmented_gram[i, count] = augmented_gram[count, i] = alpha[i, 0]
    augmented_gram[count, count] = beta_w
    target = arb_mat([[source[i, 0]] for i in range(count)]+[[c_w1-threshold]])
    coefficient = arb_mat([[source_solution[i, 0]+projection[i, 0]*residual_q1/delta]
                          for i in range(count)]+[[-residual_q1/delta]])
    defect = augmented_gram*coefficient-target
    if not all(defect[i, 0].contains(0) for i in range(count+1)):
        raise ArithmeticError("The explicit block coefficient failed its interval consistency check.")
    if not residual_q1.overlaps(read_ball(probe["threshold_residual_s6"])):
        raise ArithmeticError("The reused single-window residual is inconsistent.")
    if not residual_error.overlaps(read_ball(probe["actual_remainder_upper"])):
        raise ArithmeticError("The reused single-window remainder is inconsistent.")
    return {
        "beta_w": ball_data(beta_w),
        "schur_delta": ball_data(delta),
        "schur_delta_over_beta_w": ball_data(delta/beta_w),
        "threshold_residual_q1_s6": ball_data(residual_q1),
        "threshold_residual_actual_s6": ball_data(residual_q1+arb(0, residual_error.upper())),
        "quadratic_base_q1_norm": ball_data(base_norm),
        "quadratic_correction_q1_norm": ball_data(correction_squared.sqrt()),
        "quadratic_augmented_q1_norm": ball_data(augmented_norm),
        "remainder_mass_upper": ball_data(mass),
        "window_uniform_bound": [ball_data(value) for value in window_bound],
        "single_window_uniform_bound": ball_data(single_bound),
        "base_remainder_norm_upper": ball_data(base_error),
        "residual_remainder_upper": ball_data(residual_error),
        "augmented_remainder_norm_upper": ball_data(augmented_error),
        "augmented_remainder_triangle_upper": ball_data(triangle_error),
        "actual_augmented_norm_lower_bound": ball_data(lower_norm),
        "actual_augmented_norm_upper_bound": ball_data(upper_norm),
        "actual_augmented_norm_enclosure": ball_data(augmented_norm+arb(0, augmented_error.upper())),
        "markov_constant": ball_data(markov),
        "actual_cost_lower_bound": ball_data(cost_lower),
        "actual_cost_upper_bound": ball_data(cost_upper),
        "explicit_profile_upper_bound": ball_data(profile_upper),
        "cost_below_one": bool(cost_upper < 1),
        "profile_below_one": bool(profile_upper < 1),
        "cost_below_original_budget": bool(cost_upper < arb("0.001")),
        "profile_below_original_budget": bool(profile_upper < arb("0.001")),
        "augmented_gram": matrix_data(augmented_gram),
        "augmented_source_q1": vector_data(target),
        "projected_single_window_coefficient": vector_data(projection),
        "augmented_inverse_diagonal": [ball_data(value) for value in augmented_diagonal],
        "augmented_profile_q1_coefficient": vector_data(coefficient),
        "schur_positive": True,
        "block_coefficient_consistency": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-certificate", type=Path, default=UNIT/"output/physical-cost-12-certificate.json")
    parser.add_argument("--gram-refinement", type=Path, default=UNIT/"output/riesz-gram-refinement.json")
    parser.add_argument("--residual-certificate", type=Path, default=UNIT/"output/riesz-residual.json")
    parser.add_argument("--bits", type=int, default=768)
    parser.add_argument("--tolerance-bits", type=int, default=520)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("common-moment-certificate.json"))
    args = parser.parse_args()
    if flint.__version__ != "0.9.0":
        raise RuntimeError("Use python-flint==0.9.0.")
    if args.bits < 640 or args.tolerance_bits < 520:
        raise ValueError("This diagnostic requires at least 640/520 bit precision/tolerance.")
    if args.replay and args.replay.resolve() == args.output.resolve():
        raise ValueError("Write a replay to a separate path; its input is immutable.")
    ctx.prec = args.bits
    ctx.threads = 1
    started = time.monotonic()
    module, source, gram, probe, input_record = load_input(args)

    class SingleWindow(module.PhysicalCost):
        def window(self, x, order):
            q = [(self.c**2*x).hypgeom_0f1(n+1)*self.qscale[n]
                 for n in range(order, order+2)]
            return (x**order*q[0]-q[1])/self.d[order]

    single = SingleWindow(200, 1, args.tolerance_bits)
    if args.replay:
        previous = json.loads(args.replay.read_text())
        if any(previous["input"][key]["sha256"] != record["sha256"]
               for key, record in input_record.items()):
            raise ValueError("Replay inputs differ from the certificate dependencies.")
        beta_w = read_ball(previous["result"]["beta_w"])
    else:
        beta_w = single.gram_entry(32, 32)
    result = compute(module, source, gram, probe, beta_w)
    if single.calls != (0 if args.replay else 1):
        raise AssertionError("Unexpected new integral count.")
    output = {
        "format_version": 1,
        "scope": "Validated finite scalar-shell augmentation by the single ordinary common moment <w32,r> = c_w - 6, together with the thirteen adjacent moments; not a true-threshold, complete Schur-energy, modular-repair or spectrum certificate",
        "dependency": {"python": platform.python_version(), "python_flint": flint.__version__,
                       "flint": flint.__FLINT_VERSION__, "precision_bits": args.bits,
                       "threads": 1},
        "input": input_record,
        "verifier_sha256": digest(Path(__file__)),
        "mode": "pure_arithmetic_replay" if args.replay else "one_new_beta_integral",
        "replay_source": {"path": str(args.replay), "sha256": digest(args.replay)} if args.replay else None,
        "parameters": {"a": 200, "N": 12, "order_min": 32, "order_max": 44,
                       "single_window_order": 32, "requested_threshold_s": 6,
                       "shell_x_interval": ["4/25", "1/5"], "degree_plus": 91,
                       "tolerance_bits": args.tolerance_bits},
        "serialization": "Outward decimal balls at ctx.dps+20 digits; the accuracy field refers to the pre-serialization ball. Bound fields enclose bound expressions; use their outward endpoints for inequalities.",
        "integration": "Only integral_I k_w^2 is new. The inherited k forwards the analyticity flag to sqrt(1-x); w is entire in x. Finite returned balls supply the enclosure, not the requested tolerance.",
        "analytic_premises": [
            "Exact physical-window and denominator-one vacuum formulas, and the saved validated input integrals",
            "Positive definiteness of the original physical Gram matrix; the augmented matrix follows from schur_delta > 0",
            "V2/V6 source error <= 512 a E exp(2 pi sqrt(a E)) and cumulative spin measure <= 3 b^2",
            "Positive-series uniform bounds Ki and Kw on the low band",
            "Augmented cardinal derivative inequality with Dplus=91 and Mplus=6(Dplus+1)(5Dplus+a+4)(1+Dplus^2)",
        ],
        "formula": {
            "target": "d1=(b1,c_w1-s); actual target d=(b,c_w-s)",
            "schur": "p=G^-1 alpha; delta=beta_w-alpha^T p; D1=s-c_w1+alpha^T G^-1 b1",
            "quadratic_norm": "B1plus^2=b1^T G^-1 b1+D1^2/delta",
            "remainder": "Eplus=sqrt(Ebase^2+R^2/delta), Ebase=T sum Ki sqrt((G^-1)ii), R=T(Kw+sum |p_i|Ki)",
            "profile": "z=z_base-(D_actual/delta)(k_w-sum p_i k_i); r0(E)=H0(E) z(1-4E/a) on the open shell, zero elsewhere",
            "profile_bound": "||r/H||_infinity <= sqrt(3Mplus)(B1plus+Eplus)",
            "cost_bound": "5(B1plus-Eplus) <= Wplus <= 2sqrt(Mplus)(B1plus+Eplus)",
        },
        "result": result,
        "new_integral_count": single.calls,
        "elapsed_seconds": time.monotonic()-started,
    }
    args.output.write_text(json.dumps(output, indent=2)+"\n")
    for key in ["schur_delta", "threshold_residual_q1_s6", "quadratic_augmented_q1_norm",
                "augmented_remainder_norm_upper", "actual_cost_lower_bound",
                "actual_cost_upper_bound", "explicit_profile_upper_bound"]:
        print(key, read_ball(result[key]), flush=True)
    print("profile_below_one", result["profile_below_one"], flush=True)
    print("new_integral_count", single.calls, flush=True)
    print("Saved", args.output, flush=True)


if __name__ == "__main__":
    main()
