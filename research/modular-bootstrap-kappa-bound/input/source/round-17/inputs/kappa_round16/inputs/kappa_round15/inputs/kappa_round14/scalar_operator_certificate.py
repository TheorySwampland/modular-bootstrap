#!/usr/bin/env python3
"""Rigorous full scalar-operator inverse certificate, with a bounded complement.

Standard library verification. The finite inverse is only a rational witness.
No all-spin inverse or new kappa follows from this scalar-sector certificate.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json, argparse
import rational_intervals as ri
import verify_round14 as base

ROOT=Path(__file__).resolve().parent
BITS=320
DEN=1<<BITS
N=100
DIM=64

def lohi(q):
    if isinstance(q,ri.I):
        return ((q.lo.numerator*DEN)//q.lo.denominator,
                -((-q.hi.numerator*DEN)//q.hi.denominator))
    q=F(q)
    return ((q.numerator*DEN)//q.denominator,-((-q.numerator*DEN)//q.denominator))

def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):
    p=(x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1])
    return min(p)//DEN, -((-max(p))//DEN)
def scale(x,k):
    k=F(k)
    return mul(x,lohi(k))
def absup(x):return max(abs(x[0]),abs(x[1]))
def as_interval(x):return ri.I(F(x[0],DEN),F(x[1],DEN))
def fmt(x):
    return {'lower':str(F(x[0],DEN)),'upper':str(F(x[1],DEN)),
            'lower_decimal_display':format(x[0]/DEN,'.17g'),
            'upper_decimal_display':format(x[1]/DEN,'.17g')}

def build():
    base.WORK_BITS=max(384,BITS+64)
    ri.BITS=max(384,BITS+64)
    pi=16*ri.atan_alternating(F(1,5),100)-4*ri.atan_alternating(F(1,239),32)
    B=F(2)
    X2=base.compact((4*pi*B)*(4*pi*B)); p=ri.I.p(1)
    A=[[(0,0) for j in range(DIM)] for i in range(DIM)]
    for i in range(DIM):A[i][i]=(DEN,DEN)
    A[0][0]=add(A[0][0],lohi(12*B))
    delta=ri.I.p(0)
    for k in range(1,N+1):
        l=2*k;p=base.compact(p*X2)
        z=base.compact(base.zeta_integer(l)/base.zeta_integer(l+1))
        coef=base.compact(((-1)**k)*p*z/F(base.factorial(l)))
        coeff=lohi(coef)
        v=[2*base.monomial_moment(l,i) for i in range(DIM)]
        vi=[lohi(x) for x in v]
        for i in range(min(DIM,l)):
            for j in range(i+1):
                term=mul(coeff,mul(vi[i],vi[j]))
                A[i][j]=add(A[i][j],scale(term,i+1))
                if i!=j:A[j][i]=add(A[j][i],scale(term,j+1))
        # Exactly compute squared norm omitted by Jacobi projection.
        tail2=F(1,l)-sum(((i+1)*v[i]*v[i] for i in range(DIM)),F(0))
        assert tail2>=0
        if tail2:
            av=ri.I.p(max(abs(coef.lo),abs(coef.hi)))
            delta=base.compact(delta+2*av*ri.I.p(F(1,l)).sqrt()*ri.I.p(tail2).sqrt())
    # Remainder is dominated by a rank-one positive product in the weighted p-space.
    rem=base.compact(p*X2*F(2,base.factorial(2*N+2)*(2*N+2)))
    delta=base.compact(delta+rem)
    return A,lohi(delta),lohi(rem)

def verify():
    A,delta,tail=build()
    d=json.loads((ROOT/'inverse_witness.json').read_text())
    assert BITS>=d['bits'] and d['dimension']==DIM and d['B']=='2'
    shift=BITS-d['bits']
    V=[[(int(x)<<shift,int(x)<<shift) for x in row] for row in d['scaled_inverse_entries']]
    # Frobenius bounds after the diagonal Gram similarity transformation.
    k2=(0,0)
    for i in range(DIM):
        for j in range(DIM):k2=add(k2,scale(mul(V[i][j],V[i][j]),F(j+1,i+1)))
    K=lohi(as_interval(k2).sqrt())
    r2=(0,0)
    for i in range(DIM):
        for j in range(DIM):
            val=(0,0)
            for k in range(DIM):val=add(val,mul(V[i][k],A[k][j]))
            if i==j:val=add(val,(-DEN,-DEN))
            a=absup(val)
            r2=add(r2,scale(mul((a,a),(a,a)),F(j+1,i+1)))
    R=lohi(as_interval(r2).sqrt())
    defect=add(R,mul(K,delta))
    assert K[1]>=DEN and 0<=defect[1]<DEN
    bound=lohi(as_interval(K)/(1-as_interval(defect)))
    assert bound[1] < 59400000000*DEN
    result={'status':'passed_full_scalar_space_inverse_upper_bound',
       'domain':'scalar sector only, 0<E<=2, Hilbert weight dE/E',
       'projection_dimension':DIM,'kernel_Taylor_terms':N,'fixed_point_bits':BITS,
       'complement_operator_norm_upper':fmt(delta),'kernel_Taylor_operator_tail':fmt(tail),
       'approx_inverse_norm_Frobenius_bound':fmt(K),'finite_inverse_residual_Frobenius_bound':fmt(R),
       'full_operator_residual_norm_bound':fmt(defect),
       'full_scalar_inverse_norm_upper':fmt(bound),
       'full_scalar_coercivity_lower':fmt(lohi(1/as_interval(bound))),
       'all_spin_bound_claimed':False,'kappa_improved':False}
    return result

def main():
    global BITS,DEN
    ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');ap.add_argument('--bits',type=int,default=320);ap.add_argument('--output',default='scalar_operator_verification.json');args=ap.parse_args()
    BITS=args.bits; DEN=1<<BITS
    res=verify();p=ROOT/args.output;s=json.dumps(res,indent=2)+'\n'
    if args.verify:
        if p.read_text()!=s:raise SystemExit('certificate mismatch')
    else:p.write_text(s)
    print(json.dumps({k:res[k] for k in ['status','complement_operator_norm_upper','full_operator_residual_norm_bound','full_scalar_inverse_norm_upper']},indent=2))
if __name__=='__main__':main()
