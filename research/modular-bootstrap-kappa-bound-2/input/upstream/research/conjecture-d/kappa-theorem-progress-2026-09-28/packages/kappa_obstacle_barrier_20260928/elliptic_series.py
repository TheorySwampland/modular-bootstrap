#!/usr/bin/env python3
"""Strict constants for the saturated-Dirichlet model diagnostic.
This is NOT an upper bound for kappa_*. The obstacle theorem separately
 bounds the precisely stated strict harmonic-envelope sufficient system.
Standard library plus the retained outward-interval module only.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,json
from interval_arithmetic import IV,PI,coerce

ORDER=384
MU_LO='0.600309323869297080183909121058638107792559947644174987180376'
MU_HI='0.600309323869297080183909121058638107792559947644174987180377'

def KE(m):
    """Parameter m (not elliptic modulus); exact one-sided series tails."""
    m=coerce(m);pw=coerce(1);k=coerce(1);e_loss=coerce(0)
    for j in range(1,ORDER+1):
        pw=pw*m;a=F(comb(2*j,j)**2,16**j)
        k=k+a*pw;e_loss=e_loss+a*pw/(2*j-1)
    tk=m**(ORDER+1)/(1-m)
    te=tk/(2*ORDER+1)
    K=PI/2*(k+IV(0,tk.hi))
    E=PI/2*(1-e_loss-IV(0,te.hi))
    return K,E,tk,te

