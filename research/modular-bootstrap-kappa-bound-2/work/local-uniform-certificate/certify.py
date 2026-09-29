"""Arb tensor interpolation certificate for a fixed finite integer spectrum.

Run with uv run --with python-flint==0.9.0 python <this-file>.
No optimization or sample-fitting output is trusted by this verifier.
"""

from argparse import ArgumentParser
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time

from flint import arb, ctx

ROOT = Path(__file__).resolve().parent
CSV = ROOT.parent / 'adaptive-crossing' / 'adaptivepc121-integer.csv'
EXPECTED_SHA256 = '27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f'


def q(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def main():
    parser = ArgumentParser()
    parser.add_argument('--degree', type=int, default=32)
    parser.add_argument('--nx', type=int, default=4)
    parser.add_argument('--ny', type=int, default=16)
    parser.add_argument('--tile', type=int)
    parser.add_argument('--threshold', default='0.001')
    parser.add_argument('--precision', type=int, default=256)
    args = parser.parse_args()
    ctx.prec = args.precision
    m = args.degree
    assert m >= 1 and args.nx > 0 and args.ny > 0
    assert hashlib.sha256(CSV.read_bytes()).hexdigest() == EXPECTED_SHA256
    with CSV.open() as source:
        rows = [(Fraction(r['energy']), int(r['abs_spin']), int(r['integer_multiplicity_each_sign'])) for r in csv.DictReader(source)]
    assert len(set((e,j) for e,j,n in rows)) == len(rows)
    assert all(n > 0 and e >= 6 and e >= j >= 0 for e,j,n in rows)
    assert (Fraction(6),0,1) in rows
    pi = arb.pi()
    a = arb(30)
    two_pi = 2*pi
    # Including the exact integer multiplicities avoids logarithmic reconstruction.
    state = [(-two_pi*q(e), two_pi*j, arb(n)*(2 if j else 1)) for e,j,n in rows]
    cosine = [[(pi*q(Fraction(j*k,m))).cos() for k in range(m+1)] for j in range(m+1)]
    node = cosine[1] if m > 1 else [arb(1), arb(-1)]
    edge = [arb(1)/2 if j in (0,m) else arb(1) for j in range(m+1)]

    def thermal(y):
        return sum((n*(e*y).exp() for e,j,n in state), arb(0))

    def vacuum(x,y):
        e = (-two_pi*y).exp()
        return y.sqrt()*(two_pi*a*y).exp()*(1-2*e*(two_pi*x).cos()+e*e)

    def vacuum_floor(y):
        return y.sqrt()*(two_pi*a*y).exp()*(1-(-two_pi*y).exp())**2

    def reduced(x,y):
        return vacuum(x,y) + y.sqrt()*sum((n*(e*y).exp()*(j*x).cos() for e,j,n in state), arb(0))

    def cvalue(x,y):
        radius = x*x+y*y
        sx,sy = -x/radius,y/radius
        return (reduced(x,y)-reduced(sx,sy))/y.sqrt()

    def transform(values):
        # Endpoint-weighted DCT-I: exact interpolant coefficients, enclosed by Arb.
        tmp = [[2*edge[j]/m*sum((edge[k]*values[k][l]*cosine[j][k] for k in range(m+1)), arb(0)) for l in range(m+1)] for j in range(m+1)]
        coeff = [[2*edge[k]/m*sum((edge[l]*tmp[j][l]*cosine[k][l] for l in range(m+1)), arb(0)) for k in range(m+1)] for j in range(m+1)]
        return sum((v.abs_upper() for row in coeff for v in row), arb(0))

    def tile_certificate(ix,iy):
        xl,xh = Fraction(ix,8*args.nx),Fraction(ix+1,8*args.nx)
        yl,yh = Fraction(7,8)+Fraction(iy,4*args.ny),Fraction(7,8)+Fraction(iy+1,4*args.ny)
        x0,hx,y0,hy = (xl+xh)/2,(xh-xl)/2,(yl+yh)/2,(yh-yl)/2
        # rho_x=rho_y=2; A=5/4, B=3/4.
        d = y0-Fraction(5,4)*hy-Fraction(3,4)*hx
        D = y0+Fraction(5,4)*hy+Fraction(3,4)*hx
        Q = abs(x0)+Fraction(5,4)*hx+Fraction(3,4)*hy
        Y = y0+Fraction(5,4)*hy
        dp = min(d/(d*d+Q*Q),D/(D*D+Q*Q))
        assert d > 0 and dp > 0
        # Positive-imaginary-part lower endpoint gives a sharper inverse upper bound.
        lower_imag = max(Fraction(0),abs(x0)-Fraction(5,4)*hx-Fraction(3,4)*hy)
        U = max(d/(d*d+lower_imag*lower_imag),D/(D*D+lower_imag*lower_imag))
        if d <= lower_imag <= D and lower_imag > 0:
            U = max(U,Fraction(1,2)/lower_imag)
        sylo = min(yl/(xh*xh+yl*yl),yh/(xh*xh+yh*yh))
        floor_y, floor_sy = vacuum_floor(q(yl)), vacuum_floor(q(sylo))
        # Each term is independently a lower bound for max(V(z), V(Sz)).
        # If interval comparison is undecided, their average is also a safe floor.
        wmin = floor_y if floor_y > floor_sy else floor_sy if floor_sy > floor_y else (floor_y+floor_sy)/2
        assert wmin > 0
        complex_bound = (two_pi*a*q(Y)).exp()*(1+(-two_pi*q(d)).exp())**2+thermal(q(d))
        complex_bound += ((two_pi*a*q(U)).exp()*(1+(-two_pi*q(dp)).exp())**2+thermal(q(dp)))/q(d)
        # Sum of two Chebyshev tails: 8 B (2*2^-m+2*2^-m).
        remainder = 32*(complex_bound/wmin)/(arb(2)**m)
        points_x = [q(x0)+q(hx)*v for v in node]
        points_y = [q(y0)+q(hy)*v for v in node]
        values = [[cvalue(x,y)/wmin for y in points_y] for x in points_x]
        interpolation_l1 = transform(values)
        bound = q(yh).sqrt()*(interpolation_l1+remainder)
        node_max = arb(0)
        for row in values:
            for v in row:
                node_max = node_max.max(v.abs_upper())
        return dict(ix=ix,iy=iy,x=[str(xl),str(xh)],y=[str(yl),str(yh)],
                    ellipse=dict(rho='2',d=str(d),D=str(D),Q=str(Q),d_prime=str(dp),Y=str(Y),inverse_upper=str(U)),
                    vacuum_max_lower_interval=wmin.str(35),
                    complex_C_bound_over_vacuum_floor_interval=(complex_bound/wmin).str(35),
                    normalized_C_node_magnitude_upper_interval=node_max.str(35),
                    normalized_C_interpolant_coefficient_l1_interval=interpolation_l1.str(35),
                    normalized_C_remainder_interval=remainder.str(35),
                    uniform_relative_R_upper_interval=bound.str(35),
                    passes_threshold=bool(bound < arb(args.threshold)))

    start=time.monotonic()
    result=[]
    for iy in range(args.ny):
        for ix in range(args.nx):
            if args.tile is not None and iy*args.nx+ix != args.tile:
                continue
            item=tile_certificate(ix,iy)
            result.append(item)
    global_bound = arb(0)
    for item in result:
        # The saved decimal ball encloses the original computed upper-bound ball.
        global_bound = global_bound.max(arb(item['uniform_relative_R_upper_interval']))
    summary=dict(a='30',kappa='1/5',gap='6',csv_sha256=EXPECTED_SHA256,
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        precision_bits=args.precision,degree=m,tiles_x=args.nx,tiles_y=args.ny,
        patch=dict(x=['0','1/8'],y=['7/8','9/8']),
        normalization='abs(R(z))/max(V_a(z),V_a(-1/z)); reduced vacuum V_a(z)=sqrt(Im z)*exp(2*pi*a*Im z)*abs(1-exp(2*pi*i*z))^2',
        threshold=args.threshold,tile_count=len(result),
        uniform_relative_upper_bound_interval=global_bound.str(35),
        complete_patch=args.tile is None,
        all_tiles_below_threshold=all(v['passes_threshold'] for v in result),
        distinct_parity_rows=len(rows),signed_support_size=sum(2 if j else 1 for e,j,n in rows),
        tile=result)
    name='certificate.json' if args.tile is None else 'probe-'+str(args.tile)+'.json'
    (ROOT/name).write_text(json.dumps(summary,indent=2)+'\n')
    print('tiles',len(result),'uniform relative bound',global_bound.str(20),
          'all passed',summary['all_tiles_below_threshold'],
          'seconds',round(time.monotonic()-start,2),flush=True)
    if args.tile is None:
        assert summary['all_tiles_below_threshold']


if __name__ == '__main__':
    main()
