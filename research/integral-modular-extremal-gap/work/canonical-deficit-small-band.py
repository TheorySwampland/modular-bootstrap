"""Unexecuted draft of a scalar-band canonical deficit diagnostic at a=3.

From the research unit directory, run with:
    uv run --with mpmath python work/canonical-deficit-small-band.py

Status at the 2026-10-23 wind-down: the numerical diagnostic has not run.
This is a proposed high-precision diagnostic, not an interval certificate.
The input band is the complete shaped band, since D=.45<1/2. Every
arithmetic denominator is retained through exact Ramanujan zeta ratios;
the continued nonzero/nonzero-spin constant is identically absent.
The kernel is replaced by its finite Taylor series before matrix inversion;
the displayed kernel tails do not bound the resulting inverse error. The
positive canonical source is also truncated. The scalar rank term and the
minimum-energy threshold-anchor formula are retained. Neither the formula
implementation nor the sign scan has been validated. No large-charge
conclusion follows from this proposed computation.
"""

import argparse
import json
import time
from pathlib import Path

import mpmath as mp


def divisor_sum(j, exponent):
    return mp.fsum(mp.mpf(d) ** exponent for d in range(1, j + 1) if j % d == 0)


def even_tail(z, order):
    ratio = z * z / ((2 * order + 3) * (2 * order + 4))
    assert ratio < 1
    return z ** (2 * order + 2) / mp.factorial(2 * order + 2) / (1 - ratio)


def diagnostic(degree, digits, grid):
    mp.mp.dps = digits
    started = time.monotonic()
    a, D, C = mp.mpf(3), mp.mpf('.45'), mp.mpf('1.08')
    multiplicity, floor = mp.mpf(1), mp.mpf('.5')
    assert 2 * D < 1
    source_order = max(100, degree + 20)
    powers = [mp.mpf('.5')] + [mp.mpf(n) for n in range(1, degree + 1)]
    q = mp.matrix([1 / p for p in powers])
    gram = mp.matrix([[1 / (p + r) for r in powers] for p in powers])
    lam = [12 * D] + [
        (-1) ** n * (4 * mp.pi * D) ** (2 * n)
        * mp.zeta(2 * n) / mp.zeta(2 * n + 1) / mp.factorial(2 * n)
        for n in range(1, degree + 1)
    ]
    matrix = mp.eye(degree + 1) + mp.diag(lam) * gram

    gamma = [mp.mpf(0)] + [
        (2 * mp.pi) ** (2 * n) * (a ** n - (a - 2) ** n)
        / mp.factorial(2 * n)
        for n in range(1, source_order + 1)
    ]
    source = [mp.mpf(0), mp.mpf(0)] + [
        2 * D ** n * mp.fsum(gamma[p] * gamma[n - p] for p in range(1, n))
        for n in range(2, source_order + 1)
    ]
    source_moment = mp.matrix([
        mp.fsum(source[n] / (n + p) for n in range(2, source_order + 1))
        for p in powers
    ])
    source_mass = mp.fsum(source[n] / n for n in range(2, source_order + 1))

    # u=rho-Phi*v; u_c=-1+Phi*z; f_g=Phi*f. The matrix represents
    # I+R_K on its exact finite range, without quadrature or an inverse Gram.
    inverse = matrix ** -1
    v = inverse * mp.diag(lam) * source_moment
    z = inverse * mp.diag(lam) * q
    f = inverse * mp.matrix(lam)
    u_moment = source_moment - gram * v
    uc_moment = -q + gram * z
    fg_moment = gram * f
    tau = -source_mass + (q.T * v)[0]
    tau_reciprocal = -source_mass + (z.T * source_moment)[0]
    zeta_gap = -1 + (q.T * f)[0]

    # c_D=-t(U_1+1_I u_c), U_1=(1-4*pi*E)*exp(-2*pi*E).
    # The two scalar integrals combine analytically. The nonzero-spin
    # contribution has a MINUS sign because c_D=-t(eta).
    tail_rows = 48
    bessel_sum = mp.fsum(
        divisor_sum(j, 0) * (
            mp.besselk(0, 2 * mp.pi * j)
            - 4 * mp.pi * j * mp.besselk(1, 2 * mp.pi * j)
        )
        for j in range(1, tail_rows + 1)
    )
    capacity = (q.T * z)[0] - mp.euler - mp.log(2 * mp.pi * D) - 2 - 4 * bessel_sum
    ratio = mp.exp(-2 * mp.pi)
    capacity_tail = 4 * mp.sqrt(2) * (1 + 4 * mp.pi) * ratio ** (tail_rows + 1) * (
        tail_rows + 1 - tail_rows * ratio
    ) / (1 - ratio) ** 2
    assert capacity > 0
    anchor_coefficient = (tau - multiplicity * zeta_gap) / capacity
    effective_moment = mp.matrix([
        multiplicity - u_moment[i] - multiplicity * fg_moment[i]
        - anchor_coefficient * uc_moment[i]
        for i in range(degree + 1)
    ])

    def canonical(E, j):
        def chiral(t):
            return mp.cosh(2 * mp.pi * mp.sqrt(a * t)) - mp.cosh(
                2 * mp.pi * mp.sqrt((a - 2) * t)
            )
        return 2 * chiral(E + j) * chiral(E - j)

    factors = {}
    for j in range(int(mp.floor(2 * C)) + 1):
        factors[j] = [mp.mpf(0)] + [
            (-1) ** n * (2 * mp.pi) ** (2 * n) * D ** n
            / mp.factorial(2 * n) * (
                mp.zeta(2 * n) / mp.zeta(2 * n + 1) if j == 0
                else divisor_sum(j, -2 * n) / mp.zeta(2 * n + 1)
            ) * effective_moment[n]
            for n in range(1, degree + 1)
        ]

    def density(E, j):
        result = canonical(E, j) + anchor_coefficient * (-1 if j == 0 else 2 * divisor_sum(j, 0))
        if j == 0:
            result += 12 * mp.sqrt(E * D) * effective_moment[0]
        previous, current = mp.mpf(2), 4 * E
        total = []
        for n in range(1, degree + 1):
            value = current if n == 1 else 4 * E * current - 4 * j * j * previous
            if n > 1:
                previous, current = current, value
            total.append(factors[j][n] * value)
        return result + mp.fsum(total)

    def point(theta, j):
        if j == 0:
            E = D + (C - D) * mp.sin(theta) ** 2
            measure = 2 * (C - D) * mp.sin(theta) * mp.cos(theta) / E
            radius = mp.sqrt(C * (C - D)) * mp.cos(theta)
        else:
            extent = (C - mp.mpf(j) / 2) ** 2 / C
            E = j + extent * mp.sin(theta) ** 2
            measure = 2 * mp.sqrt(extent) * mp.cos(theta) / mp.sqrt(
                2 * j + extent * mp.sin(theta) ** 2
            )
            radius = (C - mp.mpf(j) / 2) * mp.cos(theta)
        return E, measure, radius

    def deficit(theta, j):
        E = point(theta, j)[0]
        return floor * canonical(E, j) - density(E, j)

    records = []
    total_moment = mp.mpf(0)
    for j in range(int(mp.floor(2 * C)) + 1):
        nodes = [mp.pi * k / (2 * grid) for k in range(grid + 1)]
        values = [deficit(t, j) for t in nodes]
        roots = []
        for left, right, fl, fr in zip(nodes[:-1], nodes[1:], values[:-1], values[1:]):
            if fl * fr >= 0:
                continue
            for _ in range(180):
                middle = (left + right) / 2
                fm = deficit(middle, j)
                if fl * fm <= 0:
                    right, fr = middle, fm
                else:
                    left, fl = middle, fm
            roots.append((left + right) / 2)
        breaks = [mp.mpf(0)] + roots + [mp.pi / 2]
        intervals = []
        row_moment = mp.mpf(0)
        for left, right in zip(breaks[:-1], breaks[1:]):
            if deficit((left + right) / 2, j) <= 0:
                continue
            def integrand(theta):
                _, measure, radius = point(theta, j)
                return mp.exp(4 * mp.pi * radius) * deficit(theta, j) * measure
            piece = mp.quad(integrand, [left, right])
            row_moment += piece
            intervals.append({
                'energy_left': str(point(left, j)[0]),
                'energy_right': str(point(right, j)[0]),
                'moment': str(piece),
            })
        total_moment += row_moment * (1 if j == 0 else 2)
        records.append({
            'spin': j,
            'multiplicity_of_row': 1 if j == 0 else 2,
            'sample_min_deficit': str(min(values)),
            'sample_max_deficit': str(max(values)),
            'deficit_at_lower_edge': str(values[0]),
            'deficit_at_upper_edge': str(values[-1]),
            'root_energy': [str(point(t, j)[0]) for t in roots],
            'positive_interval': intervals,
            'positive_moment_one_row': str(row_moment),
        })
        print('row', j, 'moment', mp.nstr(row_moment, 16), 'roots', len(roots), flush=True)

    source_tail = even_tail(4 * mp.pi * mp.sqrt(a * D), source_order)
    interior_kernel_tail = 2 * even_tail(4 * mp.pi * D, degree)
    exterior_kernel_tail = 4 * even_tail(4 * mp.pi * mp.sqrt(C * D), degree)
    return {
        'status': 'NUMERICAL_DIAGNOSTIC_NOT_CERTIFIED',
        'a': str(a), 'D': str(D), 'C': str(C), 'M': str(multiplicity),
        'floor': str(floor), 'digits': digits, 'kernel_degree': degree,
        'source_degree': source_order, 'sign_scan_intervals': grid,
        'tau': str(tau), 'tau_reciprocity_error': str(abs(tau - tau_reciprocal)),
        'zeta_gap': str(zeta_gap), 'capacity': str(capacity),
        'capacity_bessel_tail_bound': str(capacity_tail),
        'anchor_coefficient': str(anchor_coefficient),
        'positive_moment': str(total_moment),
        'log_positive_moment_over_a': str(mp.log(total_moment) / a) if total_moment else None,
        'comparison_cap_exponent': str(4 * mp.pi * mp.sqrt(mp.mpf('.36'))),
        'source_uniform_tail_bound': str(source_tail),
        'interior_kernel_uniform_tail_bound': str(interior_kernel_tail),
        'exterior_kernel_uniform_tail_bound': str(exterior_kernel_tail),
        'row': records, 'seconds': time.monotonic() - started,
        'limitation': 'No interval arithmetic, certified root count, full residual enclosure, or asymptotic inference.',
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--degree', type=int, default=48)
    parser.add_argument('--digits', type=int, default=90)
    parser.add_argument('--grid', type=int, default=160)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    result = diagnostic(args.degree, args.digits, args.grid)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in (
        'status', 'tau', 'zeta_gap', 'capacity', 'anchor_coefficient',
        'positive_moment', 'log_positive_moment_over_a', 'seconds'
    )}, indent=2))


if __name__ == '__main__':
    main()
