"""Round and numerically challenge exact relaxed candidates; no Arb cover."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "upper-relaxed-search.py"
spec = importlib.util.spec_from_file_location("relaxed_search", SOURCE)
search = importlib.util.module_from_spec(spec)
spec.loader.exec_module(search)
np = search.np


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", type=Path, required=True)
    parser.add_argument("--iteration", type=int, nargs="+", required=True)
    parser.add_argument("--cutoff", type=float, nargs="+", default=[0, 1e-8, 5e-8, 1e-7])
    parser.add_argument("--keep-width-at-most", type=float, default=0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    original_bytes = args.record.read_bytes()
    record = json.loads(original_bytes)
    out = {
        "status": "NUMERICAL_EXACT_INPUT_CHALLENGE_ONLY",
        "input_record": args.record.name,
        "input_sha256": hashlib.sha256(original_bytes).hexdigest(),
        "search_source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "relative_strength_uncertainty": "1/1000",
        "limitation": "Finite Fourier polynomial and floating grid/local maximization. No continuous interval certificate.",
        "variant": [],
    }
    for number in args.iteration:
        origin = next(x for x in record["iteration"] if x["iteration"] == number)
        seen = set()
        for cutoff in args.cutoff:
            shape = []
            dropped = []
            for row in origin["shape"]:
                if row["n"] < cutoff and row["B"] > args.keep_width_at_most:
                    dropped.append(row)
                    continue
                numerator = round(row["n"] * 10**12)
                if numerator:
                    shape.append({
                        "J": round(row["J"]),
                        "B": round(row["B"]),
                        "n": str(Fraction(numerator, 10**12)),
                    })
            signature = json.dumps(shape, sort_keys=True)
            if signature in seen:
                continue
            seen.add(signature)
            coordinates = np.array([[x["J"], x["B"]] for x in shape], dtype=float)
            weight = np.array([float(Fraction(x["n"])) for x in shape])
            report = search.root_report(coordinates, weight, origin["root"])
            radial = Fraction(math.floor(origin["primary_radial_upper"] * 10**9), 10**9)
            assert float(radial) > report["primary_reflected_nome"]
            runner = object.__new__(search.Relaxed)
            runner.args = argparse.Namespace(primary_upper=float(radial))
            primary = runner.challenge_angle(coordinates, weight)
            vlo = Fraction(math.floor((report["vacuum_nome"] - .0005) * 10**9), 10**9)
            vhi = Fraction(math.ceil((report["vacuum_nome"] + .0005) * 10**9), 10**9)
            vacuum = runner.challenge_angle(coordinates, weight, (float(vlo), float(vhi)))
            peaks = lambda values: [
                {"value": x["value"], "point": x["point"].tolist()} for x in values
            ]
            result = {
                "origin_iteration": number,
                "pruning_cutoff": cutoff,
                "protected_width_at_most": args.keep_width_at_most,
                "dropped_atom": dropped,
                "primary_radial_upper": str(radial),
                "vacuum_radial_domain": [str(vlo), str(vhi)],
                "primary_maximum_list": peaks(primary),
                "vacuum_maximum_list": peaks(vacuum),
                "primary_maximum": primary[0]["value"],
                "vacuum_maximum": vacuum[0]["value"],
                **report,
                "shape": shape,
            }
            result["sampled_feasible_under_1.99"] = bool(
                primary[0]["value"] < 1.99
                and vacuum[0]["value"] < 1.99
                and report["negative_vacuum_cell_gap"] > .002
                and report["scalar_primary_margin"] > 0
                and report["mixing_margin"] > 0
                and .5 < -np.log(float(vhi)) / np.pi
                and -np.log(float(vlo)) / np.pi < 1
            )
            out["variant"].append(result)
            args.output.write_text(json.dumps(out, indent=2) + "\n")
            print(json.dumps({
                "origin_iteration": number, "pruning_cutoff": cutoff,
                "support": len(shape), "slope": result["mu_reflect"],
                "primary": result["primary_maximum"], "vacuum": result["vacuum_maximum"],
                "feasible": result["sampled_feasible_under_1.99"],
            }), flush=True)


if __name__ == "__main__":
    main()
