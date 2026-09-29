"""Retain every equation and insert separated worst dense holdout points."""
from argparse import Namespace
from fractions import Fraction
import json
from search import OUT, run


def distance(p, q):
    return ((float(Fraction(p[0])-Fraction(q[0]))/.125)**2+
            (float(Fraction(p[1])-Fraction(q[1]))/.25)**2)**.5


def main():
    previous='local41'
    samples=[tuple(p) for p in json.loads((OUT/(previous+'-sample.json')).read_text())]
    for step in range(1,9):
        holdout=json.loads((OUT/(previous+'-holdout.json')).read_text())
        added=[]
        for row in holdout:
            p=(row['x'],row['y'])
            if min(distance(p,q) for q in samples+added)>.04:
                added.append(p)
            if len(added)==5:break
        assert len(added)==5
        samples+=added
        name='adaptive'+str(len(samples))
        path=OUT/(name+'-sample.json')
        path.write_text(json.dumps(samples,indent=2)+'\n')
        result=run(Namespace(name=name,manifest=str(path),energy=400,spin=70,
            reference='spin',objective='mass',floor=1e-4,timeout=120,
            local=True,refine=True))
        if not result['success'] or not result.get('refinement',{}).get('all_refined_weights_certifiably_positive',False):
            print('Stopped adaptive sequence: no certified positive full basis',flush=True)
            break
        previous=name


if __name__=='__main__':main()
