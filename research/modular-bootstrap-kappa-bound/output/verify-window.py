#!/usr/bin/env python3
"""Finite normalization checks for the thermal Bessel-window proof.

Run from the repository root:
    uv run --with mpmath==1.3.0 research/modular-bootstrap-kappa-bound/output/verify-window.py

These quadrature checks are numerical sanity checks, not a proof of the
transform identity, a bound on a full operator, or a verification of the
large-cutoff asymptotic theorem. The analytic beta-integral proof is in
inverse-rate.md. Only the requested JSON output is written.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp


def compact_window(order, cutoff, energy):
    if energy > cutoff:
        return mp.mpf(0)
    fraction = 1 - energy / cutoff
    return fraction ** (mp.mpf(order) / 2) * mp.besseli(
        order, 4 * mp.pi * cutoff * mp.sqrt(fraction)
    )


def exact_transform(order, cutoff, energy):
    c = 4 * mp.pi * cutoff
    fraction = 1 - energy / cutoff
    k = order + 1
    if fraction > 0:
        return fraction ** (-mp.mpf(k) / 2) * mp.besseli(k, c * mp.sqrt(fraction))
    if fraction == 0:
        return c**k / (2**k * mp.factorial(k))
    return (-fraction) ** (-mp.mpf(k) / 2) * mp.besselj(k, c * mp.sqrt(-fraction))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=Path(__file__).with_name("window-check.json")
    )
    args = parser.parse_args()
    if mp.__version__ != "1.3.0":
        raise RuntimeError("Use the documented pinned mpmath==1.3.0 dependency")
    mp.mp.dps = 80
    cutoff = mp.mpf("1.25")
    checks = []
    tolerance = mp.mpf("1e-60")
    for order in (0, 1, 4, 32):
        for fraction_text in ("0", "0.2", "0.9", "1", "1.1", "2"):
            energy = cutoff * mp.mpf(fraction_text)
            numerical = 2 * mp.pi * mp.quad(
                lambda source: mp.besselj(0, 4 * mp.pi * mp.sqrt(energy * source))
                * compact_window(order, cutoff, source),
                [cutoff * j / 4 for j in range(5)],
            )
            analytic = exact_transform(order, cutoff, energy)
            scaled_error = abs(numerical - analytic) / max(mp.mpf(1), abs(analytic))
            passed = scaled_error < tolerance
            checks.append(
                {
                    "order": order,
                    "cutoff": str(cutoff),
                    "energy_over_cutoff": fraction_text,
                    "numerical": mp.nstr(numerical, 65),
                    "analytic": mp.nstr(analytic, 65),
                    "scaled_absolute_error": mp.nstr(scaled_error, 12),
                    "passed": bool(passed),
                }
            )
            if not passed:
                raise AssertionError(f"Transform mismatch: order={order}, fraction={fraction_text}")
    result = {
        "purpose": "Finite numerical normalization sanity check; not a theorem certificate",
        "dependency": {"mpmath": mp.__version__, "decimal_precision": mp.mp.dps},
        "transform": "Hf(e)=2*pi*integral_0^infinity J0(4*pi*sqrt(e*E))*f(E) dE",
        "tolerance": str(tolerance),
        "check_count": len(checks),
        "all_passed": all(check["passed"] for check in checks),
        "check": checks,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"{len(checks)} transform checks passed; wrote {args.output}")


if __name__ == "__main__":
    main()
