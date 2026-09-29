#!/usr/bin/env python3
"""Exact outward-interval checks for the Legendre-compensated gap opening.

Standard library only. All decisions use integer fixed-point interval arithmetic;
no float, finite energy/spin grid, or spectrum evaluation is used. The uniform
analytic proofs and the inherited operator assumptions are in report.md.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
import argparse
import json
from pathlib import Path

DIGITS = 80
SCALE = 10 ** DIGITS

def ceildiv(a: int, b: int) -> int:
    if b < 0:
        a, b = -a, -b
    return -((-a) // b)

@dataclass(frozen=True)
class IV:
    lo: int
    hi: int

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    @staticmethod
    def rational(x=0, den=1) -> 'IV':
        f = Fraction(x, den) if isinstance(x, int) else Fraction(x)
        return IV(f.numerator*SCALE//f.denominator,
                  ceildiv(f.numerator*SCALE, f.denominator))

    def __add__(self, other):
        b = coerce(other)
        return IV(self.lo+b.lo, self.hi+b.hi)
    __radd__ = __add__
    def __neg__(self):
        return IV(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + (-coerce(other))
    def __rsub__(self, other):
        return coerce(other) + (-self)
    def __mul__(self, other):
        b = coerce(other)
        vals = [self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi]
        return IV(min(vals)//SCALE, ceildiv(max(vals), SCALE))
    __rmul__ = __mul__
    def __truediv__(self, other):
        b = coerce(other)
        if b.lo <= 0 <= b.hi:
            raise ZeroDivisionError("interval denominator contains zero")
        pairs = [(x*SCALE,y) for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return IV(min(n//d for n,d in pairs), max(ceildiv(n,d) for n,d in pairs))
    def __rtruediv__(self, other):
        return coerce(other) / self
    def __pow__(self, n: int):
        if n < 0:
            return 1/(self**(-n))
        result, base = coerce(1), self
        while n:
            if n & 1:
                result = result*base
            base = base*base
            n >>= 1
        return result
    def sqrt(self):
        if self.lo < 0:
            raise ValueError("negative square root")
        l = isqrt(self.lo*SCALE)
        h = isqrt(self.hi*SCALE)
        return IV(l, h if h*h == self.hi*SCALE else h+1)
    def as_json(self):
        return {"lower": decimal_int(self.lo), "upper": decimal_int(self.hi)}

def coerce(x) -> IV:
    return x if isinstance(x, IV) else IV.rational(x)

def decimal_int(n: int) -> str:
    sign = '-' if n < 0 else ''
    whole, frac = divmod(abs(n), SCALE)
    return f'{sign}{whole}.{frac:0{DIGITS}d}'

def atanh_twice(t: IV, terms=120) -> IV:
    """0 <= t <= 1/3: 2 atanh(t), with the positive geometric tail."""
    if t.lo < 0 or t.hi > ceildiv(SCALE, 3):
        raise ValueError("atanh argument out of range")
    t2, power, summ = t*t, t, coerce(0)
    for n in range(terms):
        summ = summ + power / (2*n+1)
        power = power*t2
    tail = 2*power / ((2*terms+1)*(1-t2))
    return 2*summ + IV(0, tail.hi)

LOG2 = atanh_twice(IV.rational(1,3))

def log_endpoint(x: int) -> IV:
    if x <= 0:
        raise ValueError("log requires positive argument")
    n, d, m = x, SCALE, 0
    while n < d:
        n *= 2
        m -= 1
    while n >= 2*d:
        d *= 2
        m += 1
    t = IV.rational(n-d, n+d)
    return atanh_twice(t) + m*LOG2

def log_iv(x: IV) -> IV:
    return IV(log_endpoint(x.lo).lo, log_endpoint(x.hi).hi)

def acosh_iv(x: IV) -> IV:
    if x.lo < SCALE:
        raise ValueError("acosh requires x >= 1")
    return log_iv(x + (x*x-1).sqrt())

def atan_recip(d: int, terms=90) -> IV:
    z = coerce(0)
    for n in range(terms):
        z = z + IV.rational((-1)**n, (2*n+1)*d**(2*n+1))
    tail = IV.rational(1, (2*terms+1)*d**(2*terms+1))
    return z + (IV(0,tail.hi) if terms%2==0 else IV(-tail.hi,0))

PI = 16*atan_recip(5)-4*atan_recip(239)

