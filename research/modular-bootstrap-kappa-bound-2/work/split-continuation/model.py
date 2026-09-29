"""Full-S finite integer spectrum, with movable real bulk energies."""
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from flint import arb, arb_mat

OUT=Path(__file__).resolve().parent
SOURCE=OUT.parent/'adaptive-crossing'
EXTRA=('63/512','1831/2048')
CSV_HASH='27ae8cd75a86f9764ffdc2a102d5da0ca5505f282252299b2861875457251f7f'
SAMPLE_HASH='7111093982326cf4e709514bae59766b0265f7710bf7d8155ba8036ed7e4f99b'


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def q(value):
    if isinstance(value,arb):return value
    f=Fraction(str(value));return arb(f.numerator)/f.denominator


def maximum(values):
    result=arb(0)
    for v in values:result=result.max(v)
    return result


def load():
    csvpath=SOURCE/'adaptivepc121-integer.csv';samplepath=SOURCE/'adaptivepc121-sample.json'
    assert digest(csvpath)==CSV_HASH and digest(samplepath)==SAMPLE_HASH
    with csvpath.open() as f:rows=list(csv.DictReader(f))
    states=[(Fraction(r['energy']),int(r['abs_spin']),int(r['integer_multiplicity_each_sign'])) for r in rows]
    assert states[0]==(Fraction(6),0,1)
    assert all(n>0 and j>=0 and e>=6 and e>=abs(j) for e,j,n in states)
    samples=[tuple(p) for p in json.loads(samplepath.read_text())]
    return states,samples


class System:
    def __init__(self,states,samples):
        self.states=states;self.samples=samples;self.geometry=[]
        pi=arb.pi()
        for x,y in samples:
            x,y=Fraction(x),Fraction(y);den=x*x+y*y;sx,sy=-x/den,y/den
            b,d=2*pi*q(y),2*pi*q(sy)
            scale=(-2*pi*30/q(min(y,sy))).exp()
            def vacuum(xx,yy):
                xx,yy=q(xx),q(yy);dec=(-2*pi*yy).exp()
                return yy.sqrt()*(2*pi*30*yy).exp()*(1-2*dec*(2*pi*xx).cos()+dec*dec)
            constant=scale*(vacuum(x,y)-vacuum(sx,sy)+q(y).sqrt()*(-b*6).exp()-q(sy).sqrt()*(-d*6).exp())
            first=[];second=[]
            for e,j,n in states[1:]:
                mass=n*(2 if j else 1)
                first.append(scale*mass*q(y).sqrt()*(2*pi*q(x)*j).cos())
                second.append(scale*mass*q(sy).sqrt()*(2*pi*q(sx)*j).cos())
            norm=vacuum(x,y).max(vacuum(sx,sy))
            self.geometry.append((b,d,constant,first,second,scale,norm))

    def evaluate(self,energy,hessian=False):
        f=[];jac=[];hes=[]
        for b,d,constant,aa,bb,scale,norm in self.geometry:
            one=[a*(-b*e).exp() for a,e in zip(aa,energy)]
            two=[a*(-d*e).exp() for a,e in zip(bb,energy)]
            f.append([constant+sum(x-y for x,y in zip(one,two))])
            jac.append([-b*x+d*y for x,y in zip(one,two)])
            if hessian:hes.append([b*b*x-d*d*y for x,y in zip(one,two)])
        result=(arb_mat(f),arb_mat(jac))
        return (*result,arb_mat(hes)) if hessian else result

    def hessian_row_sum(self,energy,radius):
        result=[]
        for b,d,constant,aa,bb,scale,norm in self.geometry:
            result.append(sum(b*b*a.abs_upper()*(-b*(e-radius)).exp()+d*d*c.abs_upper()*(-d*(e-radius)).exp()
                              for a,c,e in zip(aa,bb,energy)))
        return result

    def relative(self,residual,index):
        scale,norm=self.geometry[index][-2:]
        return residual/(scale*norm)
