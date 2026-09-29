"""Bounded experiment with a reusable integer-prefix / real-tail policy.

At each stage add the worst unfitted point of a prescribed dyadic pool, solve
all rows over a growing rational grid, and freeze one more energy unit using a
fresh positive reserve. Discovery is finite; only Arb-verified stages count.
"""
from argparse import ArgumentParser
from collections import defaultdict
import csv
from fractions import Fraction
import json
from pathlib import Path
import sys
import time
sys.dont_write_bytecode=True

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from flint import arb,arb_mat,ctx

OUT=Path(__file__).resolve().parent
OLD=OUT.parent/'prefix-continuation'
CORE=OUT.parent/'prefix-numerics'
sys.path.insert(0,str(CORE))
from primal import build,check,digest,maximum,q,vacuum
INITIAL_HASH={
 'frozen25-prefix.csv':'af10935ae4f9df0878b0a9284d048e0eced2e01211018ee35ad3cc3f981f6748',
 'frozen25-tail.csv':'464826d62d466b4387355bb3d60c16fef5ed8766b62bdbdbb464aec4be5419cf',
 'stage147-sample.json':'7ff46e0e18f468f4f238fe246dfa183a49965de8746043d31d558c4f8d7e4859',
 'frozen25-certificate.json':'9368e9bf7bb4b6a8026def32150a19f7adbce3c257aaff6270caece465568f12'}


def tag(k):return 'stage%02d'%k

def read_prefix(path):
 with path.open() as stream:return [(Fraction(r['energy']),int(r['abs_spin']),int(r['integer_multiplicity_each_sign'])) for r in csv.DictReader(stream)]

def read_support(path):
 with path.open() as stream:rows=list(csv.DictReader(stream))
 return [Fraction(r['energy']) for r in rows],[int(r['abs_spin']) for r in rows]

def read_tail(path):
 with path.open() as stream:rows=list(csv.DictReader(stream))
 return [Fraction(r['energy']) for r in rows],[int(r['abs_spin']) for r in rows],[arb(r['exact_total_weight_enclosure']) for r in rows]

def minimum(values):
 ans=values[0]
 for x in values[1:]:ans=ans.min(x)
 return ans

def rep(x):return x.str(45)

def state(k):
 ctx.prec=2048
 for f,h in INITIAL_HASH.items():assert digest(OLD/f)==h
 initial=read_prefix(OLD/'frozen25-prefix.csv')
 if k==0:
  prefix=initial;samples=[tuple(p) for p in json.loads((OLD/'stage147-sample.json').read_text())]
  tail=read_tail(OLD/'frozen25-tail.csv');binding=INITIAL_HASH
 else:
  label=tag(k);cert=json.loads((OUT/(label+'-certificate.json')).read_text())
  for f,h in cert['hash'].items():
   path=(CORE/f if f=='primal.py' else OUT/f)
   assert digest(path)==h,(f,h)
  prefix=read_prefix(OUT/(label+'-prefix.csv'))
  samples=[tuple(p) for p in json.loads((OUT/(label+'-sample.json')).read_text())]
  tail=read_tail(OUT/(label+'-tail.csv'));binding=cert['hash']
 assert prefix[:len(initial)]==initial
 assert len(set((e,j) for e,j,m in prefix))==len(prefix)
 assert all(j>=0 and e>=max(6,abs(j)) and m>0 and e<=25+k for e,j,m in prefix)
 assert all(e>25+k and j>=0 and e>=abs(j) for e,j in zip(tail[0],tail[1]))
 assert all(w>0 for w in tail[2])
 return prefix,samples,tail,binding


def pool(k):
 level=4+(k-1)//8;den=2**level
 return [(str(Fraction(i,8*den)),str(Fraction(7,8)+Fraction(j,4*den))) for j in range(1,den) for i in range(1,den)],level


def choose(k,prefix,samples,tail):
 ctx.prec=512;points,level=pool(k);available=[p for p in points if p not in samples]
 assert available
 values=[check(p,prefix,*tail) for p in available]
 best=max(values,key=lambda c:c['relative_absolute_log10_upper'])
 assert not arb(best['residual_interval']).contains(0)
 point=(best['x'],best['y']);x,y=map(Fraction,point);sy=y/(x*x+y*y)
 normalized=arb(best['residual_interval'])*(-60*arb.pi()/q(min(y,sy))).exp()
 return point,dict(pool_level=level,pool_size=len(points),unfitted_pool_size=len(available),worst=best,normalized_inherited_residual=rep(normalized))


def grid(H):
 qmax=max(40,H+8);imax=max(100,H+80);emax=max(400,H+320)
 energy=np.r_[np.arange(6.,qmax+.001,.25),np.arange(qmax+1.,imax+.001),np.arange(2*(imax//2+1),emax+.001,2)]
 pairs=np.array([(e,j) for e in energy if e>H for j in range(min(int(e),max(70,H+45))+1)])
 return pairs[:,0],pairs[:,1].astype(int)


def write_support(path,energy,spin,scaled=None):
 with path.open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['energy','abs_spin']+(['discovery_scaled_weight'] if scaled is not None else []))
  writer.writerows((str(Fraction(str(e))),int(j),*([scaled[i]] if scaled is not None else [])) for i,(e,j) in enumerate(zip(energy,spin)))


def metrics(matrix,u,refs,energy,cap,slack):
 n=len(energy);inverse=matrix.solve(arb_mat([[int(i==j) for j in range(n)] for i in range(n)]),algorithm='precond')
 norms=[sum(inverse[i,j].abs_upper() for j in range(n)) for i in range(n)]
 crossing=minimum([u[i,0]/norms[i] for i in range(n)])/2
 t=[refs[i].exp()*(-arb.pi()*q(energy[i])).exp()/cap for i in range(n)]
 bottom=[sum(t[i]*inverse[i,j] for i in range(n)) for j in range(n)]
 thermal=(slack/cap)/(1+sum(v.abs_upper() for v in bottom))/2
 return dict(crossing_radius=crossing,cap_radius=thermal,radius=crossing.min(thermal),inverse_row_norm_max=maximum(norms))


def spectral_map(energy,spin,weight):
 out={}
 for e,j,w in zip(energy,spin,weight):out[(e,j)]=out.get((e,j),arb(0))+w
 return out


def thermal_tv(one,two):
 return sum(abs(one.get(p,arb(0))-two.get(p,arb(0)))*(-arb.pi()*q(p[0])).exp() for p in set(one)|set(two))


def certify(k,precision=2048,output_dir=OUT):
 start=time.monotonic();label=tag(k);H=24+k;Hnew=H+1
 prefix,previous_samples,oldtail,oldbinding=state(k-1)
 samples=[tuple(p) for p in json.loads((OUT/(label+'-sample.json')).read_text())]
 selection=json.loads((OUT/(label+'-selection.json')).read_text())
 assert samples[:-1]==previous_samples and samples[-1] not in previous_samples and len(samples)==147+k
 assert (selection['worst']['x'],selection['worst']['y'])==samples[-1]
 fresh_previous=check(samples[-1],prefix,*oldtail)
 assert arb(selection['worst']['residual_interval']).contains(arb(fresh_previous['residual_interval']))
 selected_x,selected_y=map(Fraction,samples[-1]);selected_sy=selected_y/(selected_x*selected_x+selected_y*selected_y)
 fresh_normalized=arb(fresh_previous['residual_interval'])*(-60*arb.pi()/q(min(selected_y,selected_sy))).exp()
 assert arb(selection['normalized_inherited_residual']).contains(fresh_normalized)
 energy,spin=read_support(OUT/(label+'-active.csv'))
 re,rs=read_support(OUT/(label+'-reserve.csv'));n=len(samples)
 assert len(energy)==len(re)==n and len(set(zip(energy,spin)))==n and len(set(zip(re,rs)))==n
 assert all(e>H and j>=0 and e>=abs(j) for e,j in zip(energy,spin))
 assert all(e>Hnew and j>=0 and e>=abs(j) for e,j in zip(re,rs))
 assert precision>=1536
 aa,rhs,refs=build(samples,energy,spin,prefix,precision);bb,_,rrefs=build(samples,re,rs,prefix,precision)
 A,B=arb_mat(aa),arb_mat(bb);u0=A.solve(arb_mat([[v] for v in rhs]),algorithm='precond')
 assert all(u0[i,0]>0 for i in range(n))
 unit=A.solve(B*arb_mat([[1] for _ in range(n)]),algorithm='precond')
 influence=maximum((unit[i,0]/u0[i,0]).abs_upper() for i in range(n))
 # Largest decimal power <=1e-4 keeping every old coefficient's relative
 # insertion change below one percent; the final decision is interval checked.
 exponent=max(4,int(np.ceil(np.log10(max(float(influence.abs_upper())*100,1.)))))
 epsilon=Fraction(1,10**exponent)
 while not q(epsilon)*influence<q('1/100'):exponent+=1;epsilon=Fraction(1,10**exponent)
 while exponent>4 and q(epsilon*10)*influence<q('1/100'):exponent-=1;epsilon*=10
 u=u0-q(epsilon)*unit;assert all(u[i,0]>0 for i in range(n))
 cref=[r.exp() for r in refs];rcref=[r.exp() for r in rrefs]
 low=[i for i,e in enumerate(energy) if e<=Hnew];high=[i for i,e in enumerate(energy) if e>Hnew]
 frozen=list(prefix);discarded=[];round_rhs=[arb(0) for _ in range(n)]
 for j in low:
  count=2 if spin[j] else 1;per_sign=u[j,0]*cref[j]/count;floor=per_sign.floor().unique_fmpz()
  assert floor is not None and floor>0
  integer=int(floor);fraction=per_sign-integer;assert fraction>0 and fraction<1
  frozen.append((energy[j],spin[j],integer));delta=fraction*count/cref[j];discarded.append((j,fraction*count))
  for i in range(n):round_rhs[i]+=aa[i][j]*delta
 change=B.solve(arb_mat([[x] for x in round_rhs]),algorithm='precond')
 v=arb_mat([[q(epsilon)+change[i,0]] for i in range(n)])
 assert all(v[i,0]>0 for i in range(n))
 prepared=spectral_map(energy,spin,[u[i,0]*cref[i] for i in range(n)])
 for e,j,c in zip(re,rs,rcref):prepared[(e,j)]=prepared.get((e,j),arb(0))+q(epsilon)*c
 final=spectral_map([energy[i] for i in high],[spin[i] for i in high],[u[i,0]*cref[i] for i in high])
 for i,(e,j) in enumerate(zip(re,rs)):final[(e,j)]=final.get((e,j),arb(0))+v[i,0]*rcref[i]
 pairs=sorted(final);fe=[p[0] for p in pairs];fj=[p[1] for p in pairs];fw=[final[p] for p in pairs]
 assert [r for r in frozen if r[0]<=H]==prefix
 assert len(set((e,j) for e,j,m in frozen))==len(frozen)
 assert all(e>Hnew and j>=0 and e>=abs(j) and w>0 for e,j,w in zip(fe,fj,fw))
 raw=spectral_map(energy,spin,[u0[i,0]*cref[i] for i in range(n)])
 final_with_layer=dict(final)
 for e,j,m in frozen[len(prefix):]:final_with_layer[(e,j)]=final_with_layer.get((e,j),arb(0))+m*(2 if j else 1)
 pi=arb.pi();cap=q(2).sqrt()*(vacuum(0,2)-vacuum(0,Fraction(1,2)))/(1-2*(-18*pi).exp())
 prefix_thermal=sum(m*(2 if j else 1)*(-pi*q(e)).exp() for e,j,m in frozen)
 tail_thermal=sum(w*(-pi*q(e)).exp() for e,w in zip(fe,fw));slack=cap-prefix_thermal-tail_thermal;assert slack>0
 old_prefix_thermal=sum(m*(2 if j else 1)*(-pi*q(e)).exp() for e,j,m in prefix)
 rawslack=cap-old_prefix_thermal-sum(w*(-pi*q(p[0])).exp() for p,w in raw.items());assert rawslack>0
 am=metrics(A,u0,refs,energy,cap,rawslack);bm=metrics(B,v,rrefs,re,cap,slack)
 assert am['radius']>0 and bm['radius']>0
 inherited=abs(fresh_normalized)
 nx,ny=map(Fraction,samples[-1]);nsy=ny/(nx*nx+ny*ny)
 physical_inherited=abs(arb(fresh_previous['residual_interval']))
 necessary_tv=physical_inherited.lower()*(2*pi*q(min(ny,nsy)-Fraction(1,2))*H).exp()/(q(ny).sqrt()+q(nsy).sqrt())
 assert necessary_tv>0
 inherited_tv=thermal_tv(raw,spectral_map(*oldtail))
 insertion_tv=thermal_tv(prepared,raw)
 rounding_tv=thermal_tv(final_with_layer,prepared)
 budget=maximum(x.abs_upper() for x in round_rhs)
 thermal_removed=sum(w*(-pi*q(energy[i])).exp() for i,w in discarded)
 augmented_budget=budget.max(thermal_removed/cap);assert augmented_budget<bm['radius']
 checks=[check(p,frozen,fe,fj,fw) for p in samples]
 assert all(arb(c['residual_interval']).contains(0) for c in checks)
 output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
 with (output_dir/(label+'-prefix.csv')).open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['energy','abs_spin','integer_multiplicity_each_sign']);writer.writerows(frozen)
 with (output_dir/(label+'-tail.csv')).open('w',newline='') as stream:
  writer=csv.writer(stream);writer.writerow(['energy','abs_spin','exact_total_weight_enclosure']);writer.writerows((str(e),j,w.str(100)) for e,j,w in zip(fe,fj,fw))
 result=dict(stage=k,a='30',gap='6',old_cutoff=H,new_cutoff=Hnew,sample_count=n,new_observation=samples[-1],precision_bits=precision,
  old_prefix_rows=len(prefix),new_integer_rows=len(low),prefix_rows=len(frozen),tail_parity_columns=len(fe),tail_minimum_energy=str(min(fe)),tail_maximum_energy=str(max(fe)),tail_maximum_abs_spin=max(fj),
  exact_full_sample_equations=True,strict_positive_real_tail=True,old_integer_prefix_unchanged=True,
  epsilon=str(epsilon),reserve_insertion_relative_change=rep(q(epsilon)*influence),minimum_raw_scaled_weight=rep(minimum([u0[i,0] for i in range(n)])),
  raw_crossing_radius=rep(am['crossing_radius']),raw_augmented_radius=rep(am['radius']),raw_inverse_row_norm_max=rep(am['inverse_row_norm_max']),
  reserve_crossing_radius=rep(bm['crossing_radius']),reserve_augmented_radius=rep(bm['radius']),reserve_inverse_row_norm_max=rep(bm['inverse_row_norm_max']),
  normalized_inherited_residual=selection['normalized_inherited_residual'],inherited_over_raw_crossing_radius=rep(inherited/am['crossing_radius']),inherited_over_fresh_reserve_radius=rep(inherited/bm['radius']),
  necessary_inherited_thermal_TV_lower=rep(necessary_tv),necessary_inherited_TV_over_cap_lower=rep(necessary_tv/cap),inherited_tail_thermal_TV=rep(inherited_tv),inherited_tail_thermal_TV_over_cap=rep(inherited_tv/cap),
  reserve_insertion_thermal_TV_over_cap=rep(insertion_tv/cap),rounding_thermal_TV_over_cap=rep(rounding_tv/cap),
  normalized_rounding_error=rep(augmented_budget),rounding_over_fresh_reserve_radius=rep(augmented_budget/bm['radius']),reserve_relative_rounding_correction=rep(maximum((change[i,0]/q(epsilon)).abs_upper() for i in range(n))),
  thermal_cap=rep(cap),thermal_prefix=rep(prefix_thermal),thermal_tail=rep(tail_thermal),thermal_slack=rep(slack),total_real_tail_mass=rep(sum(fw)),
  fitted_residual_enclosure_max=rep(maximum(arb(c['residual_interval']).abs_upper() for c in checks)),sample=checks,
  exact_definition='u0=A^-1*b; insert epsilon on all reserve columns and set u=u0-epsilon*A^-1*B*1. Floor each new-layer per-sign weight, then set reserve v=epsilon*1+B^-1*removed_crossing. All saved tail balls enclose this analytic solution.',
  source_initial_hash=INITIAL_HASH,previous_stage=k-1,previous_prefix_sha256=digest(OLD/'frozen25-prefix.csv' if k==1 else OUT/(tag(k-1)+'-prefix.csv')),previous_tail_sha256=digest(OLD/'frozen25-tail.csv' if k==1 else OUT/(tag(k-1)+'-tail.csv')),previous_certificate_sha256=digest(OLD/'frozen25-certificate.json' if k==1 else OUT/(tag(k-1)+'-certificate.json')),elapsed_seconds=time.monotonic()-start,
  hash={**{f:digest(OUT/f) for f in ['sequence.py',label+'-active.csv',label+'-reserve.csv',label+'-sample.json',label+'-selection.json']},'primal.py':digest(CORE/'primal.py'),**{f:digest(output_dir/f) for f in [label+'-prefix.csv',label+'-tail.csv']}},
  scope='A finite certified stage of the specified numerical policy; no continuum exclusion or all-stage existence claim.')
 (output_dir/(label+'-certificate.json')).write_text(json.dumps(result,indent=2)+'\n')
 print('CERTIFIED',label,'cutoff',Hnew,'rows',n,'new integers',len(low),'epsilon',epsilon,'reserve radius',rep(bm['radius']),'inherited TV/M',rep(inherited_tv/cap),flush=True)
 return result


def discover(k):
 start=time.monotonic();label=tag(k);H=24+k
 prefix,samples,tail,_=state(k-1);point,selection=choose(k,prefix,samples,tail);samples=samples+[point]
 (OUT/(label+'-selection.json')).write_text(json.dumps(selection,indent=2)+'\n')
 (OUT/(label+'-sample.json')).write_text(json.dumps(samples,indent=2)+'\n')
 print('DISCOVER',label,'cutoff',H,'new point',point,'old relative log10',selection['worst']['relative_absolute_log10_upper'],flush=True)
 energy,spin=grid(H);matrix,rhs,_=build(samples,energy,spin,prefix,640);n=len(samples)
 floats=np.array([[float(v) for v in row] for row in matrix]);target=np.array([float(x) for x in rhs]);equil=np.maximum(abs(target),1e-4)
 _,_,pivots=qr(floats/equil[:,None],mode='economic',pivoting=True);pivots=pivots[:n]
 basis=arb_mat([[row[j] for j in pivots] for row in matrix]);transformed=basis.solve(arb_mat([row+[b] for row,b in zip(matrix,rhs)]),algorithm='precond')
 eq=np.array([[float(transformed[i,j]) for j in range(len(energy))] for i in range(n)]);target=np.array([float(transformed[i,len(energy)]) for i in range(n)])
 fit=linprog(np.ones(len(energy)),A_eq=eq,b_eq=target,bounds=(0,None),method='highs-ds',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9,'time_limit':60})
 result=dict(stage=k,cutoff=H,sample_count=n,column_count=len(energy),success=bool(fit.success),status=int(fit.status),message=fit.message,precondition_coefficient_max=float(abs(eq).max()),elapsed_seconds=time.monotonic()-start)
 print('LP',label,result,flush=True)
 if fit.success:
  active=fit.x>0;result['active_count']=int(sum(active));write_support(OUT/(label+'-active.csv'),energy[active],spin[active],fit.x[active])
  eligible=np.flatnonzero(energy>H+1)
  _,_,rp=qr(floats[:,eligible]/equil[:,None],mode='economic',pivoting=True);reserve=eligible[rp[:n]]
  write_support(OUT/(label+'-reserve.csv'),energy[reserve],spin[reserve])
  if sum(active)==n:
   try:certify(k);result['certified']=True
   except (AssertionError,ZeroDivisionError) as error:result['certificate_error']=repr(error);print('CERTIFICATE FAILURE',label,repr(error),flush=True)
 (OUT/(label+'-search.json')).write_text(json.dumps(result,indent=2)+'\n')
 return result.get('certified',False)


if __name__=='__main__':
 parser=ArgumentParser();parser.add_argument('--stage',type=int,required=True);parser.add_argument('--discover',action='store_true');parser.add_argument('--precision',type=int,default=2048);parser.add_argument('--output-dir',type=Path,default=OUT)
 args=parser.parse_args()
 assert args.stage>=1
 if args.discover:discover(args.stage)
 else:certify(args.stage,args.precision,args.output_dir)
