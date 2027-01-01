from importlib import import_module
from pathlib import Path
import json,numpy as np
from collections import Counter
p=import_module('print')
assert len(p.models)==60
for m in p.models:
    fs=m['parts'][0]
    if m['kind']=='bar':
        vals={}
        for f in fs[:m['n']]:
            for s,x,y,*_ in f['marks']:
                ids={v%m['n'] for v,q in zip(f['ids'],f['xy']) if q[1]*y>0}
                assert len(ids)==1 and ids.pop()+1==int(s)
    for g in p.nets[m['id']]:
        assert not g['missing']
        labels=Counter(e[0] for e in g['labels'])
        assert all(x==2 for x in labels.values())
    for angles in [(0,0,0),(90,90,90),(-33,42,100),(-180,-62,54)]:
        R=p.projection(m,angles)
        assert np.allclose(R.T@R,np.eye(3))
    for f in fs:
        q=np.array(f['xy'])
        for s,x,y,w,h,a in f['marks']:
            r,fill,paths=p.ink[s];w=min(w,h*r);h=w/r
            pts=np.vstack(paths)@(p.rot(a)@np.diag([w,h])).T+[x,y]
            for u,v in zip(q,np.roll(q,-1,axis=0)):
                dist=(pts-u)@np.array([u[1]-v[1],v[0]-u[0]])
                assert min(dist)>-1e-5,(m['id'],s,min(dist))
print('OK: marks, paired ridges, net seams, rotations')
