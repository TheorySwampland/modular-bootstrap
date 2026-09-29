"""Independent Arb certificate for the six-shape vacuum contour.

Run with uv run --with python-flint python certificate.py.
Every successful box bound includes the infinite q-series tails.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from pathlib import Path

import flint
from flint import arb, fmpq, fmpz_poly, ctx

SHAPE = [(21000, 6000, 11692), (21000, 16000, 231413),
         (23000, 2500, 121173), (23000, 6000, 46115),
         (23000, 10000, 197463), (25000, 2500, 57864)]
N = 48
R = fmpq(1, 20)


def exact_coefficient():
    e = fmpz_poly([1] + [240 * sum(d**3 for d in range(1, n+1) if n % d == 0)
                            for n in range(1, N+1)])
    d = fmpz_poly([0, 1])
    for n in range(1, N+1):
        fac = [0] * (min(N//n, 24)*n+1)
        for k in range(min(N//n, 24)+1):
            fac[k*n] = (-1)**k * math.comb(24, k)
        d = (d * fmpz_poly(fac)).truncate(N+1)
    e3 = (e**3).truncate(N+1)
    e6 = (e3**2).truncate(N+1)
    e3d = (e3*d).truncate(N+1)
    d2 = (d*d).truncate(N+1)
    return [[int((e6-2*j*e3d+(j*j+b*b)*d2)[k]) for k in range(N+1)]
            for j, b, _ in SHAPE]


def horner(coefficient, x):
    out = arb(0)
    for c in reversed(coefficient):
        out = out*x+c
    return out


def hull(a, b):
    return a.union(b)


def h_endpoint(y):
    if y.is_zero():
        return arb(1)
    return y.log1p()/y


def log_divided(a, x):
    """a*log(1+a*x)/(a*x), extended at x=0. x must be nonnegative."""
    y = a*x
    if not y > -1:
        return arb('nan')
    # H(y)=log1p(y)/y=int_0^1 (1+t*y)^(-1) dt is decreasing.
    h = hull(h_endpoint(y.upper()), h_endpoint(y.lower()))
    return a*h


class Certificate:
    def __init__(self):
        assert arb(24*R/(1-R)).exp() < 4
        self.coeff = exact_coefficient()
        self.corr = [[[w[k]*w[k+d] for k in range(N-d+1)]
                      for d in range(1, N+1)] for w in self.coeff]
        er = 1+480*R*(1+4*R+R*R)/(1-R)**4
        dr = 4*R
        self.majorant = [er**6+2*j*er**3*dr+(j*j+b*b)*dr*dr
                         for j, b, _ in SHAPE]
        self.strength = [(arb(n)*arb('0.999')).union(arb(n)*arb('1.001'))/10**9
                         for _, _, n in SHAPE]
        self.evaluated = 0

    def radial(self, r):
        q = r*r
        qq = q*q
        zeta = q/R
        base = zeta**(N+1)
        t = [base/(1-zeta), (N+1)*base/(1-zeta)**2,
             (N+1)**2*base*(1+zeta)/(1-zeta)**3]
        radial_data = []
        for w, corr, mr in zip(self.coeff, self.corr, self.majorant):
            tails = [mr*tk for tk in t]
            ps = [horner([abs(wi)*i**k for i, wi in enumerate(w)], q)
                  for k in range(3)]
            omitted = 8*(ps[0]*tails[2]+ps[2]*tails[0]
                         +2*ps[1]*tails[1]+tails[0]*tails[2])
            w0 = horner(w, q) + arb(0, tails[0].upper())
            cq = []
            qpower = q
            for cd in corr:
                cq.append(horner(cd, qq)*qpower)
                qpower *= q
            radial_data.append((cq, omitted.upper(), w0*w0))
        return (1+r)**2/(2*r), radial_data

    def angular(self, v):
        # U_n(cos(theta))=sum_{k=0}^n exp(i*(n-2*k)*theta).
        # Its derivative is bounded on [-1,1] by n(n+1)(n+2)/3.
        # This follows by writing U_n as a sum of T_j and |T_j'|<=j^2.
        mid, rad = v.mid(), v.rad()
        usq = []
        u0, u1 = arb(1), 2*mid
        for n in range(N):
            if n == 0:
                un = u0
            elif n == 1:
                un = u1
            else:
                u0, u1 = u1, 2*mid*u1-u0
                un = u1
            width = n*(n+1)*(n+2)//3 * rad
            val = un + arb(0, width.upper())
            usq.append(val*val)
        return usq

    def evaluate(self, r, v, radial=None, angular=None):
        self.evaluated += 1
        pref, data = self.radial(r) if radial is None else radial
        usq = self.angular(v) if angular is None else angular
        result = arb(0)
        for (corr, omitted, denominator), strength in zip(data, self.strength):
            if not denominator > 0:
                return arb('nan')
            divided = -4*(1+v)*sum((c*u for c, u in zip(corr, usq)), arb(0))
            divided += arb(0, omitted)
            a = divided/denominator
            # f(a,y)=log1p(a*y)/y is increasing in a and decreasing
            # in y>=0, for 1+a*y>0. Extended f(a,0)=a.
            # These monotonicities avoid rejecting negative log contributions.
            au = a.upper()
            yl = max(arb(0), (1-v).lower())
            if yl.is_zero():
                ld = au
            elif 1+au*yl > 0:
                ld = (au*yl).log1p()/yl
            else:
                return arb('nan')
            if not ld.is_finite():
                return arb('nan')
            result += (strength*ld).upper()
        return pref*result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--precision', type=int, default=96)
    parser.add_argument('--r-slab', type=int, default=0)
    parser.add_argument('--r-slabs', type=int, default=1)
    parser.add_argument('--max-boxes', type=int, default=1000000)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('result.json'))
    parser.add_argument('--sample', action='store_true')
    parser.add_argument('--verify', type=Path,
                        help='Replay a saved cover and verify its exact partition.')
    args = parser.parse_args()
    assert args.r_slabs > 0 and 0 <= args.r_slab < args.r_slabs
    assert args.precision >= 64 and args.max_boxes > 0
    ctx.prec = args.precision
    cert = Certificate()
    start = time.monotonic()
    if args.sample:
        for r in ['.1355', '.13625', '.137']:
            for v in ['-1', '-.9', '-.5', '0', '.5', '.9', '.99', '1']:
                print(r, v, cert.evaluate(arb(r), arb(v)), flush=True)
        return
    # Represent all endpoints by integer dyadic coordinates in the fixed domain.
    # r=1355/10000 + (15/10000)*(slab+x)/r_slabs; v=y in [0,1].
    # The other half follows from S(r,-v)=(1-v)/(1+v)*S(r,v).
    def intervals(box):
        ri, rd, vi, vd = box
        ra = arb(1355)/10000+arb(15)*(args.r_slab+arb(ri)/2**rd)/(10000*args.r_slabs)
        rb = arb(1355)/10000+arb(15)*(args.r_slab+arb(ri+1)/2**rd)/(10000*args.r_slabs)
        va = arb(vi)/2**vd
        vb = arb(vi+1)/2**vd
        return hull(ra, rb), hull(va, vb)

    pending = [(0, 0, 0, 0)]
    passed = 0
    maximum = arb('-inf')
    cover_hash = hashlib.sha256()
    max_depth = [0, 0]
    radial_cache = {}
    angular_cache = {}
    accepted = []
    saved = None
    if args.verify:
        document = json.loads(args.verify.read_text())
        assert document['r_slab'] == args.r_slab and document['r_slabs'] == args.r_slabs
        saved = {tuple(box) for box in document['leaf']}
        assert len(saved) == len(document['leaf'])
        assert all(len(box) == 4 and all(type(x) is int for x in box)
                   and 0 <= box[0] < 2**box[1] and 0 <= box[2] < 2**box[3]
                   for box in saved)
        saved_max_depth = max(rd+vd for _, rd, _, vd in saved)
    while pending and cert.evaluated < args.max_boxes:
        box = pending.pop()
        r, v = intervals(box)
        rk, vk = box[:2], box[2:]
        if rk not in radial_cache:
            radial_cache[rk] = cert.radial(r)
        if vk not in angular_cache:
            angular_cache[vk] = cert.angular(v)
        out = cert.evaluate(r, v, radial_cache[rk], angular_cache[vk])
        accept = box in saved if saved is not None else out.is_finite() and out < 1
        if accept:
            assert out.is_finite() and out < 1
            passed += 1
            accepted.append(box)
            if saved is not None:
                saved.remove(box)
            maximum = max(maximum, out.upper())
            cover_hash.update((str(box)+'\n').encode())
            max_depth = [max(max_depth[0], box[1]), max(max_depth[1], box[3])]
        else:
            ri, rd, vi, vd = box
            if saved is not None:
                assert rd+vd < saved_max_depth, 'Missing saved partition leaf'
            # A radial fractional width ~one fortieth the angular width is
            # initially balanced; exact Arb success is the only acceptance rule.
            if rd < vd-5:
                pending.extend([(2*ri, rd+1, vi, vd), (2*ri+1, rd+1, vi, vd)])
            else:
                pending.extend([(ri, rd, 2*vi, vd+1), (ri, rd, 2*vi+1, vd+1)])
        if cert.evaluated % 1000 == 0:
            print(json.dumps({'evaluated': cert.evaluated, 'passed': passed,
                'pending': len(pending), 'maximum': str(maximum),
                'seconds': time.monotonic()-start, 'box': box}), flush=True)
    result = {'complete': not pending, 'r_slab': args.r_slab, 'r_slabs': args.r_slabs,
              'precision': ctx.prec, 'cutoff': N, 'cauchy_radius': '1/20',
              'evaluated': cert.evaluated, 'passed': passed, 'remaining': len(pending),
              'maximum_upper': str(maximum), 'max_depth': max_depth,
              'cover_sha256': cover_hash.hexdigest(), 'seconds': time.monotonic()-start,
              'coefficient_sha256': hashlib.sha256(json.dumps(cert.coeff).encode()).hexdigest()}
    if saved is not None:
        assert not saved, 'Extraneous or overlapping saved partition leaf'
        result['saved_cover_reverified'] = True
    else:
        args.output.with_suffix('.cover.json').write_text(json.dumps({
            'r_slab': args.r_slab, 'r_slabs': args.r_slabs,
            'leaf': accepted}, separators=(',', ':'))+'\n')
    result['source_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['python_flint_version'] = flint.__version__
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result), flush=True)
    if pending:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
