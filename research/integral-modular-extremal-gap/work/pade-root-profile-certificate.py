"""One directed Arb certificate for the fixed actual-root contour envelope.

This certifies the whole radial contour parameter v in [0, 2] at q = 3/4.
It does not scan spectral frequencies, model parameters, or earlier producers.
Run with: uv run --with python-flint==0.9.0 python <this-file> --output <json-file>
"""

import argparse
import json
from pathlib import Path

import flint
from flint import arb, ctx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    ctx.prec = 100

    beta = arb("9/25")
    kappa = arb("3/20")
    c = arb("51/200")
    d = arb("1/40")
    lam = arb("227/1000")
    turning = arb("1/10000")
    nu = arb("142/625")
    q = arb("3/4")
    sigma = (1 - q * q).sqrt()
    pi = arb.pi()
    count = 1024
    step = pi / (2 * count)
    # The max of the two profiles has at most one interior derivative jump.
    # Smooth second derivative <= 2100; jump magnitude <= 2 * 50.
    profile_error = step * step * (arb(2100) / 24 + arb(50) / (2 * pi))
    lipschitz = arb(15)
    phase_threshold = arb("5.0822")
    final_threshold = arb("7.5396")
    cap = 4 * pi * beta.sqrt()

    p0 = (c - kappa) / d
    h0 = (p0 + (p0 * p0 - 1).sqrt()).log()
    base = 4 * pi * (kappa.sqrt() + (beta * (beta - kappa)).sqrt()) + nu * h0

    # Uniform arcsine quadrature in psi, t = sin(psi)^2.
    quadrature = []
    for i in range(count):
        psi = pi * arb(2 * i + 1) / (4 * count)
        root_t = psi.sin() ** 2
        entries = []
        for e in (arb("23/100"), arb("7/25")):
            a0 = beta - e
            denominator_log = (a0 + (e - kappa) * root_t).log()
            entries.append((a0 + e * root_t, root_t, denominator_log))
        quadrature.append(entries)

    def profile_upper(v):
        total = arb(0)
        qv = q * v
        sv = sigma * v
        for entries in quadrature:
            values = []
            for intercept, root_t, denominator_log in entries:
                real = intercept - qv * root_t
                imag = sv * root_t
                values.append((real * real + imag * imag).log() / 2 - denominator_log)
            total += values[0].max(values[1])
        return total / count + profile_error

    def phase_upper(v):
        real = beta - q * v
        imag = sigma * v
        radius = (real * real + imag * imag).sqrt()
        root_real = (beta * (radius + real) / 2).sqrt()
        x = c - q * v
        # Re acosh((x + i*imag)/d), via the exact confocal ellipse formula.
        distance_plus = ((x + d) ** 2 + imag * imag).sqrt()
        distance_minus = ((x - d) ** 2 + imag * imag).sqrt()
        ellipse = (distance_plus + distance_minus) / (2 * d)
        legendre = (ellipse + (ellipse * ellipse - 1).sqrt()).log()
        return (
            base
            + lam * profile_upper(v)
            + turning * (radius / (beta - kappa)).log()
            - nu * legendre
            - 4 * pi * root_real
        )

    stack = [(0, 0)]
    leaves = []
    evaluations = 0
    max_depth = 0
    while stack:
        node, depth = stack.pop()
        denominator = 1 << depth
        midpoint = arb(2 * node + 1) / denominator
        radius = arb(1) / denominator
        center_bound = phase_upper(midpoint)
        interval_bound = center_bound + lipschitz * radius
        evaluations += 1
        if interval_bound < phase_threshold:
            leaves.append(
                {
                    "node": node,
                    "depth": depth,
                    "upper_ball": str(interval_bound),
                }
            )
            max_depth = max(max_depth, depth)
        else:
            if depth >= 24:
                raise RuntimeError(
                    f"Unclosed interval at node={node}, depth={depth}: {interval_bound}"
                )
            stack.append((2 * node + 1, depth + 1))
            stack.append((2 * node, depth + 1))
        if evaluations % 1000 == 0:
            print(
                json.dumps(
                    {
                        "evaluations": evaluations,
                        "accepted": len(leaves),
                        "pending": len(stack),
                        "max_depth": max_depth,
                    }
                ),
                flush=True,
            )

    # Dyadic interval lengths are exact integers in the common denominator.
    coverage_units = sum(1 << (max_depth - leaf["depth"]) for leaf in leaves)
    assert coverage_units == (1 << max_depth)
    assert len(leaves) * 2 - 1 == evaluations
    alpha = q.acos()
    frequency_rate = phase_threshold + arb("17/5") * alpha
    assert frequency_rate < final_threshold
    assert final_threshold < cap
    result = {
        "status": "certified",
        "arithmetic": "Arb real balls",
        "python_flint_version": flint.__version__,
        "precision_bits": ctx.prec,
        "angle_cosine": "3/4",
        "frequency_ratio": "17/5",
        "contour_interval": ["0", "2"],
        "midpoint_count": count,
        "profile_first_derivative_bound": 50,
        "profile_second_derivative_bound": 2100,
        "maximum_profile_switches": 1,
        "profile_quadrature_error_ball": str(profile_error),
        "phase_lipschitz_bound": 15,
        "phase_upper": "5.0822",
        "frequency_rate_ball": str(frequency_rate),
        "eventual_exponent": "7.5396",
        "cap_ball": str(cap),
        "margin_ball": str(cap - final_threshold),
        "evaluations": evaluations,
        "accepted_intervals": len(leaves),
        "maximum_depth": max_depth,
        "exact_dyadic_coverage_verified": True,
        "leaves": leaves,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "leaves"}))


if __name__ == "__main__":
    main()
