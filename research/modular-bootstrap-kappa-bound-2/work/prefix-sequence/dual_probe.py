"""Certify whether the phase-I candidate functional fails on allowed atoms.

A positive generator refutes this candidate separator, not prefix feasibility.
The tested functional has explicitly saved rational row coefficients.
"""
import csv,json,sys
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode=True
from flint import arb,ctx
import sequence as s


def probe(output_dir=s.OUT):
 output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
 ctx.prec=768
 diagnostic=json.loads((s.OUT/'stage04-diagnostic.json').read_text())
 phase=diagnostic['trials'][-1];assert phase['kind']=='phase-I' and phase['cap_dual']==[-0.0]
 coefficients=[Fraction(arb(v).mid().str(50,radius=False,more=True)) for v in phase['original_normalized_row_dual_enclosures']]
 with (output_dir/'stage04-dual.csv').open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['sample_index','exact_normalized_row_coefficient']);writer.writerows(enumerate(map(str,coefficients)))
 prefix,_,_,_=s.state(3);samples=[tuple(p) for p in json.loads((s.OUT/'stage04-sample.json').read_text())]
 pairs=[(Fraction(e,8),j) for e in range(225,321) for j in range(min(e//8,23)+1)]
 energy=[p[0] for p in pairs];spin=[p[1] for p in pairs]
 matrix,rhs,_=s.build(samples,energy,spin,prefix,768);coeff=[s.q(c) for c in coefficients]
 source=sum(a*b for a,b in zip(coeff,rhs));assert source>0
 values=[sum(coeff[i]*matrix[i][j] for i in range(len(samples))) for j in range(len(pairs))]
 positive=[j for j,x in enumerate(values) if x>0]
 assert positive
 old=[j for j in positive if (energy[j]*4).denominator==1]
 new=[j for j in positive if (energy[j]*4).denominator!=1]
 best=max(positive,key=lambda j:float(values[j].lower()))
 records=[]
 for group,name in [(old,'quarter-grid'),(new,'off-quarter-grid')]:
  if group:
   j=max(group,key=lambda j:float(values[j].lower()))
   records.append(dict(kind=name,energy=str(energy[j]),abs_spin=spin[j],cardy_scaled_generator=s.rep(values[j])))
 result=dict(precision_bits=ctx.prec,source_functional=s.rep(source),probe_atom_count=len(pairs),strictly_positive_count=len(positive),positive_quarter_grid_count=len(old),positive_off_grid_count=len(new),representative=records,
  conclusion='This exact rational candidate functional has a positive source but also certified positive generators in the permitted strict tail. It is not a separating functional for the continuum; positive quarter-grid generators also invalidate it for the exact finite grid.',
  scope='Failure of this candidate dual only. No positive primal extension and no continuum exclusion are inferred.',
  hash={**{f:s.digest(s.OUT/f) for f in ['dual_probe.py','sequence.py','stage04-diagnostic.json','stage04-sample.json','stage03-prefix.csv','stage03-tail.csv','stage03-certificate.json']},'stage04-dual.csv':s.digest(output_dir/'stage04-dual.csv'),'primal.py':s.digest(s.CORE/'primal.py')})
 (output_dir/'stage04-dual-probe.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--output-dir',type=Path,default=s.OUT)
 args=parser.parse_args();probe(args.output_dir)
