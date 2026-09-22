#!/usr/bin/env python3
"""Replay two finite scalar-rank reserve bounds without new quadrature.

Run: uv run --no-project --with python-flint==0.9.0 python -B <script>
This reuses certified actual-source Riesz bounds and the scalar-rank theorem.
The exact correction is defined using its actual residual; its coefficient
is not numerically enumerated here. No angular, threshold, energy or spectrum
certificate is produced.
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
MANIFEST = {
    "physical_model": ("output/verify-physical-cost.py", "ac22a9eec3db264777d749771211ae9c33ec64c317ba5d8f14819a01d285b124"),
    "common_verifier": ("output/verify-common-moment.py", "9de32839e5e38e9980ceaf11ca0ab0cd95628cbeddab2718772671a1936eba33"),
    "source_certificate": ("output/physical-cost-12-certificate.json", "264b7a8e31635c27eed648e84df4bdacda2dc0083a80faf1636dfc5bcc506890"),
    "common_certificate": ("output/common-moment-certificate.json", "ddcb32978e480d5bb61211bb38cfffd6ad8486f32693bdca054f5aa8ca9f4725"),
    "gram_refinement": ("output/riesz-gram-refinement.json", "0d22f194808b2f716db1d382135f206f6e2f8f3bb0dedf721f093215fab40272"),
    "residual_certificate": ("output/riesz-residual.json", "3446a2ecd86b10d7314f72cbdf75cdb5d4d3f259e48b25038a11e72b7c6dec48"),
    "rank_theorem": ("output/scalar-rank-correction.md", "08fe7539373d55e9a9b4d96a5d6c59ca8845221a43896a9fc0a1d152a759cd13"),
}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_ball(record):
    value = arb(record["enclosure"])
    require(value.is_finite(), "An input ball is not finite.")
    return value


def ball_data(value):
    require(value.is_finite(), "A nonfinite ball cannot enter the certificate.")
    return {"enclosure": value.str(ctx.dps+20, more=True),
            "internal_relative_accuracy_bits": int(value.rel_accuracy_bits())}


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_input():
    paths, records = {}, {}
    for key, (relative, expected) in MANIFEST.items():
        path = UNIT/relative
        require(path.is_file(), f"Missing dependency: {path}")
        actual = digest(path)
        require(actual == expected, f"Dependency checksum mismatch: {key}")
        paths[key] = path
        records[key] = {"path": str(path.relative_to(UNIT)), "sha256": actual}
    source = json.loads(paths["source_certificate"].read_text())
    common = json.loads(paths["common_certificate"].read_text())
    gram = json.loads(paths["gram_refinement"].read_text())
    residual = json.loads(paths["residual_certificate"].read_text())
    expected_source = {"a": 200, "N": 12, "order_min": 32, "order_max": 44,
                       "kappa": "1/10", "beta": "1/5", "gamma": "1/4",
                       "shell_x_interval": ["4/25", "1/5"]}
    expected_common = {"a": 200, "N": 12, "order_min": 32, "order_max": 44,
                       "single_window_order": 32, "requested_threshold_s": 6,
                       "degree_plus": 91, "shell_x_interval": ["4/25", "1/5"]}
    for data, expected in ((source, expected_source), (common, expected_common)):
        require(all(data["parameters"].get(key) == value for key, value in expected.items()),
                "Input parameter mismatch.")
    require(source["format_version"] == 2 and common["format_version"] == 1,
            "Unexpected certificate format.")
    for data in (source, common, gram, residual):
        dep = data["dependency"]
        require(dep["python_flint"] == "0.9.0" and dep["flint"] == "3.6.0"
                and dep["threads"] == 1, "Unexpected saved backend or thread count.")
    for key, record in common["input"].items():
        require(record["sha256"] == records[key]["sha256"],
                f"Common-certificate dependency mismatch: {key}")
    require(common["verifier_sha256"] == records["common_verifier"]["sha256"],
            "Common verifier checksum mismatch.")
    for data in (gram, residual):
        require(data["source_certificate_sha256"] == records["source_certificate"]["sha256"],
                "Refined data use another source certificate.")
    require(residual["gram_refinement_sha256"] == records["gram_refinement"]["sha256"],
            "Residual uses another refined Gram matrix.")
    require(residual["integral_implementation_sha256"] == records["physical_model"]["sha256"],
            "Residual uses another integral implementation.")
    probes = [record for record in residual["record"]
              if record["kind"] == "single_threshold" and record["order"] == 32]
    require(len(probes) == 1, "A unique saved w32 cross row is required.")
    require(len(source["gram"]) == 13 and len(source["source_q1"]) == 13
            and len(gram["gram"]) == 13 and len(probes[0]["cross_gram"]) == 13,
            "Unexpected saved matrix dimension.")
    return paths, records, source, common, gram, probes[0]


def replay_saved_bounds(paths, source, common, gram, probe):
    physical = load_module("scalar_rank_physical", paths["physical_model"])
    common_module = load_module("scalar_rank_common", paths["common_verifier"])

    def forbidden_integral(*args, **kwargs):
        raise RuntimeError("This verifier is forbidden to perform quadrature.")

    physical.PhysicalCost.integrate = forbidden_integral
    model = physical.PhysicalCost(200, 13, 32)
    matrix = arb_mat([[read_ball(cell) for cell in row] for row in source["gram"]])
    vector = arb_mat([[read_ball(cell)] for cell in source["source_q1"]])
    _, _, lower, _, replay13 = physical.cost_bounds(model, matrix, vector)
    require(lower > 0 and model.calls == 0, "The base arithmetic replay failed.")
    recomputed = common_module.compute(physical, source, gram, probe,
                                       read_ball(common["result"]["beta_w"]))
    replay14 = read_ball(recomputed["explicit_profile_upper_bound"])
    saved13 = read_ball(source["explicit_profile_upper_bound"])
    saved14 = read_ball(common["result"]["explicit_profile_upper_bound"])
    require(replay13.overlaps(saved13) and replay14.overlaps(saved14),
            "Replayed and saved actual-source profile bounds are inconsistent.")
    require(saved13 > 0 and saved14 > 0 and recomputed["schur_positive"],
            "The reused profile/Schur bounds are not certified positive.")
    return saved13, saved14, {
        "base_actual_source_profile_bound": ball_data(replay13),
        "common_actual_source_profile_bound": ball_data(replay14),
        "common_schur_delta": recomputed["schur_delta"],
        "new_integral_count": 0,
        "saved_bound_overlap_check": True,
        "scope": "Replays the saved Gram/source arithmetic and analytic source remainder; does not recompute the validated input integrals",
    }


def compute_bound(profile, tail, budget, simple_ceiling):
    correction = 2*profile+tail
    total = 3*profile+tail
    margin = budget-total
    require(total < budget and total < simple_ceiling and margin > 0,
            "The requested finite reserve inequality was not certified.")
    return {"saved_actual_source_profile_bound": ball_data(profile),
            "rank_correction_bound": ball_data(correction),
            "corrected_total_bound": ball_data(total),
            "budget_margin": ball_data(margin),
            "budget": ball_data(budget),
            "simple_strict_upper": ball_data(simple_ceiling),
            "strict_budget_check": True,
            "strict_simple_upper_check": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=896)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("scalar-rank-cost-certificate.json"))
    args = parser.parse_args()
    require(flint.__version__ == "0.9.0" and flint.__FLINT_VERSION__ == "3.6.0",
            "Use python-flint==0.9.0 with FLINT 3.6.0.")
    require(args.bits >= 896, "At least 896-bit replay precision is required.")
    require(not args.replay or args.replay.resolve() != args.output.resolve(),
            "Replay output must not overwrite its input.")
    ctx.prec = args.bits
    ctx.threads = 1
    started = time.monotonic()
    paths, inputs, source, common, gram, probe = load_input()
    profile13, profile14, raw_replay = replay_saved_bounds(paths, source, common, gram, probe)
    a = arb(200)
    kappa, upper = arb(1)/10, arb(21)/100
    epsilon0 = arb(1)/(2**20*66**6)
    delta = 4*arb.pi()*(upper.sqrt()-kappa.sqrt())
    constant = (550*kappa*upper.sqrt()*3**10*(2*arb.pi()*arb(5).sqrt()).exp()
                /(arb.pi()*epsilon0))
    tail = constant*a**12*(-delta*a).exp()
    require(delta > arb(3)/2 and tail > 0 and tail < arb(3)*arb(10)**(-99),
            "The scalar source/capacity estimate was not enclosed.")
    cases = {
        "thirteen_adjacent_plus_rank": compute_bound(profile13, tail, arb(1)/1000,
                                                      arb(989682)/10**9),
        "fourteen_common_plus_rank": compute_bound(profile14, tail, arb(9)/100,
                                                    arb(89334)/10**6),
    }
    result = {
        "format_version": 1,
        "scope": "Finite actual-source scalar-rank reserve upper bounds for analytically defined exact corrections; not numerically enumerated correction coefficients, angular matching, true threshold, full energy, or spectrum feasibility",
        "dependency": {"python": platform.python_version(), "python_flint": flint.__version__,
                       "flint": flint.__FLINT_VERSION__, "precision_bits": args.bits, "threads": 1},
        "input": inputs,
        "verifier_sha256": digest(Path(__file__).resolve()),
        "parameters": {"a": 200, "N": 12, "adjacent_order_min": 32,
                       "adjacent_order_max": 44, "common_window_order": 32,
                       "common_target_s": 6, "kappa": "1/10", "beta": "1/5",
                       "gamma": "1/4", "upper_shell_fraction": "21/100",
                       "K": 0, "m": 1, "old_scalar_shell_open": [40, 42],
                       "correction_energy_shell_open": [41, 42], "correction_spins": [-1, 0, 1]},
        "serialization": "Outward decimal Arb balls at ctx.dps+20 digits. A bound field encloses its arithmetic expression; only its upper endpoint bounds the profile norm.",
        "analytic_premises": [
            "Actual-source Riesz profile bounds, including the vacuum remainder, certified by the saved inputs",
            "Scalar-rank correction theorem: ||q/H|| <= 2W+tail and ||(r+q)/H|| <= 3W+tail",
            "Exact actual residual e=<g_C,n+r> defines t=-(e/A)H0 on (41,42); it is not numerically evaluated here",
            "At K=0,m=1, q0=t and q_(+/-1)=-sqrt(E^2-1)t/(2E), preserving every energy-only moment",
            "No preservation claim for the separate angular row Psi, and no true-threshold or full-energy upper bound"
        ],
        "delta": ball_data(delta), "C_R": ball_data(constant),
        "source_capacity_term": ball_data(tail),
        "delta_above_three_halves": True, "source_term_below_3e_minus99": True,
        "raw_arithmetic_replay": raw_replay,
        "case": cases, "new_integral_count": 0,
        "elapsed_seconds": time.monotonic()-started,
    }
    if args.replay:
        previous = json.loads(args.replay.read_text())
        require(previous["parameters"] == result["parameters"], "Replay parameter mismatch.")
        require(previous["verifier_sha256"] == result["verifier_sha256"], "Replay verifier mismatch.")
        require(all(previous["input"][key]["sha256"] == value["sha256"]
                    for key, value in inputs.items()), "Replay dependency mismatch.")
        for key, current in cases.items():
            for field in ("saved_actual_source_profile_bound", "rank_correction_bound",
                          "corrected_total_bound", "budget_margin"):
                require(read_ball(current[field]).overlaps(read_ball(previous["case"][key][field])),
                        f"Replay result mismatch: {key}/{field}")
        result["replay_source"] = {"path": str(args.replay), "sha256": digest(args.replay)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("Scalar-rank reserve certificate: PASS; new integrals: 0")
    for key, case in cases.items():
        print(key, "total:", read_ball(case["corrected_total_bound"]).str(22),
              "margin:", read_ball(case["budget_margin"]).str(22))
    print("certificate:", args.output)


if __name__ == "__main__":
    main()
