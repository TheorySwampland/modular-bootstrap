from pathlib import Path
"""Numerical search over a uniform conjugate pair of line-segment measures."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import json,time
import numpy as np
from scipy.special import ellipk
from scipy.optimize import minimize,brentq

E4=np.array([1]+[240*sum(d**3 for d in range(1,k+1) if k%d==0) for k in range(1,73)],float)
def ed(q):
 e=np.polynomial.polynomial.polyval(q,E4)
 d=q*np.exp(24*sum(np.log1p(-q**k) for k in range(1,30)))
 return e**3,d
def points(r,theta):
 rr,tt=np.meshgrid(r,theta,indexing='ij');rr=rr.ravel();tt=tt.ravel()
 e,d=ed(rr**2*np.exp(2j*tt));e0,d0=ed(rr**2)
 return rr,tt,e,d,e0,d0
def segment_log(z0,delta):
 # Mean log|z0-t*delta|, 0<=t<=1; principal log of endpoint ratio.
 u=delta/z0
 with np.errstate(divide='ignore',invalid='ignore'):
  f=-(1/u-1)*np.log1p(-u)-1
 small=np.abs(u)<.04
 if np.any(small):
  uu=u[small] if np.ndim(u) else u
  ff=sum(-uu**k/(k*(k+1)) for k in range(1,14))
  if np.ndim(u):f[small]=ff
  else:f=ff
 return np.log(np.abs(z0))+np.real(f)
def potential(j,a0,a1):
 return segment_log(j-a0,a1-a0)+segment_log(j-np.conj(a0),np.conj(a1-a0))
def qpotential(e,d,a0,a1):
 return segment_log(e-d*a0,d*(a1-a0))+segment_log(e-d*np.conj(a0),d*np.conj(a1-a0))
def derivative(j,a0,a1):
 return 2*np.real(-np.log1p(-(a1-a0)/(j-a0))/(a1-a0))
def angular(data,a0,a1):
 r,t,e,d,e0,d0=data
 return (qpotential(e,d,a0,a1)-qpotential(e0,d0,a0,a1))*(1+r)**2/(r*(1-np.cos(t)))
def unpack(x):return x[0]*25000+1j*x[2]*10000,x[1]*25000+1j*x[3]*10000,x[4]/1000,x[5]
def station(a0,a1,n,v):
 s=v*(1-v);j=256*(1-s)**3/s**2;A=(2+s)/(1-s)
 budget=1/24-np.pi**2/(48*(2*v-1)*ellipk(v)**2)
 return 1000*(n*(-A*j*derivative(j,a0,a1)/2-1)-budget)
theta=np.unique(np.r_[np.geomspace(.002,.2,30),np.linspace(.2,np.pi/2,55)])
rad=np.unique(np.r_[np.geomspace(.0001,.004,10),np.linspace(.004,1/128,100)])
pg=points(rad,theta)
z=np.unique(np.r_[np.linspace(.00001,.05,25),np.linspace(.05,.2,500),np.linspace(.2,.8,70),np.linspace(.8,.95,500),np.linspace(.95,.99999,25)])
s=z*(1-z);j=256*(1-s)**3/s**2;js=256*(-2/s**3+3/s**2-1)
last=0;cache=None;calls=0
def constraints(x):
 global last,cache,calls
 if cache is not None and np.array_equal(x,cache[0]):return cache[1]
 a0,a1,n,v=unpack(x);rv=np.exp(-np.pi*ellipk(1-v)/ellipk(v))
 vp=points(np.linspace(rv-.00005,rv+.00005,3),theta)
 p=angular(pg,a0,a1)-48;vv=angular(vp,a0,a1)-48
 pr=-72-12*(1-z)*(1-2*z)*(4/s+derivative(j,a0,a1)*js)
 con=np.r_[1.98-n*(p+.001*np.abs(p)),1.98-n*(vv+.001*np.abs(vv)),.98+n*(pr-.001*np.abs(pr)),x[3]-x[2]-.05]
 cache=x.copy(),con;calls+=1
 if time.monotonic()-last>15:
  print(json.dumps({'calls':calls,'v':v,'mu':1/12+ellipk(1-v)**2/(12*ellipk(v)**2),'min':float(con.min()),'station':station(a0,a1,n,v)}),flush=True);last=time.monotonic()
 return con
if __name__=='__main__':
 result=[]
 for initial in [(23000,18000,500,20000,.001),(23000,23000,500,20000,.001),(22500,30000,500,20000,.001)]:
  c0,c1,b0,b1,n=initial;a0=c0+1j*b0;a1=c1+1j*b1
  v=brentq(lambda v:station(a0,a1,n,v),.88,.91)
  x=np.array([c0/25000,c1/25000,b0/10000,b1/10000,n*1000,v]);cache=None
  ans=minimize(lambda x:-1000*x[-1],x,jac=lambda x:np.r_[np.zeros(5),-1000],method='SLSQP',bounds=[(.4,3)]*2+[(.01,2),(0.1,5),(.001,5),(.89,.93)],constraints=[{'type':'eq','fun':lambda x:station(*unpack(x))},{'type':'ineq','fun':constraints}],options={'maxiter':150,'ftol':1e-10,'disp':True})
  a0,a1,n,v=unpack(ans.x)
  rec={'status':'NUMERICAL_ONLY','success':bool(ans.success),'message':ans.message,'a0':[a0.real,a0.imag],'a1':[a1.real,a1.imag],'mass':n,'v':v,'mu':1/12+ellipk(1-v)**2/(12*ellipk(v)**2),'min_constraint':float(constraints(ans.x).min()),'station':station(a0,a1,n,v),'x':ans.x.tolist()}
  result.append(rec);print(json.dumps(rec),flush=True)
  open(str(Path(__file__).with_suffix('.json')),'w').write(json.dumps(result,indent=2)+'\n')
