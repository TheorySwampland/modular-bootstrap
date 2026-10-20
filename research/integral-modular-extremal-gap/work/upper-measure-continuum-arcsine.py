from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import importlib.util,json
import numpy as np
from scipy.special import ellipk
from scipy.optimize import minimize,brentq
sp=importlib.util.spec_from_file_location('uniform',Path(__file__).with_name('upper-measure-continuum.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
def seglog(z0,delta):
 half=delta/2;h=z0-half;z=h/half
 sq=np.sqrt(z-1+0j)*np.sqrt(z+1+0j)
 return np.log(np.abs(half/2))+np.log(np.abs(z+sq))
def deriv(j,a0,a1):
 half=(a1-a0)/2;z=(j-(a0+a1)/2)/half
 return 2*np.real(1/(half*np.sqrt(z-1+0j)*np.sqrt(z+1+0j)))
m.segment_log=seglog;m.derivative=deriv
result=[]
for initial in [(23000,18000,500,20000,.001),(23000,23000,500,20000,.001),(22500,30000,500,20000,.001)]:
 c0,c1,b0,b1,n=initial;a0=c0+1j*b0;a1=c1+1j*b1
 v=brentq(lambda v:m.station(a0,a1,n,v),.88,.91)
 x=np.array([c0/25000,c1/25000,b0/10000,b1/10000,n*1000,v]);m.cache=None
 ans=minimize(lambda x:-1000*x[-1],x,jac=lambda x:np.r_[np.zeros(5),-1000],method='SLSQP',bounds=[(.4,3)]*2+[(.01,2),(0.1,5),(.001,5),(.89,.93)],constraints=[{'type':'eq','fun':lambda x:m.station(*m.unpack(x))},{'type':'ineq','fun':m.constraints}],options={'maxiter':150,'ftol':1e-10,'disp':True})
 a0,a1,n,v=m.unpack(ans.x)
 rec={'status':'NUMERICAL_ONLY','family':'arcsine line','success':bool(ans.success),'message':ans.message,'a0':[a0.real,a0.imag],'a1':[a1.real,a1.imag],'mass':n,'v':v,'mu':1/12+ellipk(1-v)**2/(12*ellipk(v)**2),'min_constraint':float(m.constraints(ans.x).min()),'station':m.station(a0,a1,n,v),'x':ans.x.tolist()}
 result.append(rec);print(json.dumps(rec),flush=True)
 open(str(Path(__file__).with_suffix('.json')),'w').write(json.dumps(result,indent=2)+'\n')
