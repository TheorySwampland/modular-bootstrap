#!/usr/bin/env python3
# Generates rigorously enclosed background data for candidate gauge design.
from verify import *
pp={k:coerce(F(v)) for k,v in PARAMETERS.items()}
b,s,z,g= [pp[k] for k in ('beta','s','z','g')]
Y=lambda x:((x-g)/(b-x)).sqrt()
SS,ZZ=Y(s),Y(z);c=(SS*ZZ).sqrt();om=(ZZ.sqrt()-SS.sqrt())/(ZZ.sqrt()+SS.sqrt());O=om*om
A=4*PI*b.sqrt()*c;B0=pp['q']*(b*(b-g)).sqrt();den0=(1+c*c).sqrt()
A0=(A+B0)/den0;A1=om*(A-B0)/den0;rc=(c*c-1)/(c*c+1);D0=1+O
tA0=A0/D0.sqrt();tA1=A1/D0.sqrt();H=2*rc*om/D0
hh=[-O/(2*D0),H,O/(2*D0)];pw=[coerce(1)];series=[coerce(0)];N=int(F(PARAMETERS['background_order']))
for j in range(N+1):
 series=poly_add(series,poly_scale(pw,F((-1)**j*comb(2*j,j),4**j)))
 pw=cheb_mul(pw,hh)
bg=cheb_mul([tA0,tA1],series)
err=(tA0+abs_iv(tA1))*H**(N+1)/(1-H);bg[0]=bg[0]-err
Path('background_design_input.json').write_text(json.dumps({'parameters':PARAMETERS,'omega':om.as_json(),'background_chebyshev_coefficients':[v.as_json() for v in bg]},indent=2)+'\n')
print('omega',om.as_json(),'background_error',err.as_json())
