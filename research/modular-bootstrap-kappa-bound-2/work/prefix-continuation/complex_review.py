"""Replay both continuation stages with the independent complex kernel path.

The immutable preceding review supplies complex exponentials, signed-spin
expansion, complex S transformation, and vacuum evaluation. This verifier binds
that source by hash, substitutes its kernels in both new certificate builders,
and checks exact prefix preservation. Canonical artifacts are never overwritten.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import importlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True

from flint import arb

OUT = Path(__file__).resolve().parent
PREVIOUS = OUT.parent / "prefix-numerics"
KERNEL_HASH = "45377005fe817b630e829991e95b8c903def2d17d80685af7b97f8723a18208d"
PREFIX_HASH = "562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf"
continuation = importlib.import_module("continue")
layer = importlib.import_module("layer")

COMMON_FIELDS = [
    "thermal_prefix",
    "thermal_tail",
    "thermal_cap",
    "thermal_cap_strict_slack",
    "total_real_tail_mass",
]
STAGE_FIELDS = [
    "minimum_scaled_weight_lower",
    "augmented_normalized_rhs_neighborhood_radius_lower",
]
LAYER_FIELDS = [
    "original_weight_relative_correction_upper",
    "reserve_relative_rounding_correction_upper",
    "normalized_unused_cap",
    "normalized_rhs_positivity_radius_lower",
    "normalized_augmented_cap_radius_lower",
    "certified_augmented_neighborhood_radius_lower",
    "crossing_rounding_error_norm_upper",
    "normalized_thermal_rounding_error_upper",
    "rounding_budget_over_neighborhood_radius_upper",
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prefix_rows(path):
    with path.open() as stream:
        return [
            (Fraction(row["energy"]), int(row["abs_spin"]),
             int(row["integer_multiplicity_each_sign"]))
            for row in csv.DictReader(stream)
        ]


def canonical_certificate(name):
    result = json.loads((OUT / name).read_text())
    for filename, expected in result["hash"].items():
        path = PREVIOUS / filename if filename == "primal.py" else OUT / filename
        assert digest(path) == expected, filename
    assert result["unchanged_prefix_sha256"] == PREFIX_HASH
    return result


def main(precision, output_dir):
    assert digest(PREVIOUS / "frozen24-prefix.csv") == PREFIX_HASH
    assert digest(PREVIOUS / "complex_review.py") == KERNEL_HASH
    stage_before = canonical_certificate("stage147-certificate.json")
    layer_before = canonical_certificate("frozen25-certificate.json")
    original_prefix = prefix_rows(PREVIOUS / "frozen24-prefix.csv")
    bound_paths = {
        (PREVIOUS / name if name == "primal.py" else OUT / name)
        for result in [stage_before, layer_before]
        for name in result["hash"]
    }
    bound_paths.update(OUT / name for name in [
        "stage147-certificate.json", "frozen25-certificate.json",
    ])
    # Preserve the entire preceding artifact directory, including its verifier.
    bound_paths.update(path for path in PREVIOUS.rglob("*") if path.is_file())
    before = {path: digest(path) for path in bound_paths}
    specification = importlib.util.spec_from_file_location(
        "preceding_independent_complex_kernel", PREVIOUS / "complex_review.py"
    )
    kernel = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(kernel)
    for module in [continuation, layer]:
        module.build = kernel.build
        module.check = kernel.check
        module.vacuum = kernel.vacuum
    if output_dir is None:
        output_dir = Path(tempfile.mkdtemp(prefix="prefix-continuation-complex-"))
    assert output_dir.resolve() not in [OUT.resolve(), PREVIOUS.resolve()]
    energy, spin = continuation.support(OUT / "stage147-active.csv")
    stage = continuation.certify(energy, spin, precision, output_dir)
    result = layer.certify(precision, output_dir)
    assert continuation.inputs()[0] == original_prefix
    assert stage["exact_sample_count"] == result["exact_full_S_sample_count"] == 147
    assert stage["augmented_rank"] == result["augmented_crossing_cap_rank"] == 148
    assert (output_dir / "frozen25-prefix.csv").read_bytes() == (OUT / "frozen25-prefix.csv").read_bytes()
    final_prefix = prefix_rows(output_dir / "frozen25-prefix.csv")
    assert [row for row in final_prefix if row[0] <= 24] == original_prefix
    new_rows = [row for row in final_prefix if row[0] > 24]
    assert [(e, j) for e, j, _ in new_rows] == [(Fraction(99, 4), 8), (Fraction(25), 8), (Fraction(25), 9)]
    assert all(n > 0 for _, _, n in new_rows)
    for name in COMMON_FIELDS + STAGE_FIELDS:
        assert arb(stage[name]).overlaps(arb(stage_before[name])), name
    for name in COMMON_FIELDS + LAYER_FIELDS:
        assert arb(result[name]).overlaps(arb(layer_before[name])), name
    failure = result["representative_unfitted_failure"]
    previous_failure = layer_before["representative_unfitted_failure"]
    assert (failure["x"], failure["y"]) == (previous_failure["x"], previous_failure["y"])
    for name in ["residual_interval", "relative_interval"]:
        assert arb(failure[name]).overlaps(arb(previous_failure[name]))
        assert not arb(failure[name]).contains(0)
    assert all(digest(path) == expected for path, expected in before.items())
    print("Both independent complex replays passed; canonical artifacts unchanged.", flush=True)
    print("Exact old prefix retained; all three new integer rows reproduced.", flush=True)
    print("First-stage fitted enclosure:", stage["fitted_residual_enclosure_max"], flush=True)
    print("Second-stage fitted enclosure:", result["fitted_residual_enclosure_max"], flush=True)
    print("Output directory:", output_dir, flush=True)
    print("Verifier SHA-256:", digest(Path(__file__)), flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=2304)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    main(args.precision, args.output_dir)
