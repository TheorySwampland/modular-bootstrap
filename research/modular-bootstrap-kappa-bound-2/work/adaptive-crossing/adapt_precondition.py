"""Continue adaptive insertion with all-row Arb preconditioning."""
from argparse import Namespace
import json
from adapt import distance
from search import OUT
from precondition import main


def run():
    previous='precondition61'
    samples=[tuple(p) for p in json.loads((OUT/(previous+'-sample.json')).read_text())]
    for step in range(12):
        holdout=json.loads((OUT/(previous+'-holdout.json')).read_text())
        added=[]
        for row in holdout:
            p=(row['x'],row['y'])
            if min(distance(p,q) for q in samples+added)>.02:added.append(p)
            if len(added)==5:break
        assert len(added)==5
        samples+=added
        name='adaptivepc'+str(len(samples))
        path=OUT/(name+'-sample.json');path.write_text(json.dumps(samples,indent=2)+'\n')
        result=main(Namespace(source=name,name=name,energy=400,spin=70,precision=512))
        if not result['success'] or not result.get('refinement',{}).get('all_refined_weights_certifiably_positive',False):
            print('Stopped: no certified positive full basis',flush=True);break
        previous=name


if __name__=='__main__':run()
