#!/usr/bin/env python3
"""Explore the heat-window contour bound; floating-point, not interval-certified.

uv run --with scipy==1.17.0 --with numpy==2.5.3 research/modular-bootstrap-kappa-bound/work/heat-window.py
"""
import json
import math
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import brentq, minimize_scalar


def saddle(beta, u, x):
    if x == 0:
        return 1.0
    return brentq(lambda s: beta*(1/s**2-1)*(s+u)**2/(1-u*u)-x,1e-14,1.0,xtol=1e-14)


def phase(beta,u,x):
    s=saddle(beta,u,x)
    return beta*(s+1/s)-x*(u*s+1)/(s+u)


def derivative(beta,u,x):
    if x == 0:
        return math.inf
    s=saddle(beta,u,x)
    return 1/math.sqrt(x)-(u*s+1)/(s+u)


def critical(beta,u):
    s=brentq(lambda s:s*s*(s+u)-u,1e-14,1)
    return beta*(s+u)/(s*(1-u*u))


def concave_max(beta,u,lo,hi):
    if derivative(beta,u,lo)<=0:
        x=lo
    elif derivative(beta,u,hi)>=0:
        x=hi
    else:
        x=brentq(lambda x:derivative(beta,u,x),lo,hi,xtol=1e-13)
    return 2*math.sqrt(x)+phase(beta,u,x),x


def tail_max(beta,u,lo):
    d=1-u*u
    coeff=[-u*d*d,d*d,2*u*d*beta,-2*d*beta,-u*beta*beta*(1+d),beta*beta]
    roots=np.roots(coeff)
    candidates=[lo]
    for root in roots:
        if abs(root.imag)<1e-8 and root.real>=math.sqrt(lo) and root.real<=1/u:
            candidates.append(float(root.real)**2)
    return max((2*math.sqrt(x)-u*x+beta*beta*u/(d*x-beta),x) for x in candidates)


def rate(kappa,beta,u):
    source,x_source=concave_max(beta,u,0,kappa)
    transition=critical(beta,u)
    ext1=concave_max(beta,u,beta,transition)
    ext2=tail_max(beta,u,transition)
    exterior,x_exterior=max(ext1,ext2)
    return {'kappa':kappa,'beta':beta,'u':u,'r':(1-u)/(1+u),
            'source_phase':source,'exterior_majorant_phase':exterior,
            'source_maximizer':x_source,'exterior_majorant_maximizer':x_exterior,
            'contour_transition':transition,'relative_log_lower_rate':2*math.pi*(source-exterior),
            'cubic_log_lower_rate':-2*math.pi*(1-math.sqrt(kappa))**2}


def optimize_u(kappa,beta):
    grid=np.linspace(.15,.99,43)
    candidate=[rate(kappa,beta,float(u)) for u in grid]
    best_index=max(range(len(candidate)),key=lambda j:candidate[j]['relative_log_lower_rate'])
    lo=float(grid[max(0,best_index-1)]);hi=float(grid[min(len(grid)-1,best_index+1)])
    optimum=minimize_scalar(lambda u:-rate(kappa,beta,u)['relative_log_lower_rate'],
                            bounds=(lo,hi),method='bounded',options={'xatol':1e-9})
    candidate.append(rate(kappa,beta,float(optimum.x)))
    return max(candidate,key=lambda item:item['relative_log_lower_rate'])


def main():
    comparison=[rate(k,b,u) for k,b in [(0.1,.236),(.2,.4),(.5,.7),(.8,.9)]
                for u in [.1,.25,.5,.75,.9,.99,.999]]
    envelope=[]
    for k in [.09,.1,.2,.3,.411]:
        beta_values={k+(1-k)*f for f in [.025,.1,.25,.5,.75,.95]}
        beta_values.update(b for b in [.236,.3,.4,.5,.6,.8,.95] if k<b)
        for b in sorted(beta_values):
            envelope.append(optimize_u(k,b))
    record={'scope':'Floating-point stationary-point enumeration and parameter exploration, not an interval certificate; beta/u ranges are finite samples',
            'dependency':{'scipy':scipy.__version__,'numpy':np.__version__},
            'u_optimization_grid':{'low':.15,'high':.99,'count':43,'local_refinement':True},
            'comparison':comparison,'sampled_envelope':envelope}
    output=Path(__file__).with_suffix('.json')
    if output.exists():
        previous=json.loads(output.read_text())
        previous.update(record)
        record=previous
    output.write_text(json.dumps(record,indent=2)+'\n')
    for row in envelope:
        print(f"kappa={row['kappa']:.3f} beta={row['beta']:.5f} u={row['u']:.5f} R={row['relative_log_lower_rate']:.9f}")


def large_source(beta,u,eta,x):
    z0=(eta+math.sqrt(eta*eta+4*beta*beta))/(2*beta)
    if x==0:
        z=z0
    else:
        z=brentq(lambda z:beta*(z-1/z)+x*(1-u*u)*z/(z+u)**2-eta,1e-12,z0)
    value=beta*(z+1/z)-x*(u*z+1)/(z+u)-eta*math.log(z)
    contour_ok=x*(1-u*u)*(z+u)<beta*z
    return value,z,contour_ok


def large_contour(beta,u,eta,x,sigma):
    a=sigma*sigma;b=(sigma+u)**2
    c=x*(1-u*u)*(sigma+u);bs=beta*sigma
    coeff=[-eta/2,-bs+c-eta*(a+2*b)/2,
           -2*bs*b+2*c*a-eta*(2*a*b+b*b)/2,
           -bs*b*b+c*a*a-eta*a*b*b/2]
    candidate=[0.0]
    for root in np.roots(coeff):
        if abs(root.imag)<1e-7*max(1,abs(root.real)) and root.real>=0:
            candidate.append(float(root.real))
    def real_phase(w):
        return bs-u*x+bs/(a+w)-c/(b+w)-eta*math.log(a+w)/2
    value,w=max((real_phase(w),w) for w in candidate)
    return value,w


def large_envelope(beta,u,eta,x):
    z0=(eta+math.sqrt(eta*eta+4*beta*beta))/(2*beta)
    lo=math.log(1e-8);hi=math.log(max(10,3*z0,3*math.sqrt(x)))
    grid=np.linspace(lo,hi,47)
    points=[(large_contour(beta,u,eta,x,math.exp(float(t)))[0],float(t)) for t in grid]
    candidates=list(points)
    for j in range(1,len(points)-1):
        if points[j][0]<=min(points[j-1][0],points[j+1][0]):
            optimum=minimize_scalar(lambda t:large_contour(beta,u,eta,x,math.exp(t))[0],
                bounds=(float(grid[j-1]),float(grid[j+1])),method='bounded',options={'xatol':1e-9})
            candidates.append((float(optimum.fun),float(optimum.x)))
    value,logsigma=min(candidates)
    sigma=math.exp(logsigma)
    value,w=large_contour(beta,u,eta,x,sigma)
    return value,sigma,w


def large_rate(kappa,beta,u,eta):
    def source_fun(x):
        return 2*math.sqrt(x)+large_source(beta,u,eta,x)[0]
    optimum=minimize_scalar(lambda x:-source_fun(x),bounds=(0,kappa),method='bounded')
    source,x_source=max((source_fun(kappa),kappa),(-optimum.fun,float(optimum.x)))
    hi=1/u**2
    grid=[beta+(hi-beta)*(j/24)**2 for j in range(25)]
    entries=[(2*math.sqrt(x)+large_envelope(beta,u,eta,x)[0],x) for x in grid]
    candidate=list(entries)
    for j in range(1,len(grid)-1):
        if entries[j][0]>=max(entries[j-1][0],entries[j+1][0]):
            opt=minimize_scalar(lambda x:-(2*math.sqrt(x)+large_envelope(beta,u,eta,x)[0]),
                bounds=(grid[j-1],grid[j+1]),method='bounded',options={'xatol':1e-6})
            candidate.append((-float(opt.fun),float(opt.x)))
    exterior,x_exterior=max(candidate)
    _,sigma,w=large_envelope(beta,u,eta,x_exterior)
    return {'kappa':kappa,'beta':beta,'u':u,'eta':eta,
            'source_phase':source,'exterior_majorant_phase':exterior,
            'source_maximizer':x_source,'exterior_majorant_maximizer':x_exterior,
            'exterior_contour_sigma':sigma,'exterior_contour_y_squared':w,
            'source_vertical_derivative_sufficient_check':large_source(beta,u,eta,kappa)[2],
            'relative_log_lower_rate':2*math.pi*(source-exterior)}


def main_large():
    result=[]
    for eta in [.005,.02,.08,.2,.5]:
        for u in [.4,.6,.725,.85]:
            row=large_rate(.1,.236,u,eta)
            result.append(row)
            print(f"eta={eta:.3f} u={u:.3f} R={row['relative_log_lower_rate']:.8f} xext={row['exterior_majorant_maximizer']:.5f} w={row['exterior_contour_y_squared']:.5f}",flush=True)
    output=Path(__file__).with_suffix('.json')
    data=json.loads(output.read_text()) if output.exists() else {}
    data['growing_order_scope']='Floating-point nested contour minimax on finite parameter grids; not a certified global optimization'
    data['growing_order']=result
    output.write_text(json.dumps(data,indent=2)+'\n')


def main_refine():
    coarse=[]
    for eta in [.005,.02,.05,.08]:
        for u in [.64,.68,.70,.72]:
            coarse.append(large_rate(.1,.236,u,eta))
    refined=[]
    for eta in [.0005,.001,.003,.005,.01,.02]:
        optimum=minimize_scalar(lambda u:-large_rate(.1,.236,u,eta)['relative_log_lower_rate'],
            bounds=(.65,.74),method='bounded',options={'xatol':1e-5})
        row=large_rate(.1,.236,float(optimum.x),eta)
        refined.append(row)
        print(f"eta={eta} u={row['u']:.9f} R={row['relative_log_lower_rate']:.9f}",flush=True)
    output=Path(__file__).with_suffix('.json')
    data=json.loads(output.read_text()) if output.exists() else {}
    data['growing_order_refinement']=coarse
    data['growing_order_small_eta']=refined
    output.write_text(json.dumps(data,indent=2)+'\n')


if __name__=='__main__':
    import sys
    if '--refine' in sys.argv:
        main_refine()
    elif '--growing' in sys.argv:
        main_large()
    else:
        main()
