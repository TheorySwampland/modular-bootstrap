"""Freeze and numerically challenge a rational candidate from the exchange log."""

import os,sys,json,importlib.util,argparse
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('measure_exchange',base/'upper-measure-search.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
doc=json.loads((base/'upper-measure-search.json').read_text())
valid=[t for t in doc['iteration'] if t['primary_challenge']['value']<1.98 and t['real_challenge']['value']>.02]
t=min(valid,key=lambda t:t['mu_reflect'])
shape=np.array([[round(x['J']),round(x['B'])] for x in t['shape']],dtype=float)
integer=np.array([round(x['n']*10**12) for x in t['shape']],dtype=np.int64)
weight=integer/1e12
runner=m.Exchange.__new__(m.Exchange)
p=runner.challenge_angle(shape,weight)
v=runner.challenge_angle(shape,weight,True)
r=runner.challenge_real(shape,weight)
report=m.candidate_report(shape,weight)
result={'status':'NUMERICAL_RATIONAL_CANDIDATE_ONLY','source_iteration':t['iteration'],'rounding':'J and B rounded to nearest integer; each strength rounded to nearest1e-12. All following challenge values were recomputed after rounding.','shape':[{'J':int(J),'B':int(B),'n':str(Q(int(n),10**12))} for (J,B),n in zip(shape,integer)],'primary_robust_net_cost':p[0]['value'],'primary_maximum_location':p[0]['point'].tolist(),'vacuum_robust_net_cost':v[0]['value'],'vacuum_maximum_location':v[0]['point'].tolist(),'real_robust_minimum':r[0]['value'],'real_minimum_location':r[0]['point'],'scalar':report,'domain':{'primary_r':[0,1/128],'primary_challenged_r':[1e-5,1/128],'vacuum_r':[.1355,.143],'angular_cosine':[0,1],'real_z':[0,1]},'independent_strength_perturbation':.001,'primary_maximum_list':[{'value':x['value'],'point':x['point'].tolist()} for x in p],'limitation':'Floating degree64 q polynomial, dense finite grids, and local optimization only. No continuous certificate and no dual optimality claim.'}
assert result['primary_robust_net_cost']<1.98 and result['real_robust_minimum']>.02
(base/'upper-measure-search.best.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
