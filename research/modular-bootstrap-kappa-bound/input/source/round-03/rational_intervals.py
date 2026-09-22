#!/usr/bin/env python3
"""Exact rational interval arithmetic, reused from the preceding research round.

These checks verify numerical inequalities, NOT the underlying canonical
kernel, inverse, anchor, or signed-quadrature theorems, and do NOT compute a
spectrum. The analytic premises and improved inequalities are documented in
kappa_analysis.md. Python standard library only.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
from pathlib import Path

BITS = 128
LOG_TERMS = 42

@lru_cache(None)
def log_point(q: Q) -> tuple[Q, Q]:
    """Enclose log(q) by its atanh series after exact power-of-two reduction."""
    if q <= 0:
        raise ValueError("log argument must be positive")
    m = q.numerator.bit_length() - q.denominator.bit_length()
    scale = Q(2**m) if m >= 0 else Q(1, 2**(-m))
    u = q / scale
    while u < 1:
        u *= 2
        m -= 1
    while u >= 2:
        u /= 2
        m += 1
    def series(v: Q) -> tuple[Q, Q]:
        z = (v - 1)/(v + 1)
        z2 = z*z
        term = z
        s = Q(0)
        for n in range(LOG_TERMS):
            s += 2*term/(2*n + 1)
            term *= z2
        tail = 2*term/((2*LOG_TERMS + 1)*(1-z2))
        return s, s + tail
    l, h = series(u)
    l2, h2 = series(Q(2))
    if m >= 0:
        return l + m*l2, h + m*h2
    return l + m*h2, h + m*l2

def sqrt_point(q: Q) -> tuple[Q, Q]:
    if q < 0:
        raise ValueError("negative square root")
    den = 1 << BITS
    n = isqrt((q.numerator*den*den)//q.denominator)
    lo = Q(n, den)
    if lo*lo == q:
        return lo, lo
    return lo, Q(n+1, den)

@dataclass(frozen=True)
class I:
    lo: Q
    hi: Q
    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("invalid interval")
    @staticmethod
    def p(x) -> 'I':
        x = Q(x)
        return I(x, x)
    def __add__(self, other):
        o = other if isinstance(other, I) else I.p(other)
        return I(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + (-other if isinstance(other, I) else -Q(other))
    def __rsub__(self, other):
        return (-self) + other
    def __mul__(self, other):
        o = other if isinstance(other, I) else I.p(other)
        vv = [self.lo*o.lo, self.lo*o.hi, self.hi*o.lo, self.hi*o.hi]
        return I(min(vv), max(vv))
    __rmul__ = __mul__
    def __truediv__(self, other):
        o = other if isinstance(other, I) else I.p(other)
        if o.lo <= 0 <= o.hi:
            raise ZeroDivisionError("interval contains zero")
        return self * I(1/o.hi, 1/o.lo)
    def __rtruediv__(self, other):
        return I.p(other)/self
    def sqrt(self):
        return I(sqrt_point(self.lo)[0], sqrt_point(self.hi)[1])
    def log(self):
        return I(log_point(self.lo)[0], log_point(self.hi)[1])

def sq(x):
    return I.p(x).sqrt()

def lg(x):
    return I.p(x).log()

def atan_alternating(q: Q, n: int) -> I:
    if not 0 <= q < 1:
        raise ValueError("argument outside alternating-series domain")
    s = Q(0)
    power = q
    for j in range(n):
        s += (-1 if j % 2 else 1)*power/(2*j+1)
        power *= q*q
    next_term = (-1 if n % 2 else 1)*power/(2*n+1)
    return I(min(s, s+next_term), max(s, s+next_term))

# Machin's identity, with exact alternating-series remainders.
pi = 16*atan_alternating(Q(1,5), 42) - 4*atan_alternating(Q(1,239), 14)
