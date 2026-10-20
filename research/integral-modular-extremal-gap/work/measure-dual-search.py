"""Small harmonic boundary-pricing experiment; output is not a certificate."""

import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
import importlib.util
import json
from pathlib import Path
import sys
import warnings
import numpy as np
from scipy.optimize import linprog

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('dual_shape_formula', BASE/'upper-shape-search.py')
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)


def boundary(j0=10000, j1=30000, b0=100, b1=20000, count=401):
    j = np.linspace(j0, j1, count)
    b = np.geomspace(b0, b1, count)
    return np.unique(np.vstack([np.c_[j, np.full(count,b0)],
                               np.c_[j, np.full(count,b1)],
                               np.c_[np.full(count,j0),b],
                               np.c_[np.full(count,j1),b]]),axis=0)


def main():
    shape = boundary()
    rr = np.unique(np.r_[np.linspace(.003,1/128,201),
                         np.linspace(.0063,.0074,151)])
    zz = np.unique(np.r_[np.linspace(0,1,201),np.linspace(.07,.14,141),
                         np.linspace(.86,.93,71)])
    pp = np.c_[rr,np.ones(len(rr))]
    ap = s.angular_matrix(pp,shape)-48
    ar = -s.real_matrix(zz,shape)
    records=[]
    for v in [.896,.9,.905,.91]:
        rv=s.nome(v)
        vp=np.c_[[rv-.0001,rv,rv+.0001],np.ones(3)]
        av=s.angular_matrix(vp,shape)-48
        A=np.vstack([ap,av,ar])
        b=np.r_[np.full(len(ap)+len(av),2.),np.ones(len(ar))]
        m0,mc=s.saddle_row(v,shape)
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            fit=linprog(-mc*1e-4,A_ub=A*1e-4,b_ub=b,bounds=(0,None),
                        method='highs',options={'threads':1})
        rec={'v':v,'mu':s.reflected_mu(v),'success':bool(fit.success)}
        if fit.success:
            dual=-fit.ineqlin.marginals
            active=np.flatnonzero(dual>1e-11)
            rows=[]
            for k in active:
                if k<len(ap):
                    kind,point='primary_curvature',float(rr[k])
                elif k<len(ap)+len(av):
                    kind,point='vacuum_curvature',float(vp[k-len(ap),0])
                else:
                    kind,point='real',float(zz[k-len(ap)-len(av)])
                rows.append({'kind':kind,'point':point,'coefficient':float(dual[k])})
            rec.update({'base_M':m0,'objective_bound_sampled':float(fit.fun*-1),
                        'maximum_M_sampled':float(m0-fit.fun),'dual':rows,
                        'sampled_pricing_min':float(np.min(dual@A-mc))})
        records.append(rec)
        print(json.dumps(rec),flush=True)
    output={'status':'EXPLORATORY_BOUNDARY_LP_ONLY','shape_rectangle':[10000,30000,100,20000],
            'boundary_point_count':len(shape),'record':records}
    (BASE/'measure-dual-search.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
