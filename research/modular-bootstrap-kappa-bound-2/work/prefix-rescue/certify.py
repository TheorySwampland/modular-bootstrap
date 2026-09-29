"""Exact positive-real continuation on a frozen discovered support."""
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
import csv,json,sys,time
sys.dont_write_bytecode=True
import numpy as np
from scipy.linalg import qr
from flint import arb,arb_mat

OUT=Path(__file__).resolve().parent
OLD=OUT.parent/'prefix-sequence'
sys.path.insert(0,str(OLD))
import sequence as s


def certify(precision=2048,output_dir=OUT,capacity_generation=None,capacity_active=None):
 assert precision>=1536
 start=time.monotonic();prefix,previous,oldtail,_=s.state(3)
 samples=[tuple(x) for x in json.loads((OLD/'stage04-sample.json').read_text())]
 assert samples[:-1]==previous and samples[-1]==('5/64','1')
 extra=samples[-1]
 partial=capacity_generation is not None or capacity_active is not None
 if partial:samples=samples[:-1]
 active=capacity_active or ('rescue-active.csv' if capacity_generation is None else 'capacity-active-generation%d.csv'%capacity_generation)
 stem=active.replace('-active','').removesuffix('.csv')
 with (OUT/active).open() as stream:rows=list(csv.DictReader(stream))
 energy=[Fraction(r['energy']) for r in rows];spin=[int(r['abs_spin']) for r in rows];guess=[Fraction(r['scaled_weight_guess']) for r in rows]
 assert len(set(zip(energy,spin)))==len(energy)
 assert all(e>28 and 0<=j<=e and w>0 for e,j,w in zip(energy,spin,guess))
 aa,rhs,refs=s.build(samples,energy,spin,prefix,precision);n=len(samples)
 floats=np.array([[float(x*s.q(w)) for x,w in zip(row,guess)] for row in aa]);equil=np.maximum(abs(floats).max(axis=1),1e-100)
 _,_,pivot=qr(floats/equil[:,None],mode='economic',pivoting=True);basis=list(map(int,pivot[:n]));fixed=[j for j in range(len(energy)) if j not in basis]
 matrix=arb_mat([[row[j] for j in basis] for row in aa]);target=arb_mat([[b-sum(row[j]*s.q(guess[j]) for j in fixed)] for b,row in zip(rhs,aa)])
 solved=matrix.solve(target,algorithm='precond')
 negative=[dict(index=j,energy=str(energy[j]),abs_spin=spin[j],scaled_weight=s.rep(solved[i,0])) for i,j in enumerate(basis) if not solved[i,0]>0]
 if negative:
  print('CERTIFICATE FAILED',json.dumps(negative,indent=2),flush=True);return False
 u=[s.q(w) for w in guess]
 for i,j in enumerate(basis):u[j]=solved[i,0]
 weight=[x*r.exp() for x,r in zip(u,refs)]
 pi=arb.pi();cap=s.q(2).sqrt()*(s.vacuum(0,2)-s.vacuum(0,Fraction(1,2)))/(1-2*(-18*pi).exp())
 prefix_mass=sum(m*(2 if j else 1)*(-pi*s.q(e)).exp() for e,j,m in prefix)
 tail_mass=sum(w*(-pi*s.q(e)).exp() for e,w in zip(energy,weight));slack=cap-prefix_mass-tail_mass;assert slack>0
 metrics=s.metrics(matrix,solved,[refs[j] for j in basis],[energy[j] for j in basis],cap,slack);assert metrics['radius']>0
 tv=s.thermal_tv(s.spectral_map(*oldtail),s.spectral_map(energy,spin,weight))
 checks=[s.check(p,prefix,energy,spin,weight) for p in samples];assert all(arb(c['residual_interval']).contains(0) for c in checks)
 output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
 with (output_dir/(stem+'-tail.csv')).open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['energy','abs_spin','exact_total_weight_enclosure']);writer.writerows((str(e),j,w.str(100)) for e,j,w in zip(energy,spin,weight))
 result=dict(precision_bits=precision,a='30',gap='6',frozen_cutoff='28',sample_count=n,old_integer_prefix_unchanged=True,tail_parity_columns=len(energy),tail_minimum_energy=str(min(energy)),tail_maximum_energy=str(max(energy)),basis_indices=basis,
  definition='For j outside basis_indices set u_j to the exact rational scaled_weight_guess in the active input CSV. On the basis set u_B=A_B^-1*(b-A_fixed*u_fixed). Physical total parity weights are C_j*u_j. Arb proves strict positivity of every weight.',
  exact_full_sample_equations=True,strict_positive_real_tail=True,thermal_cap=s.rep(cap),thermal_prefix=s.rep(prefix_mass),thermal_tail=s.rep(tail_mass),thermal_slack=s.rep(slack),inherited_thermal_TV=s.rep(tv),inherited_thermal_TV_over_cap=s.rep(tv/cap),
  reserve_crossing_radius=s.rep(metrics['crossing_radius']),reserve_augmented_radius=s.rep(metrics['radius']),reserve_inverse_row_norm_max=s.rep(metrics['inverse_row_norm_max']),maximum_relative_basis_correction=s.rep(s.maximum(abs(solved[i,0]/s.q(guess[j])-1) for i,j in enumerate(basis))),sample=checks,
  hash={**{f:s.digest(OUT/f) for f in ['certify.py',active]},stem+'-tail.csv':s.digest(output_dir/(stem+'-tail.csv')),**{'../prefix-sequence/'+f:s.digest(OLD/f) for f in ['sequence.py','stage03-prefix.csv','stage03-tail.csv','stage03-certificate.json','stage04-sample.json']},'../prefix-numerics/primal.py':s.digest(s.CORE/'primal.py')},elapsed_seconds=time.monotonic()-start,
  scope='Finite positive real tail extension of a frozen integer prefix. No integer full tail, full modular completion, or all-stage conclusion.')
 if partial:
  before=s.check(extra,prefix,*oldtail);after=s.check(extra,prefix,energy,spin,weight)
  theta=1-arb(after['residual_interval'])/arb(before['residual_interval']);assert theta>0
  result.update(new_point_before=before,new_point_after=after,certified_correction_capacity=s.rep(theta))
 (output_dir/(stem+'-certificate.json')).write_text(json.dumps(result,indent=2)+'\n')
 summary={k:result[k] for k in ['sample_count','tail_parity_columns','precision_bits','inherited_thermal_TV_over_cap','reserve_augmented_radius']}
 if partial:summary['certified_correction_capacity']=result['certified_correction_capacity']
 summary['certificate']=str(output_dir/(stem+'-certificate.json'));summary['verifier_sha256']=s.digest(OUT/'certify.py')
 print(json.dumps(summary,indent=2),flush=True)
 return True


if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--precision',type=int,default=2048);parser.add_argument('--output-dir',type=Path,default=OUT)
 parser.add_argument('--capacity-generation',type=int)
 parser.add_argument('--capacity-active')
 args=parser.parse_args();certify(args.precision,args.output_dir,args.capacity_generation,args.capacity_active)
