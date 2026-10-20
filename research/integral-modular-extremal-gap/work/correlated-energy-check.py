"""Finite certificates for correlated-energy.md; no inverse discretization."""
from fractions import Fraction as F
from math import acosh, factorial, log, pi, sqrt

def cosh_bound(x, n=12):
    lower = sum(x**(2*k)/factorial(2*k) for k in range(n))
    first = x**(2*n)/factorial(2*n)
    ratio = x*x/F((2*n+1)*(2*n+2))
    return lower, lower+first/(1-ratio)

def exp_upper(x, n=20):
    lower = sum(x**k/factorial(k) for k in range(n))
    return lower+x**n/factorial(n)/(1-x/F(n+1))

k,b,s,z=F(3,20),F(9,25),F(1,4),F(7,20)
p_lo,p_hi=F(38729,100000),F(38730,100000)
z_lo,z_hi=F(59160,100000),F(59161,100000)
assert p_lo*p_lo<k<p_hi*p_hi and z_lo*z_lo<z<z_hi*z_hi
c_lo,c_hi=(F(1,2)+z_lo)/2,(F(1,2)+z_hi)/2
d_lo,d_hi=(z_lo-F(1,2))/2,(z_hi-F(1,2))/2
y_lo,y_hi=(c_lo-p_hi)/d_hi,(c_hi-p_lo)/d_lo
assert cosh_bound(F(191,100))[1]<y_lo
assert cosh_bound(F(957,500))[0]>y_hi
assert exp_upper(F(693,500))<4
assert 4*F(22,7)*(F(1,2)-p_lo)/F(191,100)<F(3,4)
pr_lo,pr_hi=F(1,2)-F(9,8)*d_hi,F(1,2)-F(9,8)*d_lo
ae_hi=F(17,8)*d_hi
ur_lo,ur_hi=b-pr_hi*pr_hi,b-pr_lo*pr_lo
assert pr_lo>ae_hi and 4*ae_hi*pr_hi<b
assert ae_hi*b<pr_lo*ur_lo
assert b-k>F(2291,5000)**2
assert ur_hi<F(3987,10000)**2
eta_lower=4*F(157,50)*F(3,5)*(F(2291,5000)-F(3987,10000))-F(3,4)*(F(957,500)-F(693,500))
assert eta_lower==F(6549,125000)>0
assert p_lo+F(3,5)*F(458,1000)>F(3,5)
print(f'Exact projection deficit > {eta_lower}; ellipse cubic and rate separation pass.')
c,d=(sqrt(s)+sqrt(z))/2,(sqrt(z)-sqrt(s))/2
p=sqrt(k);g=acosh((c-p)/d);ls=4*pi*(sqrt(s)-p)/g
mr=sqrt(b-(c-17*d/8)**2)
eta=4*pi*sqrt(b)*(sqrt(b-k)-mr)-ls*(g-log(4))
rate=4*pi*(p+sqrt(b*(b-k)))
source=rate-4*pi*b
capacity=4*pi*(sqrt(b*(1+b))-b)
print({'deficit':eta,'source_overlap':source,'inverse_root_lower':rate,'cap':4*pi*sqrt(b),'box_capacity':capacity,'box_surplus':capacity-source})
