from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import importlib.util,json
import numpy as np
from scipy.special import ellipk
from scipy.optimize import minimize,brentq
sp=importlib.util.spec_from_file_location('helper',Path(__file__).with_name('upper-measure-continuum.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
def unpack(x):
 C=x[0]*25000;R=x[1]*10000;v=x[2];s=v*(1-v);j=256*(1-s)**3/s**2;A=(2+s)/(1-s)
 b=1/24-np.pi**2/(48*(2*v-1)*ellipk(v)**2)
 n=b/(A*j/(C-j)-1)
 return C,R,n,v,j
def potential(e,d,C,R):return 2*np.log(np.maximum(np.abs(e-C*d),R*np.abs(d)))
def angular(data,C,R):
 r,t,e,d,e0,d0=data
 return (potential(e,d,C,R)-potential(e0,d0,C,R))*(1+r)**2/(r*(1-np.cos(t)))
def pcoef(z,C,R,branch=None):
 s=z*(1-z);j=256*(1-s)**3/s**2;js=256*(-2/s**3+3/s**2-1)
 d=np.where(np.abs(j-C)>R,2/(j-C),0) if branch is None else branch*2/(j-C)
 return -72-12*(1-z)*(1-2*z)*(4/s+d*js)
def constraints(x):
 C,R,n,v,jv=unpack(x);rv=np.exp(-np.pi*ellipk(1-v)/ellipk(v))
 vp=m.points(np.linspace(rv-.00005,rv+.00005,3),m.theta)
 p=angular(m.pg,C,R)-48;vv=angular(vp,C,R)-48
 pc=pcoef(m.z,C,R)
 extra=[]
 for w in [C-R,C+R]:
  if w>1728:
   z=brentq(lambda z:256*(1-z*(1-z))**3/(z*(1-z))**2-w,.00001,.499999)
   for zz in [z,1-z]:
    for branch in [0,1]:extra.append(pcoef(zz,C,R,branch))
 pc=np.r_[pc,extra]
 return np.r_[1.98-n*(p+.001*np.abs(p)),1.98-n*(vv+.001*np.abs(vv)),.98+n*(pc-.001*np.abs(pc)),(C-jv-R)/10000-.001,n*1000-1e-5,5-n*1000]
result=[]
for initial in [(30000,5000,.9),(25000,2000,.895),(40000,10000,.905),(35000,3000,.9)]:
 C,R,v=initial;x=np.array([C/25000,R/10000,v])
 ans=minimize(lambda x:-1000*x[-1],x,jac=lambda x:np.array([0.,0.,-1000.]),method='SLSQP',bounds=[(.8,5),(.02,6),(.89,.93)],constraints=[{'type':'ineq','fun':constraints}],options={'maxiter':150,'ftol':1e-10,'disp':True})
 C,R,n,v,j=unpack(ans.x)
 rec={'status':'NUMERICAL_ONLY','family':'uniform circle','success':bool(ans.success),'message':ans.message,'C':C,'R':R,'mass':n,'v':v,'mu':1/12+ellipk(1-v)**2/(12*ellipk(v)**2),'min_constraint':float(constraints(ans.x).min()),'jv':j,'x':ans.x.tolist()}
 result.append(rec);print(json.dumps(rec),flush=True)
 open(str(Path(__file__).with_suffix('.json')),'w').write(json.dumps(result,indent=2)+'\n')
