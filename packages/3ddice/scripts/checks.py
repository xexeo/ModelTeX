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

# Recover the world-up direction from the actual default projection.
for m in p.models:
    if m['id']!='pontos' and not m['id'][1].isdigit(): continue
    faces=m['parts'][0]
    target=str(m['n']) if m['id']!='pontos' else '@6'
    R=p.projection(m)
    def vertex(f,i):
        u,v=f['xy'][f['ids'].index(i)]
        return np.array(f['c'])+u*np.array(f['u'])+v*np.array(f['v'])
    hits=[f for f in faces if any(a[0]==target for a in f['marks'])]
    if m['kind'] in ('bar','tetra'):
        ids=set.intersection(*(set(f['ids']) for f in hits))
        assert len(ids)==(1 if m['kind']=='tetra' else 2)
        x=sum(vertex(hits[0],i) for i in ids)
    else:
        x=np.array(hits[0]['n'])
    top=R@(x/np.linalg.norm(x))
    assert abs(top[0])<1e-6 and top[1]>.20 and top[2]>.20,(m['id'],top)
    assert any((R@f['n'])[2]>.1 for f in hits)
    if m['kind'] in ('bar','tetra'):assert sum((R@f['n'])[2]>.05 for f in hits)>=2
    for f in faces:
        for a in f['marks']:
            if a[0]==target and (R@f['n'])[2]>.1:
                mark=R@(np.array(f['c'])+np.array(f['u'])*a[1]+np.array(f['v'])*a[2])
                if len(hits)==1: assert mark[1]>0
print('OK: maximum outcome in the standard view')

for m in p.models:
    for name,angles in m['views'].items():
        R=p.projection(m,angles)
        assert np.allclose(R.T@R,np.eye(3))
        assert abs(np.linalg.det(R)-1)<1e-7
    top=p.projection(m,m['views']['top'])
    for name,expected in zip(['front','back','top','bottom','left','right'],
                             [[0,-1,0],[0,1,0],[0,0,1],[0,0,-1],[-1,0,0],[1,0,0]]):
        assert np.allclose(p.projection(m,m['views'][name])[2]@top.T,expected,atol=1e-6),(m['id'],name)
    assert np.allclose(abs(p.projection(m,m['views']['isometric'])[2]@top.T),1/np.sqrt(3),atol=1e-6)
print('OK: 540 canonical views')
