"""Certify the full scalar-kernel spin-two response at cutoff b = 1/2.

Run with python-flint==0.9.0. The derivation and scope are in
remote-anchor-edge.md. All numerical operations affecting the certificate use
Arb balls; the omitted kernel is bounded analytically, without quadrature.
"""

import argparse
import hashlib
import json
from math import factorial
from pathlib import Path
import platform

import flint
from flint import arb, arb_mat, ctx


def rational(numerator, denominator=1):
    return arb(numerator) / denominator


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def display(value):
    return value.str(30)


def certificate(terms=26, digits=100, edge_terms=40):
    """Return a certificate for the fixed b=1/2, j=2 witness only."""
    if terms < 1 or edge_terms < 1 or digits < 30:
        raise ValueError("Use positive truncation orders and at least 30 digits.")
    ctx.dps = digits
    b = rational(1, 2)
    spin = 2
    pi = arb.pi()

    coefficients = [None] + [
        (-1) ** n
        * (4 * pi * b) ** (2 * n)
        * arb(2 * n).zeta()
        / (factorial(2 * n) * arb(2 * n + 1).zeta())
        for n in range(1, terms + 1)
    ]
    moment_matrix = arb_mat(
        [
            [
                int(n == m) + coefficients[n] / (n + m)
                for m in range(1, terms + 1)
            ]
            for n in range(1, terms + 1)
        ]
    )
    # Arb must certify this finite matrix inverse at the requested precision.
    inverse = moment_matrix.inv()
    a_column = inverse * arb_mat([[coefficients[n]] for n in range(1, terms + 1)])
    p_column = inverse * arb_mat(
        [[-coefficients[n] / (arb(n) + rational(1, 2))] for n in range(1, terms + 1)]
    )
    a_coefficients = [None] + [a_column[n - 1, 0] for n in range(1, terms + 1)]
    p_coefficients = [None] + [p_column[n - 1, 0] for n in range(1, terms + 1)]

    mass_a = sum(a_coefficients[n] / n for n in range(1, terms + 1))
    mass_p = 2 + sum(p_coefficients[n] / n for n in range(1, terms + 1))
    require(not mass_p.contains(0), "The finite response mass is not separated from zero.")
    response_coefficient = (1 - mass_a) / mass_p
    norm_a = sum(
        a_coefficients[n] * a_coefficients[m] / (n + m)
        for n in range(1, terms + 1)
        for m in range(1, terms + 1)
    ).sqrt()
    norm_p = (
        1
        + 2
        * sum(
            p_coefficients[n] / (arb(n) + rational(1, 2))
            for n in range(1, terms + 1)
        )
        + sum(
            p_coefficients[n] * p_coefficients[m] / (n + m)
            for n in range(1, terms + 1)
            for m in range(1, terms + 1)
        )
    ).sqrt()

    # Woodbury plus the exact monomial norms, not an eigenvalue approximation.
    finite_inverse_bound = 1 + sum(
        abs(inverse[n - 1, m - 1] * coefficients[m]) / arb(4 * n * m).sqrt()
        for n in range(1, terms + 1)
        for m in range(1, terms + 1)
    )
    next_order = terms + 1
    kernel_remainder = (
        (4 * pi * b) ** (2 * next_order)
        * arb(2 * next_order).zeta()
        / (factorial(2 * next_order) * arb(2 * next_order + 1).zeta())
    )
    operator_tail = kernel_remainder / (2 * next_order)
    require(
        (finite_inverse_bound * operator_tail).upper() < 1,
        "The analytic remainder is too large to certify the full inverse.",
    )
    inverse_bound = finite_inverse_bound / (1 - finite_inverse_bound * operator_tail)
    source_tail = kernel_remainder / arb(2 * next_order).sqrt()
    mass_kernel_tail = kernel_remainder / (next_order * arb(2 * next_order).sqrt())
    source_mass_tail = kernel_remainder / next_order
    mass_kernel_bound = mass_kernel_tail + sum(
        abs(coefficients[n]) / (n * arb(2 * n).sqrt())
        for n in range(1, terms + 1)
    )
    error_a = inverse_bound * (source_tail + operator_tail * norm_a)
    error_p = inverse_bound * operator_tail * norm_p

    # Scalar mass is unbounded on the Hilbert space. Use mK and the equations
    # Rk = k - KRk and Rv = v - KRv to bound these masses instead.
    error_mass_a = source_mass_tail + mass_kernel_bound * error_a + mass_kernel_tail * norm_a
    error_mass_p = mass_kernel_bound * error_p + mass_kernel_tail * norm_p
    mass_separation = abs(mass_p) - error_mass_p
    require(
        mass_separation.lower() > 0,
        "The full response mass is not separated from zero.",
    )
    error_coefficient = (
        error_mass_a + abs(response_coefficient) * error_mass_p
    ) / mass_separation

    # Ramanujan Dirichlet sums include every denominator. Scalar input has
    # exactly zero continued nonzero-output constant.
    divisors = [1, 2]
    edge_coefficients = [None] + [
        2
        * (-1) ** n
        * (2 * pi) ** (2 * n)
        * (2 * spin * b) ** n
        * sum(arb(d) ** (-2 * n) for d in divisors)
        / (factorial(2 * n) * arb(2 * n + 1).zeta())
        for n in range(1, edge_terms + 1)
    ]
    edge_at_endpoint = sum(edge_coefficients[1:])
    pairing_a = sum(
        a_coefficients[n]
        * sum(edge_coefficients[m] / (n + m) for m in range(1, edge_terms + 1))
        for n in range(1, terms + 1)
    )
    pairing_p = sum(
        edge_coefficients[m] / (arb(m) + rational(1, 2))
        for m in range(1, edge_terms + 1)
    ) + sum(
        p_coefficients[n]
        * sum(edge_coefficients[m] / (n + m) for m in range(1, edge_terms + 1))
        for n in range(1, terms + 1)
    )
    response = -edge_at_endpoint + pairing_a + response_coefficient * pairing_p

    edge_next = edge_terms + 1
    edge_remainder = (
        2
        * (2 * pi) ** (2 * edge_next)
        * (2 * spin * b) ** edge_next
        * sum(divisors)
        * arb(2 * edge_next + 1).zeta()
        / factorial(2 * edge_next)
    )
    edge_functional_tail = edge_remainder / arb(2 * edge_next).sqrt()
    edge_functional_bound = edge_functional_tail + sum(
        abs(edge_coefficients[m]) / arb(2 * m).sqrt()
        for m in range(1, edge_terms + 1)
    )
    response_error = (
        edge_remainder
        + edge_functional_bound * error_a
        + edge_functional_tail * norm_a
        + (abs(response_coefficient) + error_coefficient)
        * (edge_functional_bound * error_p + edge_functional_tail * norm_p)
        + error_coefficient * abs(pairing_p)
    )
    lower = response.lower() - response_error.upper()
    upper = response.upper() + response_error.upper()
    require(lower > rational(-1352, 1000), "The requested lower witness bound was not certified.")
    require(upper < rational(-1351, 1000), "The requested negative upper witness bound was not certified.")
    require((1 - mass_a + error_mass_a).upper() < 0, "The endpoint response mass sign was not certified.")
    require((mass_p + error_mass_p).upper() < 0, "The scalar reserve response mass sign was not certified.")

    return {
        "scope": "Full scalar low-band kernel at b=1/2; output spin-two edge; remote endpoint-source response.",
        "parameters": {"b": "1/2", "spin": spin, "terms": terms, "digits": digits, "edge_terms": edge_terms},
        "environment": {
            "python": platform.python_version(),
            "python_flint": flint.__version__,
            "flint": flint.__FLINT_VERSION__,
            "precision_bits": ctx.prec,
        },
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "mass_R_delta": display(1 - mass_a),
        "mass_R_g_div_sqrt_b": display(mass_p),
        "scaled_response_coefficient": display(response_coefficient),
        "mass_R_delta_error": display(error_mass_a),
        "mass_R_g_scaled_error": display(error_mass_p),
        "coefficient_error": display(error_coefficient),
        "finite_inverse_norm_bound": display(finite_inverse_bound),
        "full_inverse_norm_bound": display(inverse_bound),
        "operator_tail_bound": display(operator_tail),
        "norm_RN_kN": display(norm_a),
        "norm_RN_v": display(norm_p),
        "edge_truncated_response": display(response),
        "edge_analytic_error": display(response_error),
        "edge_certified_lower": display(lower),
        "edge_certified_upper": display(upper),
        "edge_function_tail": display(edge_remainder),
        "edge_functional_norm_bound": display(edge_functional_bound),
        "witness": "-1.352 < H_(1/2,2) < -1.351",
        "all_required_inequalities_certified": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", type=int, default=26)
    parser.add_argument("--digits", type=int, default=100)
    parser.add_argument("--edge-terms", type=int, default=40)
    parser.add_argument("--output", type=Path, help="Write the JSON certificate to this path; otherwise print only.")
    arguments = parser.parse_args()
    result = certificate(arguments.terms, arguments.digits, arguments.edge_terms)
    output = json.dumps(result, indent=2) + "\n"
    if arguments.output is not None:
        arguments.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
