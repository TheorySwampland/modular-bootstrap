"""Independent Arb certificate of the round-20 joint primary shape bound.

Run with uv run --with python-flint python certificate.py --cover.
All rectangle endpoints are rational; no floating-point value certifies a sign.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
from functools import lru_cache

from flint import arb, ctx

ctx.prec = 128
N = 24
SHAPE = [(21000, 6000, 11692), (21000, 16000, 231413),
         (23000, 2500, 121173), (23000, 6000, 46115),
         (23000, 10000, 197463), (25000, 2500, 57864)]


def a(x):
    if isinstance(x, Q):
        return arb(x.numerator) / x.denominator
    return arb(x)


def ball(lo, hi):
    return a(lo).union(a(hi))


def mul(p, q):
    out = [0] * (N + 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q[:N + 1 - i]):
            out[i + j] += x * y
    return out


def power(p, n):
    r = [1] + [0] * N
    for _ in range(n):
        r = mul(r, p)
    return r


def polynomial(p, x):
    y = a(p[-1])
    for c in reversed(p[:-1]):
        y = y * x + c
    return y


def coefficient():
    from math import comb
    e = [1] + [240 * sum(d ** 3 for d in range(1, n + 1) if n % d == 0)
               for n in range(1, N + 1)]
    d = [0, 1] + [0] * (N - 1)
    for k in range(1, N + 1):
        f = [0] * (N + 1)
        for j in range(min(24, N // k) + 1):
            f[k * j] = (-1) ** j * comb(24, j)
        d = mul(d, f)
    e3 = power(e, 3)
    e6, e3d, d2 = mul(e3, e3), mul(e3, d), mul(d, d)
    return [[e6[i] - 2 * J * e3d[i] + (J * J + B * B) * d2[i]
             for i in range(N + 1)] for J, B, _ in SHAPE]


COEF = coefficient()
AUTO = [[[w[j] * w[j + d] for j in range(N + 1 - d)]
         for d in range(1, N + 1)] for w in COEF]
R = a(Q(1, 1000))
ER = 1 + 480 * R * (1 + 4 * R + R * R) / (1 - R) ** 4
DR = 4 * R
assert (24 * R / (1 - R)).exp() < 4
MAJORANT = [ER ** 6 + 2 * J * ER ** 3 * DR + (J * J + B * B) * DR ** 2
             for J, B, _ in SHAPE]
WEIGHT = [ball(Q(999 * n, 10**12), Q(1001 * n, 10**12))
          for _, _, n in SHAPE]


def tail(rhi, w, majorant):
    q = a(rhi) ** 2
    z = q / R
    t0 = majorant * z ** (N + 1) / (1 - z)
    t1 = majorant * (N + 1) * z ** (N + 1) / (1 - z) ** 2
    t2 = majorant * (N + 1) ** 2 * z ** (N + 1) * (1 + z) / (1 - z) ** 3
    p = [polynomial([abs(c) * i ** k for i, c in enumerate(w)], q)
         for k in range(3)]
    error = 8 * (p[0] * t2 + p[2] * t0 + 2 * p[1] * t1 + t0 * t2)
    return t0.abs_upper(), error.abs_upper()


def log_divided(x):
    """The decreasing function log(1+x)/x, including its removable value."""
    if not x.lower() > -1:
        return None
    def h(t):
        return arb(1) if t == 0 else t.log1p() / t
    return h(x.lower()).union(h(x.upper()))


@lru_cache(maxsize=50000)
def angular(vlo, vhi):
    v = ball(vlo, vhi)
    u = [arb(1), 2 * v]
    for d in range(2, N):
        u.append(2 * v * u[-1] - u[-2])
    return v, [x ** 2 for x in u]


@lru_cache(maxsize=50000)
def radial(rlo, rhi):
    r = ball(rlo, rhi)
    q = r * r
    qp = [q ** d for d in range(1, N + 1)]
    factor = (1 + r) ** 2 / (2 * r)
    result = []
    for w, au, mr in zip(COEF, AUTO, MAJORANT):
        t0, error = tail(rhi, w, mr)
        real = polynomial(w, q) + arb(0, t0)
        if not real > 0:
            return None
        result.append((real ** 2, error,
                       [qd * polynomial(p, q * q) for qd, p in zip(qp, au)]))
    return factor, result


def bound(rect):
    rlo, rhi, vlo, vhi = rect
    v, up = angular(vlo, vhi)
    data = radial(rlo, rhi)
    if data is None:
        return None
    factor, result = data
    total = arb(0)
    ylo = max(arb(0), (1 - v).lower())
    for (real2, error, correlation), weight in zip(result, WEIGHT):
        diff = -4 * (1 + v) * sum(c * ud for c, ud in zip(correlation, up))
        diff += arb(0, error)
        bhi = (diff / real2).upper()
        # f(b,y)=log1p(b*y)/y increases in b and decreases in y>=0,
        # throughout 1+b*y>0. Its removable value at y=0 is b.
        if ylo == 0:
            fhi = bhi
        else:
            x = bhi * ylo
            if not 1 + x > 0:
                return None
            fhi = x.log1p() / ylo
        total += weight * factor * fhi
    return total


def prefix():
    """Certify 0<r<=1/10000 without an interval division by r."""
    h = a(Q(1, 10000))
    q = h * h
    total = arb(0)
    for w, mr, weight in zip(COEF, MAJORANT, WEIGHT):
        t0, error = tail(Q(1, 10000), w, mr)
        # |W_N(q)-1| + T0 <= p, and |U_(d-1)(v)|<=d on [-1,1].
        p = polynomial([0] + [abs(c) for c in w[1:]], q) + t0
        assert p < 1
        # Divide the finite divided-difference bound by r before evaluating
        # at h. Every monomial has nonnegative coefficient and power >=1.
        divided = arb(0)
        for d in range(1, N + 1):
            ac = [abs(w[j] * w[j + d]) for j in range(N + 1 - d)]
            divided += 8 * d * d * h ** (2 * d - 1) * polynomial(ac, q * q)
        # Tail/r is increasing: T_k are positive sums beginning at r^(2N+2),
        # and every P_k has nonnegative powers. Thus evaluate error/h at h.
        divided += error / h
        total += weight * (1 + h) ** 2 / 2 * divided / (1 - p) ** 2
    assert total < a(Q(29, 2500))
    return str(total.upper())


def split(rect):
    rlo, rhi, vlo, vhi = rect
    # Equalized geometric coordinates r/(1/128), v.
    if 128 * (rhi - rlo) > vhi - vlo:
        mid = (rlo + rhi) / 2
        return [(rlo, mid, vlo, vhi), (mid, rhi, vlo, vhi)]
    mid = (vlo + vhi) / 2
    return [(rlo, rhi, vlo, mid), (rlo, rhi, mid, vhi)]


def cover(out, limit):
    start = time.monotonic()
    stack = [(Q(1, 10000), Q(1, 128), Q(0), Q(1))]
    passed, tried, maximum, maxrect = 0, 0, arb(-1000), None
    digest = hashlib.sha256()
    last = start
    with out.with_suffix('.rectangle.jsonl').open('w') as f:
        while stack:
            rect = stack.pop()
            value = bound(rect)
            tried += 1
            if value is not None and value < a(Q(19, 10)):
                passed += 1
                if value.upper() > maximum:
                    maximum, maxrect = value.upper(), rect
                record = json.dumps([str(t) for t in rect] + [str(value.upper())]) + '\n'
                f.write(record)
                digest.update(record.encode())
            else:
                stack.extend(split(rect))
            now = time.monotonic()
            if now - last > 10:
                print(json.dumps({'tried': tried, 'passed': passed, 'pending': len(stack),
                                  'maximum': str(maximum), 'seconds': now - start}), flush=True)
                last = now
            if limit and tried >= limit:
                break
    result = {'complete': not stack, 'N': N, 'precision_bits': ctx.prec,
              'prefix_bound': prefix(), 'tried': tried, 'passed': passed,
              'pending': len(stack), 'maximum_upper': str(maximum),
              'maximum_rectangle': [str(x) for x in maxrect] if maxrect else None,
              'rectangle_sha256': digest.hexdigest(), 'seconds': time.monotonic() - start}
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--cover', action='store_true')
    parser.add_argument('--limit', type=int, default=0)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('certificate.json'))
    args = parser.parse_args()
    print('prefix', prefix(), flush=True)
    if args.cover:
        cover(args.output, args.limit)
    else:
        for r in [Q(1, 10000), Q(1, 256), Q(1, 128)]:
            for v in [Q(0), Q(1, 2), Q(1)]:
                print(r, v, bound((r, r, v, v)))
