"""Audit the first uncertified support without claiming continuum infeasibility."""
import csv,json,sys
from argparse import ArgumentParser
from pathlib import Path
sys.dont_write_bytecode=True
from flint import arb,arb_mat
import sequence as s


def audit(precision=2048,output_dir=s.OUT):
 k=4;label=s.tag(k);prefix,_,_,_=s.state(k-1)
 samples=[tuple(p) for p in json.loads((s.OUT/(label+'-sample.json')).read_text())]
 energy,spin=s.read_support(s.OUT/(label+'-active.csv'))
 assert precision>=1536
 matrix,rhs,_=s.build(samples,energy,spin,prefix,precision)
 A=arb_mat(matrix);u=A.solve(arb_mat([[v] for v in rhs]),algorithm='precond')
 with (s.OUT/(label+'-active.csv')).open() as stream:rows=list(csv.DictReader(stream))
 negative=[];uncertain=[]
 for i in range(len(energy)):
  rec=dict(index=i,energy=str(energy[i]),abs_spin=spin[i],exact_scaled_weight=s.rep(u[i,0]),lp_weight=rows[i]['discovery_scaled_weight'])
  if u[i,0]<0:negative.append(rec)
  elif not u[i,0]>0:uncertain.append(rec)
 result=dict(stage=4,precision_bits=precision,sample_count=len(samples),tail_cutoff=28,positive_count=sum(u[i,0]>0 for i in range(len(energy))),negative_count=len(negative),uncertain_count=len(uncertain),negative=negative,uncertain=uncertain,
  conclusion='The saved square support has a unique exact real solution with the listed signs. A strictly negative coefficient excludes positive feasibility on this support only. The floating-point LP result is not a certified feasible stage; no continuum exclusion follows.',
  hash={**{f:s.digest(s.OUT/f) for f in ['failure.py','sequence.py',label+'-active.csv',label+'-sample.json','stage03-prefix.csv','stage03-tail.csv','stage03-certificate.json']},'primal.py':s.digest(s.CORE/'primal.py')})
 output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
 (output_dir/'stage04-support-audit.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=2),flush=True)

if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--precision',type=int,default=2048);parser.add_argument('--output-dir',type=Path,default=s.OUT)
 args=parser.parse_args();audit(args.precision,args.output_dir)
