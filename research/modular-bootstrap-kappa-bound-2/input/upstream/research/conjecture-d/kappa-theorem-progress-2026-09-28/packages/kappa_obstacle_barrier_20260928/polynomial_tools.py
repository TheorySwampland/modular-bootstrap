"""Outward-interval polynomial operations and whole-interval certificates.
Adapted without mathematical change from the preceding tapered verifier.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb
from interval_arithmetic import IV, coerce, decimal_int
def poly_add(a: list[IV], b: list[IV]) -> list[IV]:
    out=[coerce(0) for _ in range(max(len(a),len(b)))]
    for i,x in enumerate(a): out[i]=out[i]+x
    for i,x in enumerate(b): out[i]=out[i]+x
    return out


def poly_mul(a: list[IV], b: list[IV]) -> list[IV]:
    out=[coerce(0) for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]=out[i+j]+x*y
    return out


def poly_scale(a: list[IV], c: Fraction | IV) -> list[IV]:
    return [x*c for x in a]


def power_to_bernstein(p: list[IV]) -> list[IV]:
    """Convert power coefficients in w to Bernstein coefficients on [-1,1]."""
    N=len(p)-1
    # First w=2t-1, then t^j=sum_{i>=j} C(i,j)/C(N,j) B_i^N(t).
    q=[sum((p[k]*Fraction(comb(k,j)*(-1)**(k-j)*2**j)
            for k in range(j,N+1)),coerce(0)) for j in range(N+1)]
    return [sum((q[j]*Fraction(comb(i,j),comb(N,j))
                 for j in range(i+1)),coerce(0)) for i in range(N+1)]


def bisect_bernstein(b: list[IV]) -> tuple[list[IV],list[IV]]:
    """Exact de Casteljau subdivision, no point-value tests."""
    left=[b[0]];right=[b[-1]];row=b
    for _ in range(len(b)-1):
        row=[(row[i]+row[i+1])/2 for i in range(len(row)-1)]
        left.append(row[0]);right.append(row[-1])
    return left,right[::-1]


def whole_interval_certificate(b: list[IV], max_depth: int=12) -> list[dict]:
    stack=[(b,0,0)];leaves=[]
    while stack:
        coefficients,depth,index=stack.pop()
        lower=min(x.lo for x in coefficients)
        if lower>0:
            left=Fraction(-1)+Fraction(2*index,2**depth)
            right=Fraction(-1)+Fraction(2*(index+1),2**depth)
            leaves.append({'left':str(left),'right':str(right),'depth':depth,
                'dyadic_index':index,'all_coefficients_positive':True,
                'uniform_polynomial_lower_bound':decimal_int(lower),
                'bernstein_coefficients':[x.as_json() for x in coefficients]})
        else:
            if depth>=max_depth:
                raise ArithmeticError(f'Uncertified interval depth={depth}, index={index}')
            l,r=bisect_bernstein(coefficients)
            stack.extend([(r,depth+1,2*index+1),(l,depth+1,2*index)])
    # Explicitly verify that these positive-coefficient intervals cover [-1,1].
    assert leaves and Fraction(leaves[0]['left'])==-1
    for a,b in zip(leaves,leaves[1:]): assert a['right']==b['left']
    assert Fraction(leaves[-1]['right'])==1
    return leaves


