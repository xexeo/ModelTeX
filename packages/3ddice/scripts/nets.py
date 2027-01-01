"""Desdobramento rígido por arestas. Teste de separação para polígonos convexos."""
import json,math,cmath
from pathlib import Path
Path('work').mkdir(exist_ok=True)
def edges(p):return zip(p,p[1:]+p[:1])
def box(p):
    x=[v.real for v in p];y=[v.imag for v in p]
    return min(x),min(y),max(x),max(y)
def apart(p,q):
    for a,b in edges(p):
        v=b-a
        if all(v.real*(z.imag-a.imag)-v.imag*(z.real-a.real)<1e-6 for z in q):return True
    return False
def conflict(p,existing):
    x,y,X,Y=box(p)
    for q,(u,v,U,V) in existing:
        if X<u or Y<v or U<x or V<y:continue
        if not apart(p,q) and not apart(q,p):return True
    return False
def unfold(fs):
    P=[[complex(*v) for v in f['xy']] for f in fs]
    links={}
    for i,f in enumerate(fs):
        for j,e in enumerate(edges(f['ids'])):links[e]=(i,j)
    todo=set(range(len(P))); placed={}; page=[]; parts=[]; folds=set()
    while todo:
        i=max(sorted(todo),key=lambda k:len(P[k]))
        group={};parts.append(group);page=[]
        queue=[(i,1+0j,0j,None)]
        while queue:
            i,r,t,e=queue.pop(0)
            if i not in todo:continue
            p=[r*v+t for v in P[i]]
            if conflict(p,page):continue
            group[i]=[r,t];placed[i]=(group,p);page.append((p,box(p)));todo.remove(i)
            if e:folds.add(tuple(sorted(e)))
            for j,(a,b) in enumerate(edges(fs[i]['ids'])):
                k,l=links[b,a]
                if k not in todo:continue
                x,y=P[k][l],P[k][(l+1)%len(P[k])]
                z=p[(j+1)%len(p)]
                rot=(p[j]-z)/(y-x)
                queue.append((k,rot,z-rot*x,(a,b)))
    result=[]
    for g in parts:
        result.append(dict(faces=[[i,r.real,r.imag,t.real,t.imag] for i,(r,t) in g.items()],lines=[],labels=[],polys=[placed[i][1] for i in g],missing=[]))
    num=0
    for (a,b),(i,j) in links.items():
        if a>b:continue
        k,l=links[b,a]
        def side(i,j):
            g,p=placed[i]
            return result[parts.index(g)],p[j],p[(j+1)%len(p)],sum(p)/len(p)
        x,y=side(i,j),side(k,l)
        if (a,b) in folds:
            x[0]['lines'].append([1,x[1],x[2]]);continue
        num+=1;ok=False
        for h,inset in [(.19,.07),(.14,.17),(.095,.24),(.06,.3),(.03,.34),(.015,.4)]:
            for obj,s,t,c in [x,y]:
                z=t-s
                d=min(h*abs(z),.24)
                a1,b1=s+inset*z,t-inset*z
                quad=[b1,a1,a1+d*(.52-1j)*z/abs(z),b1+d*(-.52-1j)*z/abs(z)]
                if not conflict(quad,[(p,box(p)) for p in obj['polys']]):
                    obj['polys'].append(quad)
                    obj['lines'].extend([[0,s,a1],[0,b1,t]])
                    obj['lines'].extend([[int(j==0),u,v] for j,(u,v) in enumerate(edges(quad))])
                    mate=y if obj is x[0] and s==x[1] else x
                    mate[0]['lines'].append([0,mate[1],mate[2]])
                    ok=True;break
            if ok:break
        if not ok:
            for obj,s,t,c in [x,y]:
                obj['lines'].append([0,s,t]);obj['missing'].append(num)
        for obj,s,t,c in [x,y]:
            z=t-s
            mid=(s+t)/2
            height=abs(((c-s)/z).imag)*abs(z)
            size=min(.073,abs(z)*.12,height*.21)
            obj['labels'].append([num,mid+1j*z/abs(z)*size*.83,cmath.phase(z),size])
    for obj in result:
        pp=obj.pop('polys')
        for i,p in enumerate(pp):assert not conflict(p,[(q,box(q)) for q in pp[:i]])
        obj['box']=box(sum(pp,[]))
    assert len(folds)==len(fs)-len(parts)
    return result
if __name__=='__main__':
    data={}
    for m in json.loads(Path('models.json').read_text(encoding='utf8')):
        d=[g for fs in m['parts'] for g in unfold(fs)]
        print(m['id'],len(d),sum(len(g['missing']) for g in d)//2,flush=True)
        data[m['id']]=d
    Path('nets.json').write_text(json.dumps(data,default=lambda z:[z.real,z.imag],separators=(',',':')))
