"""Independently check all exact coefficients in the vacuum certificate.

Run with uv run --with python-flint python coefficient_check.py.
The reference computation uses only Python integers and list convolutions.
Importing the certificate under review requires python-flint.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path


CUTOFF = 48
SHAPE = [
    (21000, 6000, 11692),
    (21000, 16000, 231413),
    (23000, 2500, 121173),
    (23000, 6000, 46115),
    (23000, 10000, 197463),
    (25000, 2500, 57864),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value):
    # Match the coefficient serialization used by certificate.py.
    return hashlib.sha256(json.dumps(value).encode()).hexdigest()


def multiply(a, b):
    """Multiply truncated series using exact integer convolution."""
    return [sum(a[k] * b[n-k] for k in range(n+1))
            for n in range(CUTOFF+1)]


def independent_coefficient():
    sigma = {power: [0] * (CUTOFF+1) for power in (1, 3, 5)}
    for divisor in range(1, CUTOFF+1):
        for multiple in range(divisor, CUTOFF+1, divisor):
            for power in sigma:
                sigma[power][multiple] += divisor**power

    e4 = [1] + [240 * value for value in sigma[3][1:]]
    e6 = [1] + [-504 * value for value in sigma[5][1:]]
    e4_cube = multiply(multiply(e4, e4), e4)
    e6_square = multiply(e6, e6)
    difference = [a-b for a, b in zip(e4_cube, e6_square)]
    require(all(value % 1728 == 0 for value in difference),
            "E4^3-E6^2 is not coefficientwise divisible by 1728")
    delta_identity = [value // 1728 for value in difference]

    # Delta=q*P and q*P'/P=-24*sum_{k>=1} sigma_1(k)*q^k.
    product_coefficient = [1]
    for n in range(1, CUTOFF):
        numerator = -24 * sum(sigma[1][k] * product_coefficient[n-k]
                              for k in range(1, n+1))
        require(numerator % n == 0,
                f"Delta logarithmic recurrence is nonintegral at n={n}")
        product_coefficient.append(numerator // n)
    delta_recurrence = [0] + product_coefficient
    require(delta_identity == delta_recurrence,
            "Delta identity and logarithmic recurrence differ")

    # Independently multiply 24 linear factors for each product index.
    # This avoids the certificate's binomial expansion and fmpz_poly code.
    delta_product = [0, 1] + [0] * (CUTOFF-1)
    for m in range(1, CUTOFF+1):
        for _ in range(24):
            delta_product = [delta_product[n] -
                             (delta_product[n-m] if n >= m else 0)
                             for n in range(CUTOFF+1)]
    require(delta_identity == delta_product,
            "Delta identity and repeated linear product differ")

    # Use the sum-of-squares form, separately from the expanded expression
    # in certificate.py. Every operation still uses exact Python integers.
    delta_square = multiply(delta_identity, delta_identity)
    coefficient = []
    for j, b, _ in SHAPE:
        shifted = [a-j*d for a, d in zip(e4_cube, delta_identity)]
        coefficient.append([a+b*b*d for a, d in
                            zip(multiply(shifted, shifted), delta_square)])
    return coefficient, e4, e6, delta_identity


def main():
    directory = Path(__file__).resolve().parent
    certificate_path = directory / "certificate.py"
    specification = importlib.util.spec_from_file_location(
        "vacuum_certificate_under_review", certificate_path)
    require(specification is not None and specification.loader is not None,
            "Cannot load certificate.py")
    certificate = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(certificate)
    require(certificate.N == CUTOFF, "Unexpected certificate cutoff")
    require(certificate.SHAPE == SHAPE, "Unexpected certificate shape table")

    coefficient, e4, e6, delta = independent_coefficient()
    actual = certificate.exact_coefficient()
    require(coefficient == actual, "Certificate W coefficient mismatch")
    result = {
        "complete": True,
        "scope": "Exact E4, Delta and six W series through q^48 only",
        "cutoff": CUTOFF,
        "shape": SHAPE,
        "coefficient_count": len(SHAPE) * (CUTOFF+1),
        "checks": {
            "shape_and_cutoff_match": True,
            "e4_e6_identity_matches_delta_recurrence": True,
            "e4_e6_identity_matches_delta_linear_product": True,
            "w_sum_of_squares_matches_certificate": True,
        },
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "certificate_sha256": hashlib.sha256(certificate_path.read_bytes()).hexdigest(),
        "coefficient_sha256": digest(coefficient),
        "e4_sha256": digest(e4),
        "e6_sha256": digest(e6),
        "delta_sha256": digest(delta),
        "delta_first_11": delta[:11],
        "w_first_3": [row[:3] for row in coefficient],
    }
    output = json.dumps(result, indent=2) + "\n"
    (directory / "coefficient_check.json").write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
