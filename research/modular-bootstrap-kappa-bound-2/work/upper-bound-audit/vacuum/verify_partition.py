"""Check the saved vacuum cover by an independent exact-grid algorithm.

Run with uv run python verify_partition.py. No numerical package is required.
This checks partition geometry and its recorded hash, not the analytic bounds.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    directory = Path(__file__).resolve().parent
    document = json.loads((directory / "result.cover.json").read_text())
    certificate = json.loads((directory / "result.json").read_text())
    require(document["r_slab"] == 0 and document["r_slabs"] == 1,
            "Expected one slab covering the full radial domain")
    leaf = document["leaf"]
    require(bool(leaf), "The saved cover is empty")
    require(all(len(box) == 4 and all(type(x) is int for x in box)
                and box[1] >= 0 and box[3] >= 0
                and 0 <= box[0] < 2**box[1]
                and 0 <= box[2] < 2**box[3] for box in leaf),
            "Invalid dyadic rectangle")
    leaf = [tuple(box) for box in leaf]
    require(len(set(leaf)) == len(leaf), "Duplicate saved leaf")

    rd = max(box[1] for box in leaf)
    vd = max(box[3] for box in leaf)
    rectangle = [
        (ri * 2**(rd-rd0), (ri+1) * 2**(rd-rd0),
         vi * 2**(vd-vd0), (vi+1) * 2**(vd-vd0))
        for ri, rd0, vi, vd0 in leaf
    ]
    # Every rectangle boundary belongs to this exact integer grid. Within each
    # radial strip, consecutive angular endpoints prove both union and disjoint
    # interior; closed neighboring cells share their boundaries as intended.
    for x in range(2**rd):
        interval = sorted((a, b) for left, right, a, b in rectangle
                          if left <= x < right)
        previous = 0
        for a, b in interval:
            require(a == previous and b > a,
                    f"Gap or overlap in radial strip {x}")
            previous = b
        require(previous == 2**vd,
                f"Incomplete angular extent in radial strip {x}")

    cover_hash = hashlib.sha256(
        "".join(str(box) + "\n" for box in leaf).encode()).hexdigest()
    require(cover_hash == certificate["cover_sha256"],
            "Ordered leaf hash differs from the certificate")
    require(certificate["complete"] and certificate["remaining"] == 0
            and certificate["passed"] == len(leaf),
            "Certificate completion metadata differs from the saved cover")
    result = {
        "complete": True,
        "scope": "Exact geometry of result.cover.json; no analytic inequality",
        "leaf_count": len(leaf),
        "radial_strip_count": 2**rd,
        "angular_grid": 2**vd,
        "disjoint_exact_partition": True,
        "radial_domain": ["1355/10000", "137/1000"],
        "angular_domain": ["0", "1"],
        "cover_sha256": cover_hash,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    output = json.dumps(result, indent=2) + "\n"
    (directory / "partition-check.json").write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
