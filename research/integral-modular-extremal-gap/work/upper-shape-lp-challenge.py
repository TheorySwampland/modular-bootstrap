"""Numerically challenge and contract the LP candidate; no interval claim."""

import sys,os
sys.dont_write_bytecode=True
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
from pathlib import Path
import json,numpy as np,importlib.util,time
from fractions import Fraction as Q
from scipy.optimize import minimize,brentq,minimize_scalar
from scipy.ndimage import maximum_filter
base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('shape_search',base/'upper-shape-search.py');s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
trial=json.loads((base/'upper-shape-search.json').read_text())['trial']
candidate=min([t for t in trial if t.get('feasible') and len(t.get('shape',[]))<=11],key=lambda t:t['mu_reflect'])
a=np.array(candidate['shape']);shape=a[:,:2];n=a[:,2]
print('candidate',json.dumps(candidate),flush=True)

def evaluate(p):return s.robust_damping(s.angular_matrix(p,shape))@n
rs=np.linspace(.0001,1/128,601)
vs=np.unique(np.r_[np.linspace(0,.9,181),np.linspace(.9,.99,181),np.linspace(.99,1,501)])
grid=np.empty((len(rs),len(vs)))
for start in range(0,len(rs),20):
 pts=s.grid_point(rs[start:start+20],vs)
 grid[start:start+20,:]=evaluate(pts).reshape(-1,len(vs))
loc=(grid==maximum_filter(grid,size=3,mode='nearest'))&(grid>1.2)
peaks=sorted([(grid[i,j],rs[i],vs[j]) for i,j in zip(*np.where(loc))],reverse=True)
maxima=[]
for value,r,v in peaks[:80]:
 opt=minimize(lambda rv:-evaluate([[rv[0]/128,rv[1]]])[0],[r*128,v],method='Nelder-Mead',bounds=[(.0001*128,1),(0,1)],options={'xatol':1e-12,'fatol':1e-11,'maxiter':1000})
 maxima.append({'value':float(-opt.fun),'r':float(opt.x[0]/128),'v':float(opt.x[1])})
maxima.sort(key=lambda x:-x['value'])
print('maxima',json.dumps(maxima[:15]),flush=True)
maximum=maxima[0]['value']
scale=min(.95,1.94/maximum)
rounded=np.floor(n*scale*1e12).astype(np.int64)
n=rounded/1e12
root=brentq(lambda v:s.saddle_row(v,shape)[0]+s.saddle_row(v,shape)[1]@n,.88,.91,xtol=1e-14)
z=np.linspace(0,1,100001)
pvals=1+s.robust_real(s.real_matrix(z,shape))@n
k=int(np.argmin(pvals));popt=minimize_scalar(lambda z:1+(s.robust_real(s.real_matrix([z],shape))@n)[0],bounds=(z[max(0,k-2)],z[min(len(z)-1,k+2)]),method='bounded',options={'xatol':1e-14})
rv=s.nome(root)
vacpts=s.grid_point(np.linspace(rv-.0005,rv+.0005,101),vs)
vacvals=evaluate(vacpts);idx=int(np.argmax(vacvals))
vo=minimize(lambda p:-evaluate([[p[0],p[1]]])[0],vacpts[idx],method='Nelder-Mead',bounds=[(rv-.0005,rv+.0005),(0,1)],options={'xatol':1e-12,'fatol':1e-11})
result={'status':'NUMERICAL_CANDIDATE_ONLY','shape':[{'J':int(J),'B':int(B),'n':str(Q(int(nn),10**12))} for (J,B),nn in zip(shape,rounded)],'unscaled_candidate':candidate,'unscaled_optimized_primary_maximum':maxima[0],'weight_scale_before_round_down':float(scale),'v':float(root),'mu_reflect':float(s.reflected_mu(root)),'vacuum_nome':float(rv),'primary_optimized_cost_estimate':float(maximum*scale),'primary_damping_margin_estimate':float(2-maximum*scale),'real_minimum_estimate':float(popt.fun),'real_minimum_z':float(popt.x),'vacuum_cost_estimate':float(-vo.fun),'vacuum_cost_location':vo.x.tolist(),'sampled_primary_domain':{'r':[.0001,1/128],'radial_count':len(rs),'v':[0,1],'angular_count':len(vs)},'sampled_vacuum_radial_domain':[float(rv-.0005),float(rv+.0005)],'real_sample_count':len(z),'independent_strength_perturbation':.001,'notes':'Dense finite sampling and local optimization only; no continuous certificate or infinite-tail bound. Weights individually rounded down to denominator1e12 after uniform contraction.'}
(base/'upper-shape-lp-candidate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
