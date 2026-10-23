"""Scalar-band canonical deficit diagnostic and finite-a sign certificate.

From the research unit directory, run with:
    uv run --with mpmath python work/canonical-deficit-small-band.py
    uv run --with mpmath --with python-flint python work/canonical-deficit-small-band.py \
        --certify --degree 32 --bits 512 --output work/canonical-deficit-small-band.certified.json

The default mode is a high-precision diagnostic, not an interval certificate.
The input band is the complete shaped band, since D=.45<1/2. Every
arithmetic denominator is retained through exact Ramanujan zeta ratios;
the continued nonzero/nonzero-spin constant is identically absent.
The kernel is replaced by its finite Taylor series before matrix inversion;
the displayed kernel tails do not bound the resulting inverse error. The
positive canonical source is also truncated. The scalar rank term and the
minimum-energy threshold-anchor formula are retained. Neither the formula
implementation nor the sign scan is certified by that mode. The --certify
mode separately uses Arb, a finite positive-form test, and explicit full
inverse perturbation bounds to enclose selected density values. It also
includes the full-MWK scalar source and its exact six-anchor correction.
No large-charge conclusion follows from either finite-a computation.
"""

import argparse
import json
import time
from math import comb, factorial
from pathlib import Path

import mpmath as mp


def certify(degree=32, bits=512):
    """Enclose full-inverse signs at a=3; no root scan or asymptotic inference."""
    from flint import arb, arb_mat, ctx

    ctx.prec = bits
    started = time.monotonic()
    D, C, a, pi = arb('0.45'), arb('1.08'), arb(3), arb.pi()
    dimension = degree + 1
    source_order, tail_rows = 100, 48
    powers = [arb('0.5')] + [arb(n) for n in range(1, dimension)]
    gram = arb_mat([[1 / (p + r) for r in powers] for p in powers])
    q = arb_mat([[1 / p] for p in powers])
    lam = [12 * D] + [
        (-1) ** n * (4 * pi * D) ** (2 * n)
        * arb(2 * n).zeta() / arb(2 * n + 1).zeta() / factorial(2 * n)
        for n in range(1, dimension)
    ]
    diagonal = arb_mat([[lam[i] if i == j else 0 for j in range(dimension)]
                        for i in range(dimension)])
    identity = arb_mat([[int(i == j) for j in range(dimension)]
                       for i in range(dimension)])
    matrix = identity + diagonal * gram

    # On range(Phi), P_K >= mu I iff (1-mu)G + G Lambda G > 0.
    # The operator is the identity on the orthogonal complement.
    mu = arb('0.03')
    positive_form = (1 - mu) * gram + gram * diagonal * gram
    lower = [[arb(0) for _ in range(dimension)] for _ in range(dimension)]
    pivots = []
    for i in range(dimension):
        pivot = positive_form[i, i] - sum(
            (lower[i][k] ** 2 * pivots[k] for k in range(i)), arb(0)
        )
        if not pivot > 0:
            raise ArithmeticError(f'Positive-form interval test failed at pivot {i}: {pivot}')
        pivots.append(pivot)
        lower[i][i] = arb(1)
        for j in range(i + 1, dimension):
            lower[j][i] = (positive_form[j, i] - sum(
                (lower[j][k] * lower[i][k] * pivots[k] for k in range(i)), arb(0)
            )) / pivot

    def tail(z, order):
        ratio = z ** 2 / ((2 * order + 3) * (2 * order + 4))
        assert ratio < 1
        return z ** (2 * order + 2) / factorial(2 * order + 2) / (1 - ratio)

    interior_tail = tail(4 * pi * D, degree)
    # |Delta R(E,E')| <= kernel_factor E E', hence ||Delta R|| <= interior_tail.
    kernel_factor = 2 * interior_tail / D ** 2
    coercivity = mu - interior_tail
    assert coercivity > 0
    energy_norm = D / arb(2).sqrt()

    def norm_coeff(vector):
        return (vector.transpose() * gram * vector)[0, 0].sqrt()

    def inflate(value, error):
        return value + arb(0, error.abs_upper())

    def dot(left, right):
        return (left.transpose() * right)[0, 0]

    def show(value):
        return value.str(35)

    z = matrix.solve(diagonal * q)
    gap_column = arb_mat([[value] for value in lam])
    f = matrix.solve(gap_column)
    h_norm, f_norm = norm_coeff(z), norm_coeff(f)
    h_moment, f_moment = gram * z, gram * f
    uc_moment = h_moment - q
    Lh, Lf = D + energy_norm * h_norm, D + energy_norm * f_norm
    h_error = kernel_factor * energy_norm * Lh / coercivity
    f_error = kernel_factor * energy_norm * Lf / coercivity
    R1_norm = norm_coeff(diagonal * q) + kernel_factor * energy_norm * D
    Rg_norm = norm_coeff(gap_column) + kernel_factor * energy_norm * D

    bessel_sum = sum((
        arb(sum(1 for d in range(1, j + 1) if j % d == 0)) * (
            (2 * pi * j).bessel_k(0) - 4 * pi * j * (2 * pi * j).bessel_k(1)
        ) for j in range(1, tail_rows + 1)
    ), arb(0))
    ratio = (-2 * pi).exp()
    bessel_tail = 4 * arb(2).sqrt() * (1 + 4 * pi) * ratio ** (tail_rows + 1) * (
        tail_rows + 1 - tail_rows * ratio
    ) / (1 - ratio) ** 2
    capacity_approx = dot(q, z) - arb.const_euler() - (2 * pi * D).log() - 2 - 4 * bessel_sum
    capacity_error = kernel_factor * D * Lh + R1_norm * h_error + bessel_tail
    capacity = inflate(capacity_approx, capacity_error)
    assert capacity > 0
    zeta_gap_approx = -1 + sum((z[i, 0] for i in range(dimension)), arb(0))
    zeta_gap_error = kernel_factor * D * Lh + Rg_norm * h_error
    zeta_gap = inflate(zeta_gap_approx, zeta_gap_error)

    # At a=3, b=a-2=1: ((sqrt(a)+sqrt(b))^(2n)+
    # (sqrt(a)-sqrt(b))^(2n)) is the exact integer recurrence below.
    recurrence = [2, 8]
    for n in range(2, source_order + 1):
        recurrence.append(8 * recurrence[-1] - 4 * recurrence[-2])

    records = {}
    canonical_source = None
    for kind in ('canonical_comparison', 'full_mwk_scalar'):
        source = [arb(0)]
        for n in range(1, source_order + 1):
            common = (2 * pi) ** (2 * n) * D ** n / factorial(2 * n)
            first = 4 ** n * (3 ** n + 1)
            if kind == 'canonical_comparison':
                coefficient = common * (first - 2 * recurrence[n])
            else:
                coefficient = common * (first * arb(2 * n).zeta() - 2 * recurrence[n]) \
                    / arb(2 * n + 1).zeta()
            assert coefficient >= 0
            source.append(coefficient)
        if kind == 'canonical_comparison':
            canonical_source = source
        source_moment = arb_mat([[
            sum((source[n] / (n + p) for n in range(1, source_order + 1)), arb(0))
        ] for p in powers])
        source_mass = sum((source[n] / n for n in range(1, source_order + 1)), arb(0))
        source_norm_squared = sum((
            source[n] * source[m] / (n + m)
            for n in range(1, source_order + 1)
            for m in range(1, source_order + 1)
        ), arb(0))
        source_norm = source_norm_squared.sqrt()
        v = matrix.solve(diagonal * source_moment)
        u_moment = source_moment - gram * v
        u_norm = (source_norm_squared - 2 * dot(v, source_moment)
                  + dot(v, gram * v)).sqrt()
        source_tail = (1 if kind == 'canonical_comparison' else 4) * tail(
            4 * pi * (a * D).sqrt(), source_order
        )
        u_error = (source_tail / 2 + kernel_factor * energy_norm ** 2 * u_norm) / coercivity
        tau_approx = -source_mass + dot(z, source_moment)
        tau_error = source_tail / 2 * (1 + h_norm + h_error) + h_error * source_norm
        tau = inflate(tau_approx, tau_error)
        anchor = (tau - zeta_gap + (6 if kind == 'full_mwk_scalar' else 0)) / capacity

        points = [('0.54', 0), ('0.55', 0), ('0.56', 0)]
        if kind == 'canonical_comparison':
            points += [('1', 1), ('1.001', 1)]
        point_record = []
        for energy_text, spin in points:
            E = arb(energy_text)
            b = (E + (E ** 2 - spin ** 2).sqrt()) / 2
            row_coeff = [12 * (E * D).sqrt() if spin == 0 else arb(0)]
            previous, current = arb(2), 4 * E
            for n in range(1, dimension):
                if n > 1:
                    previous, current = current, 4 * E * current - 4 * spin ** 2 * previous
                arithmetic = (arb(2 * n).zeta() if spin == 0 else sum(
                    (arb(d) ** (-2 * n) for d in range(1, spin + 1) if spin % d == 0), arb(0)
                )) / arb(2 * n + 1).zeta()
                row_coeff.append((-1) ** n * (2 * pi) ** (2 * n) * D ** n
                                 / factorial(2 * n) * arithmetic * current)
            column = arb_mat([[value] for value in row_coeff])
            output_factor = 4 * tail(4 * pi * (b * D).sqrt(), degree) / D
            row_norm = norm_coeff(column) + output_factor * energy_norm
            zeta_x = (-1 if spin == 0 else 2 * sum(
                1 for d in range(1, spin + 1) if spin % d == 0
            )) - dot(column, uc_moment)
            zeta_x_error = output_factor * Lh + row_norm * h_error
            u_output_error = output_factor * energy_norm * u_norm + row_norm * u_error
            gap_output_error = output_factor * Lf + row_norm * f_error
            if kind == 'canonical_comparison':
                first = (2 * pi * (3 * (E + spin)).sqrt()).cosh() \
                    - (2 * pi * (E + spin).sqrt()).cosh()
                second = (2 * pi * (3 * (E - spin)).sqrt()).cosh() \
                    - (2 * pi * (E - spin).sqrt()).cosh()
                direct = 2 * first * second
                direct_error = arb(0)
            else:
                direct = sum((source[n] * (E / D) ** n
                              for n in range(1, source_order + 1)), arb(0))
                direct_error = 4 * tail(4 * pi * (a * E).sqrt(), source_order)
            approximate = direct - dot(column, u_moment) + anchor * zeta_x \
                + sum(row_coeff, arb(0)) - dot(column, f_moment)
            error = u_output_error + anchor.abs_upper() * zeta_x_error \
                + gap_output_error + direct_error
            density = inflate(approximate, error)
            floor_canonical = ((2 * pi * (3 * (E + spin)).sqrt()).cosh()
                               - (2 * pi * (E + spin).sqrt()).cosh()) * (
                (2 * pi * (3 * (E - spin)).sqrt()).cosh()
                - (2 * pi * (E - spin).sqrt()).cosh()
            )
            floor_deficit = floor_canonical - density
            point_record.append({
                'energy': energy_text, 'spin': spin, 'density_enclosure': show(density),
                'full_operator_error_bound': show(error),
                'sign': 'NEGATIVE' if density < 0 else 'POSITIVE' if density > 0 else 'UNRESOLVED',
                'half_canonical_floor_deficit_enclosure': show(floor_deficit),
                'half_canonical_floor_deficit_positive': bool(floor_deficit > 0),
            })
        records[kind] = {
            'source_uniform_tail_bound': show(source_tail),
            'tau_enclosure': show(tau), 'tau_error_bound': show(tau_error),
            'anchor_coefficient_enclosure': show(anchor), 'point': point_record,
        }
        if kind == 'full_mwk_scalar':
            # A polynomial in t=sqrt(E/D) retains the scalar rank term.
            # Translate before taking absolute values to retain cancellation
            # among its derivatives on the actual finite interval.
            left, right = arb('0.549'), arb('0.551')
            effective = [1 - u_moment[i, 0] - f_moment[i, 0]
                         - anchor * uc_moment[i, 0] for i in range(dimension)]
            polynomial = [arb(0) for _ in range(2 * source_order + 1)]
            polynomial[0] = anchor
            polynomial[1] = -12 * D * effective[0]
            for n in range(1, source_order + 1):
                polynomial[2 * n] = canonical_source[n] / 2 - source[n]
                if n <= degree:
                    polynomial[2 * n] -= lam[n] * effective[n]
            t_left, t_right = (left / D).sqrt(), (right / D).sqrt()
            center, radius = (t_left + t_right) / 2, (t_right - t_left) / 2
            center_power = [center ** n for n in range(len(polynomial))]
            translated = [sum((
                polynomial[n] * comb(n, k) * center_power[n - k]
                for n in range(k, len(polynomial))
            ), arb(0)) for k in range(len(polynomial))]
            variation = sum((translated[k].abs_upper() * radius ** k
                             for k in range(1, len(translated))), arb(0))
            uniform_factor = 4 * tail(4 * pi * (right * D).sqrt(), degree) / D
            uniform_coeff = [12 * (right * D).sqrt()] + [
                lam[n].abs_upper() * (right / D) ** n for n in range(1, dimension)
            ]
            uniform_row_norm = sum((uniform_coeff[i] / (2 * powers[i]).sqrt()
                                    for i in range(dimension)), arb(0)) \
                + uniform_factor * energy_norm
            uniform_error = uniform_factor * energy_norm * u_norm + uniform_row_norm * u_error \
                + anchor.abs_upper() * (uniform_factor * Lh + uniform_row_norm * h_error) \
                + uniform_factor * Lf + uniform_row_norm * f_error \
                + arb('4.5') * tail(4 * pi * (a * right).sqrt(), source_order)
            interval_deficit = inflate(translated[0], variation + uniform_error)
            assert interval_deficit > 0
            moment_lower = interval_deficit.lower() \
                * (4 * pi * (C * (C - right)).sqrt()).exp() * (right / left).log()
            records[kind]['scalar_floor_interval'] = {
                'energy_left': '0.549', 'energy_right': '0.551', 'floor': '0.5',
                'deficit_enclosure_on_whole_interval': show(interval_deficit),
                'positive_on_whole_interval': True,
                'full_operator_and_source_error_bound': show(uniform_error),
                'weighted_positive_moment_lower_bound': show(moment_lower),
            }
    return {
        'status': 'PASS_FULL_INVERSE_POINTWISE_CERTIFICATE',
        'a': '3', 'D': '0.45', 'C': '1.08', 'M': '1',
        'bits': bits, 'kernel_degree': degree, 'source_degree': source_order,
        'positive_form_pivots': dimension,
        'finite_operator_coercivity': show(mu),
        'full_operator_coercivity_lower_bound': show(coercivity),
        'kernel_hilbert_schmidt_error_bound': show(interior_tail),
        'capacity_enclosure': show(capacity), 'capacity_error_bound': show(capacity_error),
        'capacity_bessel_tail_bound': show(bessel_tail),
        'zeta_gap_enclosure': show(zeta_gap),
        'source': records, 'seconds': time.monotonic() - started,
        'limitation': 'Selected finite-a signs and one scalar moment lower bound only; no certified root count, upper bound for the full moment, or asymptotic claim. Full-MWK nonzero-spin output is not evaluated.',
    }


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
        'source_kind': 'DENOMINATOR_ONE_CANONICAL_COMPARISON_THROUGH_FULL_INPUT_KERNEL',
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
    parser.add_argument('--certify', action='store_true')
    parser.add_argument('--bits', type=int, default=512)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    result = certify(args.degree, args.bits) if args.certify else diagnostic(args.degree, args.digits, args.grid)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    if args.certify:
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps({key: result[key] for key in (
            'status', 'tau', 'zeta_gap', 'capacity', 'anchor_coefficient',
            'positive_moment', 'log_positive_moment_over_a', 'seconds'
        )}, indent=2))


if __name__ == '__main__':
    main()
