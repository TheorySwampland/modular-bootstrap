"""Finite constant certificate for the original a=8 exterior moment reserve."""
import hashlib
import json
from pathlib import Path
from flint import arb, ctx
ctx.prec = 256
root = Path(__file__).resolve().parent
inverse_path = root / 'neutral-seed-inverse-a8.json'
inverse = json.loads(inverse_path.read_text())
assert inverse['status'] == 'PASS'
assert inverse['source_application']['status'] == 'EXACT_INTERIOR_AND_ANNULUS_PASS'
V = arb('2946329000000000000')
assert arb(inverse['source_application']['corrected_source_tv_upper']) < V
pi = arb.pi()
a, C = arb(8), arb(72)/25
b, c = 2*pi*a.sqrt(), 2*pi*(a-2).sqrt()
d, s = b-c, b+c
small_ratio = (b/20).exp()
large_ratio = 2*c / ((c-b/2)*arb(1).exp()*(1-(-c/5).exp()))
assert small_ratio < 3 and large_ratio < 3
c0 = 4*pi*pi*(1-(-d*arb(12).sqrt()).exp())*(1-(-s*arb(12).sqrt()).exp())
seed_error = 36*pi*(2*C).sqrt()*V*arb(7).sqrt()*(-8*pi*arb(6).sqrt()).exp()
vacuum_error = 48*(arb(2).zeta()-1)*b*b*6*(-4*pi*arb(6).sqrt()).exp()
epsilon = seed_error + vacuum_error
k, gauss_nodes = 80, 41
margin = c0/(2*gauss_nodes**2*(gauss_nodes+1)**2)-epsilon
reserve = margin*(8*pi*arb(6).sqrt()).exp()/(8*k**4*arb(6).sqrt())
assert margin > arb('0.00000276') and reserve > arb('1e12')
EC = C+25/(4*C)
xmin = EC-5
canonical_ratio = (1-(-d*xmin.sqrt()).exp())**2*(1-(-s*xmin.sqrt()).exp())**2/2
A0 = 2*b*C.sqrt()
old_seed_error = 36*pi*(2*C).sqrt()*V*EC.sqrt()*(-A0).exp()
old_vacuum_error = 4*(arb(2).zeta()-1)*A0*A0*(-A0/2).exp()
old_margin = canonical_ratio-old_seed_error-old_vacuum_error
assert old_margin > arb('0.085')
record = dict(status='INITIAL_FIXED_DEGREE_MOMENT_PASS', bits=ctx.prec, degree=k, gauss_nodes=gauss_nodes,
              corrected_source_tv_used=V.str(25), small_ratio_upper=small_ratio.str(25),
              large_ratio_upper=large_ratio.str(25), canonical_u2_coefficient=c0.str(25),
              seed_error_coefficient=seed_error.str(25), vacuum_error_coefficient=vacuum_error.str(25),
              combined_error_coefficient=epsilon.str(25), degree80_margin=margin.str(25),
              first_edge_cell_reserve_lower=reserve.str(25), old_row_canonical_ratio=canonical_ratio.str(25),
              old_row_complete_relative_error=(old_seed_error+old_vacuum_error).str(25),
              old_row_positive_ratio_lower=old_margin.str(25),
              inverse_sha256=hashlib.sha256(inverse_path.read_bytes()).hexdigest(),
              limitation='Original corrected continuum only; no cumulative modular repair budget certified.')
Path(__file__).with_suffix('.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=2))
