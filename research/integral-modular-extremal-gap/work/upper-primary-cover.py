"""New radial-domain Arb cover for the accepted six-shape primary kernel.

This imports the unchanged exact Fourier/tail enclosure read-only, and covers a
new specified radial domain against a new rational threshold. It does not rerun
the previous upper-improvement scalar certificate.
"""

import argparse
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
SOURCE = (
    Path(__file__).resolve().parents[2]
    / "modular-bootstrap-kappa-bound-2/work/upper-bound-audit/primary/certificate.py"
)
spec = importlib.util.spec_from_file_location("accepted_primary_enclosure", SOURCE)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--r-upper", type=Q, required=True)
    parser.add_argument("--bound", type=Q, required=True)
    parser.add_argument("--limit", type=int, default=500000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert Q(1, 10000) < args.r_upper <= Q(1, 128)
    assert args.bound > Q(29, 2500)
    started = last = time.monotonic()
    stack = [(Q(1, 10000), args.r_upper, Q(0), Q(1))]
    digest = hashlib.sha256()
    passed = tried = 0
    maximum = old.arb(-1000)
    maxrect = None
    stream = args.output.with_suffix(".rectangle.jsonl.gz")
    with gzip.open(stream, "wt", encoding="utf-8") as out:
        while stack and tried < args.limit:
            rect = stack.pop()
            value = old.bound(rect)
            tried += 1
            if value is not None and value < old.a(args.bound):
                passed += 1
                if value.upper() > maximum:
                    maximum, maxrect = value.upper(), rect
                line = json.dumps([str(t) for t in rect] + [str(value.upper())]) + "\n"
                out.write(line)
                digest.update(line.encode())
            else:
                stack.extend(old.split(rect))
            now = time.monotonic()
            if now - last > 15:
                print(json.dumps({"tried": tried, "passed": passed, "pending": len(stack),
                                  "seconds": now - started}), flush=True)
                last = now
    result = {
        "complete": not stack,
        "radial_domain": ["0", str(args.r_upper)],
        "angular_cosine_domain": ["-1", "1"],
        "strength_box": "independent [0.999 n_l, 1.001 n_l]",
        "bound": str(args.bound),
        "inherited_prefix": {"domain": "(0,1/10000]", "bound": "29/2500"},
        "inherited_angular_reflection": "S(r,-v)=(1-v)/(1+v) S(r,v)",
        "tried": tried,
        "passed": passed,
        "pending": len(stack),
        "pending_rectangle": [[str(x) for x in rect] for rect in stack],
        "maximum_upper": str(maximum),
        "maximum_rectangle": [str(x) for x in maxrect] if maxrect else None,
        "rectangle_sha256": digest.hexdigest(),
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "precision_bits": old.ctx.prec,
        "series_degree": old.N,
        "seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
