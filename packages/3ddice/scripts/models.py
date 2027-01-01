"""Geometria cartesiana, referenciais locais e inscrições do ModelTeX-3ddice."""
from itertools import combinations, permutations, product
import numpy as np
import json, math
from pathlib import Path
Path('work').mkdir(exist_ok=True)
from numpy import array as A
from numpy.linalg import norm

def unit(x):
    return x/norm(x)
def hull(points):
    p=np.unique(np.round(A(points,float),9),axis=0)
    i,j,k=A(list(combinations(range(len(p)),3))).T
    n=np.cross(p[j]-p[i],p[k]-p[i])
    s=n@p.T-(p[i]*n).sum(1)[:,None]
    valid=(norm(n,axis=1)>1e-7)&((s.max(1)<1e-7)|(s.min(1)>-1e-7))
    return p,sorted(set(tuple(np.where(abs(row)<1e-7)[0]) for row in s[valid]))
def ring(n,z=0,r=1,phase=0):
    return [[r*math.cos((2*i+phase)*math.pi/n),r*math.sin((2*i+phase)*math.pi/n),z] for i in range(n)]
def prism(n,h=1,r=1,cap=0):
    p=ring(n,-h,r)+ring(n,h,r)
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    for t in [0,1]:
        b=t*n
        if cap:
            p.append([0,0,(2*t-1)*(h+cap)])
            f.extend([(b+i,b+(i+1)%n,2*n+t) for i in range(n)])
        else:f.append(tuple(range(b,b+n)))
    return A(p),f
def bip(n):
    return A(ring(n)+[[0,0,1.22],[0,0,-1.22]]),[(i,(i+1)%n,j) for j in [n,n+1] for i in range(n)]
def trap(n):
    h=1.26
    a=h*math.tan(math.pi/(2*n))**2
    return hull(ring(n,a)+ring(n,-a,1,1)+[[0,0,h],[0,0,-h]])
def dual(m):
    p,f=m
    q=[]
    for face in f:
        a,b,c=p[list(face)[:3]]
        v=np.cross(b-a,c-a)
        q.append(v/(v@a))
    return hull(q)
def signed_even(base):
    a,b,c=base; s=[-1,1]; pts=[]
    for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
        for sx in (s if x else [1]):
            for sy in (s if y else [1]):
                for sz in (s if z else [1]):
                    pts.append([sx*x,sy*y,sz*z])
    return pts
def archimedean(verts):
    p=np.unique(np.round(A(verts,float),9),axis=0)
    D=norm(p[:,None,:]-p[None,:,:],axis=2)
    dmin=D[D>1e-5].min()
    adj=[np.where(np.abs(D[i]-dmin)<1e-4)[0].tolist() for i in range(len(p))]
    for i,nbrs in enumerate(adj):
        n=unit(p[i]); u=p[nbrs[0]]-p[i]; u=unit(u-(u@n)*n); v=np.cross(n,u)
        nbrs.sort(key=lambda j:np.arctan2((p[j]-p[i])@v,(p[j]-p[i])@u))
    seen=set(); faces=[]
    for i in range(len(p)):
        for j in adj[i]:
            if (i,j) in seen:continue
            face=[]; a,b=i,j
            while (a,b) not in seen:
                seen.add((a,b)); face.append(a)
                nbrs=adj[b]; a,b=b,nbrs[(nbrs.index(a)-1)%len(nbrs)]
            faces.append(tuple(face))
    return p,faces
def dual_mesh(m):
    p,faces=m; q=[]
    for face in faces:
        a,b,c=p[list(face)[:3]]
        v=np.cross(b-a,c-a)
        if v@a<0:v=-v
        q.append(v/(v@a))
    q=A(q,float); dfaces=[]
    for i in range(len(p)):
        inc=[fi for fi,f in enumerate(faces) if i in f]
        n=unit(p[i]); u=unit(q[inc[0]]-(q[inc[0]]@n)*n); v=np.cross(n,u)
        inc.sort(key=lambda fi:np.arctan2(q[fi]@v,q[fi]@u))
        dfaces.append(tuple(inc))
    return q,dfaces
def trunc(m,t=1/3):
    p,f=m
    d=min(norm(a-b) for a,b in combinations(p,2))
    return hull([a*(1-t)+b*t for a,b in permutations(p,2) if norm(a-b)<d+1e-6])
def top(n):
    p=ring(n,-.78)+ring(n,.78)+[[0,0,-1.57]]
    return A(p),[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))]+[(i,(i+1)%n,2*n) for i in range(n)]
def half_stick(length=3.8,r=0.58,segs=5):
    """Semi-cylindrical casting stick (flat face at z=0, arched back on +z)."""
    profile=[[-r,0.0]]+[[r*math.cos(math.pi*(1-k/segs)),r*math.sin(math.pi*(1-k/segs))] for k in range(1,segs)]+[[r,0.0]]
    m=len(profile); h=length/2
    p=[[x,-h,z] for x,z in profile]+[[x,h,z] for x,z in profile]
    f=[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]
    for i in range(m):
        j=(i+1)%m
        f.append((i,j,m+j,m+i))
    return A(p),f
def tablet(lx=2.3,ly=0.86,lz=0.22):
    """Rectangular divination tablet (Hakata)."""
    return hull(list(product([-lx/2,lx/2],[-ly/2,ly/2],[-lz/2,lz/2])))
def dome_oval(rx=1.35,ry=0.88,hz=0.62,n=10):
    """Faceted ovoid dome with flat bottom (Cowrie, Opele, Obi)."""
    pts=[]
    for k in range(n):
        a=2*math.pi*k/n
        pts.append([rx*math.cos(a),ry*math.sin(a),0.0])
        pts.append([0.72*rx*math.cos(a+math.pi/n),0.72*ry*math.sin(a+math.pi/n),0.72*hz])
    pts.append([0.0,0.0,hz])
    return hull(pts)
def lens_seed(rx=1.25,ry=0.82,hz=0.34,n=10):
    """Biconvex oval seed/bean/pit (Patolli, Peachpit)."""
    pts=[]
    for k in range(n):
        a=2*math.pi*k/n
        pts.append([rx*math.cos(a),ry*math.sin(a),0.0])
        pts.append([0.55*rx*math.cos(a),0.55*ry*math.sin(a),hz])
        pts.append([0.55*rx*math.cos(a),0.55*ry*math.sin(a),-hz])
    return hull(pts)
def knucklebone(lx=1.65,ly=0.92,lz=0.58):
    """Stylized low-poly astragalus (tali) with 2 broad and 2 narrow long faces."""
    pts=[]
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                pts.append([sx*lx*0.76,sy*ly*0.5,sz*lz*0.5])
                pts.append([sx*lx*0.98,sy*ly*0.36,sz*lz*0.34])
    return hull(pts)
def mesh(m):
    p,fs=m
    out=[]
    for ids in fs:
        ids=A(ids,int)
        vs=p[ids]
        c=vs.mean(0)
        normal=unit(np.cross(vs[1]-vs[0],vs[2]-vs[0]))
        if normal@(c-p.mean(0))<0:normal=-normal
        assert max(abs((vs-c)@normal))<1e-6 and max((p-c)@normal)<1e-6
        u=unit(vs[0]-c)
        v=np.cross(normal,u)
        ids=ids[np.argsort(np.arctan2((vs-c)@v,(vs-c)@u))]
        vs=p[ids]
        edges=np.roll(vs,-1,axis=0)-vs
        # Prefer a horizontal edge below the centre.
        u=unit(max(edges,key=lambda e:round(norm(e),6)+.001*np.cross(normal,unit(e))[2]))
        v=np.cross(normal,u)
        xy=(vs-c)@A([u,v]).T
        out.append(dict(ids=ids.tolist(),c=c,u=u,v=v,n=normal,xy=xy,marks=[]))
    edges=[tuple(sorted((a,b))) for f in out for a,b in zip(f['ids'],f['ids'][1:]+f['ids'][:1])]
    assert all(edges.count(e)==2 for e in edges) and len(p)-len(set(edges))+len(fs)==2
    return out
def mark(f,s,x=0,y=0,w=None,h=None,a=0):
    if not s:return
    q=f['xy']
    r=min(abs(b[0]*c[1]-b[1]*c[0])/norm(b-c) for b,c in zip(q,np.roll(q,1,axis=0)))
    if w is None:
        w=1.50*r
        h=1.25*r
    f['marks'].append([str(s),x,y,w,h,a])
def pair(fs):
    vals=[0]*len(fs)
    x=1
    for i,f in enumerate(fs):
        if vals[i]:continue
        j=np.argmin([g['n']@f['n'] for g in fs])
        if fs[j]['n']@f['n']>-.999999:return list(range(1,len(fs)+1))
        vals[i],vals[j]=x,len(fs)+1-x
        x+=1
    return vals
catalog=[]
def add(id,name,m,n,rule,kind='normal',note='',source='G',words=None):
    fs=mesh(m)
    live=[f for f in fs if (kind not in ['bar','top'] or len(f['ids'])==4 and abs(f['n'][2])<.01) and (kind!='coin' or len(f['ids'])>4) and (kind!='cut4' or len(f['ids'])==3) and (kind!='cut8' or len(f['ids'])==6)]
    vals=pair(live)
    for i,f in enumerate(live):
        val=(vals[i]-1)%n+1
        if kind=='tetra':
            for j,q in zip(f['ids'],f['xy']):
                mark(f,j+1,*(.51*q),.43,.44,math.atan2(-q[0],q[1]))
        elif kind=='bar':
            b=math.sin(math.pi/n)
            for label in [i+1,(i+1)%n+1]:
                sign=np.sign(f['xy'][f['ids'].index(label-1),1])
                mark(f,label,0,sign*b*.48,1.35*b,.68*b)
        elif kind=='top':
            s=words[i] if words else str(i+1)
            angle=math.atan2(-f['u'][2],f['v'][2])
            w=1.68*math.sin(math.pi/n)
            for j,line in enumerate(s.split('/')):
                dy=(len(s.split('/'))-1-2*j)*.275
                mark(f,line,-math.sin(angle)*dy,math.cos(angle)*dy,w,1.02 if '/' not in s else .43,angle)
        elif words:mark(f,words[val-1])
        elif kind=='cut4':mark(f,i+1)
        else:
            mark(f,val)
            if len(f['ids'])==3 and n>=16:
                # Align the text with the short edge of an elongated triangle.
                q=f['xy']; k=np.argmin(norm(np.roll(q,-1,axis=0)-q,axis=1))
                b,c=q[k],q[(k+1)%3]
                if norm(c-b)<.8*max(norm(q-np.roll(q,1,axis=0),axis=1)):
                    f['marks']=[]
                    mark(f,val,*((b+c)*.12),norm(c-b)*.6,min(.32,norm(c-b)*.54),math.atan2(*(c-b)[::-1]))
    parts=[fs]
    if kind=='top':
        shaft=mesh(prism(8,.48,.17))
        for f in shaft:f['c'][2]+=1.26
        parts.append(shaft)
    catalog.append(dict(id=id,name=name,n=n,rule=rule,note=note,source=source,parts=parts,kind=kind))
sign=[-1,1]
cube=hull(list(product(sign,repeat=3)))
tet=hull([p for p in cube[0] if np.prod(p)>0])
octa=dual(cube)
phi=(1+5**.5)/2
ico=hull([np.roll([0,a,b*phi],i) for a,b in product(sign,repeat=2) for i in range(3)])
dode=dual(ico)
rh30=dual(trunc(ico,.5))
del24=dual(hull([np.roll([a,b,c*(1+2**.5)],i) for a,b,c in product(sign,repeat=3) for i in range(3)]))
d_ico=min(norm(a-b) for a,b in combinations(ico[0],2))
trunc_ico=archimedean([a*(2/3)+b*(1/3) for a,b in permutations(ico[0],2) if norm(a-b)<d_ico+1e-6])
cat48=dual_mesh(archimedean([list(p) for s in product(sign,repeat=3) for p in permutations([s[0]*1,s[1]*(1+2**.5),s[2]*(1+2*2**.5)])]))
cat60=dual_mesh(archimedean(signed_even((1,1,phi**3))+signed_even((phi**2,phi,2*phi))+signed_even((2+phi,0,phi**2))))
cat120=dual_mesh(archimedean(signed_even((1/phi,1/phi,3+phi))+signed_even((2/phi,phi,1+2*phi))+signed_even((1/phi,phi**2,-1+3*phi))+signed_even((2*phi-1,2,2+phi))+signed_even((phi,3,2*phi))))
basic={4:('Tetraedro regular',tet),6:('Cubo',cube),8:('Octaedro regular',octa),12:('Dodecaedro regular',dode),20:('Icosaedro regular',ico),24:('Icositetraedro deltoidal',del24),30:('Triacontaedro rômbico',rh30),32:('Icosaedro truncado',trunc_ico),48:('Octaedro disdyakis',cat48),60:('Hexecontaedro deltoidal',cat60),120:('Triacontaedro disdyakis',cat120)}
for n in [*range(2,31),32,36,48,50,60,100,120]:
    key='d'+str(n)
    if n==2:add(key,'Ficha de 12 lados',prism(12,.105),2,'Leia a base superior. Relance se parar na borda.','coin','Prisma fino com duas bases inscritas.','P')
    elif n in basic:
        name,m=basic[n]
        note='Poliedro arquimediano (12 pentágonos e 20 hexágonos).' if n==32 else 'Sólido de Catalan (isoedro).' if n in (24,30,48,60,120) else 'Isoedro.'
        add(key,name,m,n,'Leia o valor repetido junto ao vértice superior.' if n==4 else 'Leia a face superior.','tetra' if n==4 else 'normal',note,'L' if n in (24,48,60,120) else 'A')
    elif n%2:
        add(key,f'Prisma de {n} lados com pontas',prism(n,1.9,1,.63),n,'Leia o par de números iguais junto à aresta superior.','bar','Duas pontas piramidais. Cada resultado aparece nas duas faces vizinhas da aresta.','P')
    else:
        k=n//2
        add(key,f'Trapezoedro de ordem {k}' if k%2 else f'Bipirâmide de base {k}-gonal',trap(k) if k%2 else bip(k),n,'Leia a face superior.',note='Isoedro teórico de faces estreitas. Amplie para ler.' if n==100 else 'Isoedro com faces opostas paralelas.',source='A' if n in (10,14,16,18) else 'G')
add('d4t','Tetraedro truncado',trunc(tet),4,'Leia o triângulo superior. Relance se o apoio for triangular.','cut4','Quatro triângulos inscritos e quatro hexágonos de apoio.','L')
add('d8t','Octaedro truncado',trunc(octa),8,'Leia o hexágono superior. Relance se o apoio for quadrado.','cut8','Oito hexágonos inscritos e seis quadrados auxiliares.','L')
add('d12r','Dodecaedro rômbico',dual(trunc(cube,.5)),12,'Leia o losango superior.',source='L')
add('d24t','Hexaedro tetrakis',dual(trunc(octa)),24,'Leia o triângulo superior.',source='L')
add('d6t','Cubo truncado',trunc(cube,1/(2+2**.5)),6,'Leia o octógono superior. Relance nos triângulos.','cubeCut','Truncamento uniforme do cubo.','P')
for f in catalog[-1]['parts'][0]:f['marks']=[]
for f,i in zip((g for g in catalog[-1]['parts'][0] if len(g['ids'])==8),pair([g for g in catalog[-1]['parts'][0] if len(g['ids'])==8])):mark(f,i)
for n in (2,3,5,7,9,11,13,15,17,19,21,23,25,27,29):
    m=cube if n<4 else trap(n)
    add(f'd{n}r','Cubo com repetições' if n<4 else f'Trapezoedro de ordem {n}',m,n,'Leia a face superior.',note=f'Cada valor ocorre {len(m[1])//n} vezes no isoedro.',source='G')
for id,name,words,src in [
    ('pontos','Pontos clássicos',['@'+str(i) for i in range(1,7)],'A'),
    ('cores','Seis cores',['#dc4353','#208562','#3476c7','#774caa','#f29328','#efc52e'],'P'),
    ('fate','Fate / Fudge',['+','−','','+','−',''],'F'),
    ('pomar','Pomar • cores e figuras',['#e44642','#4d934d','#ecbd28','#33569e','basket','bird'],'H'),
    ('backgammon','Cubo dobrador (Backgammon)',['2','4','8','16','32','64'],'A'),
    ('poker','Dado de pôquer',['9','10','J','Q','K','A'],'A'),
]:
    add(id,name,cube,6 if id!='fate' else 3,'Leia o símbolo ou a cor da face superior.',words=words,source=src,note='Arte original. A posição relativa dos símbolos é ilustrativa.')
add('d100t','Decaedro de dezenas (percentil)',trap(5),10,'Combine com d10 para ler de 01 a 100.',words=['00','10','20','30','40','50','60','70','80','90'],source='A',note='Isoedro de dezenas para par de percentil.')
add('piao','Pião de oito faces',top(8),8,'Leia a lateral voltada para cima.','top',source='P')
add('pirinola','Pirinola',top(6),6,'Execute a ação indicada.','top',source='T',words=['PONHA/1','TIRE/1','PONHA/2','TIRE/2','TIRE/TUDO','TODOS/PÕEM'])
add('rapa','Rapa tradicional',top(4),4,'Leia a letra superior (Rapa, Arrecada, Põe, Arrecada).','top',source='P',words=['R','A','P','A'])
add('teetotum6','Teetotum de seis faces',top(6),6,'Leia o número da lateral superior.','top',source='A')
add('teetotum8','Teetotum de oito faces',top(8),8,'Execute a ação indicada na lateral superior.','top',source='A',words=['TAKE/ALL','HALF','NOTHING','PUT/1','TAKE/1','PUT/2','TAKE/2','ALL/PUT'])
for id,title,w in [('dreidel','Letras hebraicas',list('נגהש')),('acoes','Ações em português',['PASSE','PEGUE/TUDO','PEGUE/METADE','PONHA/1']),('frase','Frase em português',['UM/MILAGRE','GRANDE','ACONTECEU','LÁ']),('israel','Variante israelense',list('נגהפ'))]:
    add(id,'Dreidel • '+title,top(4),4,'Leia a lateral superior. A haste é uma peça separada.','top','Nun, guímel, hê e '+('pê.' if id=='israel' else 'shin.'),'D',w)
# --- Round 3 (v0.1.3): Historical polyhedral/convex GNFAs ---
def add_ur(id,name,marked_verts,note):
    fs=mesh(tet)
    for f in fs:
        for vid,q in zip(f['ids'],f['xy']):
            if vid in marked_verts:
                mark(f,'ur_tip',*(.66*q),.28,.28,0)
    catalog.append(dict(id=id,name=name,n=2,rule='Leia se o vértice superior está marcado (1) ou liso (0).',note=note,source='A',parts=[fs],kind='ur',marked_verts=marked_verts))
add_ur('ur','Dado do Jogo Real de Ur (2 pontas)',[0,1],'Tetraedro D2 prático (p=1/2). Jogado em conjunto de 4.')
add_ur('ur1','Tetraedro de 1 ponta marcada',[0],'Tetraedro binário assimétrico (p=1/4).')
def add_long(id,name,m,labels,rule,note):
    fs=mesh(m)
    sides=[f for f in fs if len(f['ids'])==4 and abs(f['n'][2])<.01]
    for f,lbl in zip(sides,labels):
        mark(f,lbl,0,0,0.68,0.68,0)
    catalog.append(dict(id=id,name=name,n=len(labels),rule=rule,note=note,source='A',parts=[fs],kind='long'))
add_long('pachisi','Dado longo de Pachisi (Pāśā)',prism(4,2.0,0.55,0.42),['@1','@2','@5','@6'],'Leia a face longa superior (1, 2, 5 ou 6).','Prisma quadrangular alongado com pontas piramidais.')
add_long('daldos','Dado longo de Daldøs',prism(4,1.85,0.55,0.45),['A','II','III','IIII'],'Leia a face longa superior (A, II, III ou IIII).','Dado longo escandinavo de quatro lados.')
def add_stick(id,name,length,r,back_sym,flat_sym,note):
    fs=mesh(half_stick(length,r,5))
    for f in fs:
        if f['n'][2]<-0.95 and flat_sym:
            mark(f,flat_sym,0,0,0.55,0.55,0)
        elif f['n'][2]>0.75 and back_sym:
            for dy in (-0.9,0,0.9):
                mark(f,back_sym,0,dy,0.34,0.34,0)
    catalog.append(dict(id=id,name=name,n=2,rule='Face plana para cima = 1; dorso curvo para cima = 0.',note=note,source='A',parts=[fs],kind='stick'))
add_stick('senet','Meia-vareta de Senet',4.2,0.52,'stick_bar',None,'Vareta binária egípcia semi-cilíndrica.')
add_stick('yut','Bastão de Yut (Yutnori)',3.5,0.66,'yut_x',None,'Bastão semi-cilíndrico coreano com cruzes no dorso.')
add_stick('yutb','Bastão de Yut (Baek-do)',3.5,0.66,'yut_x','−','Variante de Yut com marcação de passo atrás (baek-do) na face plana.')
for idx,(hid,hname,hsym) in enumerate([('hakata1','Hakata • Chitokwadzima','hakata_chito'),('hakata2','Hakata • Chirume','hakata_chirume'),('hakata3','Hakata • Kwami','hakata_kwami'),('hakata4','Hakata • Nokwara','hakata_nokwara')],1):
    fs=mesh(tablet(2.3,0.86,0.22))
    for f in fs:
        if f['n'][2]>0.95:
            mark(f,hsym,0,0,0.72,1.65,math.pi/2)
    catalog.append(dict(id=hid,name=hname,n=2,rule='Face entalhada para cima = 1; dorso liso = 0.',note='Tablete divinatório tradicional da África Austral (1 de 4).',source='A',parts=[fs],kind='tablet'))
# --- Round 4 (v0.2.0): Organic & chained historical GNFAs ---
def add_organic_binary(id,name,m,up_sym,rule,note,sym_w=1.4,sym_h=0.9):
    fs=mesh(m)
    flat=min(fs,key=lambda f:f['n'][2])
    mark(flat,up_sym,0,0,sym_w,sym_h,0)
    catalog.append(dict(id=id,name=name,n=2,rule=rule,note=note,source='A',parts=[fs],kind='organic'))
add_organic_binary('cowrie','Búzio (Cowrie shell)',dome_oval(1.42,0.90,0.68,10),'cowrie_slit','Boca/fenda para cima = 1; dorso liso = 0.','Concha estilizada usada em Pachisi, Chauka Bara e Merindilogun.',1.65,0.62)
add_organic_binary('patolli','Feijão de Patolli',lens_seed(1.32,0.82,0.34,10),'patolli_hole','Face perfurada para cima = 1; lisa = 0.','Semente achatada mesoamericana com furo marcado em uma face.',0.58,0.58)
add_organic_binary('peachpit','Caroço de Hubbub / Bowl Game',lens_seed(1.25,0.86,0.36,10),'peach_mark','Face pintada para cima = 1; natural = 0.','Semente/caroço de duas faces contrastantes.',0.72,0.72)
add_organic_binary('obi','Gomo de Obi (Noz-de-cola)',dome_oval(1.36,0.82,0.64,8),'obi_cleft','Face interna aberta = 1; casca externa fechada = 0.','Um dos 4 gomos de noz-de-cola no lançamento tradicional.',0.52,1.15)
add_organic_binary('opele','Casca de Opele (Ifá)',dome_oval(1.22,0.94,0.52,10),'opele_open','Casca aberta = 1; fechada = 0. Use \\OpeleThreeD{8-bit} para a corrente completa.','Meia-casca da corrente divinatória de Ifá (256 Odù).',1.05,1.05)
# Astragalus (tali): 4 non-equiprobable faces (broad: 3, 4; narrow: 1, 6)
fs_ast=mesh(knucklebone())
for f in fs_ast:
    if f['n'][2]>0.95: mark(f,'3',0,0,0.65,0.65,0)
    elif f['n'][2]<-0.95: mark(f,'4',0,0,0.65,0.65,0)
    elif f['n'][1]>0.95: mark(f,'1',0,0,0.48,0.48,0)
    elif f['n'][1]<-0.95: mark(f,'6',0,0,0.48,0.48,0)
catalog.append(dict(id='astragalus',name='Astrágalo (Tali)',n=4,rule='Faces largas valem 3 e 4 (~40% cada); faces estreitas valem 1 e 6 (~10% cada).',note='GNFA não-equiprovável clássico greco-romano (malha low-poly).',source='A',parts=[fs_ast],kind='astragalus'))
def pose_for_hits(model,hits,view='typical'):
    f,marking=hits[0]
    kind=model['kind']
    if kind in ('bar','tetra'):
        up=unit(sum(face['n'] for face,_ in hits))
    else:
        up=f['n']
    if kind=='tetra':
        right=unit(np.cross(up,f['n']))
    elif kind=='top':
        up=A([0.,0.,1.])
        right=unit(np.cross(up,f['n']))
    else:
        angle=marking[-1]
        right=math.cos(angle)*f['u']+math.sin(angle)*f['v']
        right=unit(right-(right@up)*up)
    elevation,turn={'bar':(max(30,180/model['n']+14),11),'tetra':(14,55),'coin':(40,0)}.get(kind,(37,18))
    if model['id']=='d100':elevation,turn=33,12
    if model['id']=='d4t':elevation,turn=33,57
    if model['id']=='d8':elevation,turn=32,29
    if model['id'] in ('d10','d100t'):elevation,turn=41,24
    if model['id'] in ('d12','d20','d30','d32','d48','d60','d120'):elevation,turn=36,13
    if model['id'] in ('d6','pontos','d2r','d3r','d6t','backgammon','poker'):turn=29
    if kind=='top':elevation,turn=15,28
    if model['id'] in ('cores','pomar','fate'):turn=29
    choices={'typical':(elevation,turn),'reading':(64,0),
             'isometric':(math.degrees(math.asin(1/math.sqrt(3))),45),
             'front':(0,0),'back':(0,180),'top':(90,0),'bottom':(-90,0),
             'left':(0,90),'right':(0,-90)}
    if kind=='tetra':choices['reading']=(23,0)
    if kind=='bar':choices['reading']=(78,0)
    if kind=='top':choices['reading']=(0,0)
    elevation,turn=choices[view]
    basis=A([right,np.cross(up,right),up])
    t,b=map(math.radians,[turn,elevation-90])
    R=A([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@A([
        [math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]])@basis
    y=math.asin(np.clip(-R[2,0],-1,1))
    if abs(math.cos(y))>1e-7:
        x,z=math.atan2(R[2,1],R[2,2]),math.atan2(R[1,0],R[0,0])
    else:
        x,z=math.atan2(-R[1,2],R[1,1]),0
    return [round(math.degrees(q),6) for q in (x,y,z)]

def standard_pose(model,view):
    """Map the maximum reading to world +Z, then tilt the camera about X."""
    if not (model['id'].startswith('d') and model['id'][1].isdigit()) and model['id'] not in ('pontos','backgammon','poker'):
        up=A([0.,0.,1.])
        right=A([1.,0.,0.])
        if model['kind']=='top':
            front=model['parts'][0][0]['n']
            right=unit(np.cross(up,front))
        kind=model['kind']
        elevation,turn={'bar':(max(30,180/model['n']+14),11),'tetra':(14,55),'coin':(40,0)}.get(kind,(37,18))
        if kind=='top':elevation,turn=15,28
        if model['id'] in ('cores','pomar','fate'):turn=29
        choices={'typical':(elevation,turn),'reading':(64,0),
                 'isometric':(math.degrees(math.asin(1/math.sqrt(3))),45),
                 'front':(0,0),'back':(0,180),'top':(90,0),'bottom':(-90,0),
                 'left':(0,90),'right':(0,-90)}
        if kind=='top':choices['reading']=(0,0)
        elevation,turn=choices[view]
        basis=A([right,np.cross(up,right),up])
        t,b=map(math.radians,[turn,elevation-90])
        R=A([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@A([
            [math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]])@basis
        y=math.asin(np.clip(-R[2,0],-1,1))
        if abs(math.cos(y))>1e-7:
            x,z=math.atan2(R[2,1],R[2,2]),math.atan2(R[1,0],R[0,0])
        else:
            x,z=math.atan2(-R[1,2],R[1,1]),0
        return [round(math.degrees(q),6) for q in (x,y,z)]
    faces=model['parts'][0]
    if model['id']=='d100t':target='90'
    elif model['id']=='backgammon':target='64'
    elif model['id']=='poker':target='A'
    else:target=('@' if model['id']=='pontos' else '')+str(model['n'])
    hits=[(face,mark) for face in faces for mark in face['marks'] if mark[0]==target]
    return pose_for_hits(model,hits,view)

def pose_from_axes(up,right,elevation,turn):
    basis=A([right,np.cross(up,right),up])
    t,b=map(math.radians,[turn,elevation-90])
    R=A([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@A([
        [math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]])@basis
    y=math.asin(np.clip(-R[2,0],-1,1))
    if abs(math.cos(y))>1e-7:
        x,z=math.atan2(R[2,1],R[2,2]),math.atan2(R[1,0],R[0,0])
    else:
        x,z=math.atan2(-R[1,2],R[1,1]),0
    return [round(math.degrees(q),6) for q in (x,y,z)]

def result_poses(model):
    faces=model['parts'][0]
    kind=model['kind']
    res={}
    if kind=='ur':
        mv=model['marked_verts']
        for val,vid in [('1',mv[0]),('0',[v for v in range(4) if v not in mv][0])]:
            inc=[f for f in faces if vid in f['ids']]
            up=unit(sum(f['n'] for f in inc))
            right=unit(np.cross(up,inc[0]['n']))
            res[val]=pose_from_axes(up,right,14,55)
        return res
    if kind in ('stick','tablet','organic'):
        up1=A([0.,0.,-1.]) if kind in ('stick','organic') else A([0.,0.,1.])
        up0=-up1
        res['1']=pose_from_axes(up1,A([1.,0.,0.]),38,24)
        res['0']=pose_from_axes(up0,A([1.,0.,0.]),38,24)
        return res
    by_label={}
    for face in faces:
        if not face['marks']:continue
        lbl=face['marks'][0][0]
        if lbl.startswith('@'):lbl=lbl[1:]
        if lbl.startswith('#'):continue
        key=lbl.replace('−','-')
        if key.isascii() and all(c.isalnum() or c in '+-' for c in key):
            by_label.setdefault(key,[]).append((face,face['marks'][0]))
        if kind=='tetra':
            for mk in face['marks']:
                by_label.setdefault(mk[0],[]).append((face,mk))
    for k,hits in by_label.items():
        res[k]=pose_for_hits(model,hits,'typical')
    return res

for m in catalog:
    m['views']={v:standard_pose(m,v) for v in 'typical reading isometric top front right left back bottom'.split()}
    m['results']=result_poses(m)
    m['pose']=m['views']['typical']

def default(o):
    if isinstance(o,np.ndarray):return o.round(8).tolist()
    return o.item()
Path('models.json').write_text(json.dumps(catalog,default=default,ensure_ascii=False,separators=(',',':')),encoding='utf8')
print(len(catalog),'modelos')
