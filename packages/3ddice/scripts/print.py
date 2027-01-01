"""Gera cadernos A4 vetoriais e as vistas padrão."""
import pymupdf as pdf
import math,json
from pathlib import Path
Path('work').mkdir(exist_ok=True)
import numpy as np
from numpy import array as A
def read(name):return json.loads(Path(name+'.json').read_text(encoding='utf8'))
models=read('models');nets=read('nets');ink=read('ink')
def col(h):return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
dark='142F45';teal='00786D';grey='466377';pale='CEE6E1'
def txt(x,y,s,size=10,color=dark,b=False):
    pg.insert_text((x,y),s,fontname='hebo' if b else 'helv',fontsize=size,color=col(color))
def line(p,q,dash=False,color=dark,w=.54):
    pg.draw_line(tuple(p),tuple(q),color=col(color),width=w,dashes='[2 2] 0' if dash else None)
def path(shapes,fill,edge=None):
    pen=pg.new_shape()
    for points in shapes:
        pen.draw_polyline(points.tolist()+[points[0].tolist()])
    pen.finish(width=.52,fill=col(fill),color=col(edge) if edge else None,even_odd=True,lineJoin=1)
    pen.commit()
def rot(a):
    c,s=math.cos(a),math.sin(a)
    return A([[c,-s],[s,c]])
def pose(m):
    return [-66,13,78] if m['kind']=='bar' else ([-52,22,0] if m['kind']=='coin' else [-63,31,0])
def projection(m,angles=None):
    x,y,z=map(math.radians,angles or pose(m))
    R=np.eye(3)
    for a,pair in zip([x,y,z],[(1,2),(2,0),(0,1)]):
        T=np.eye(3);T[np.ix_(pair,pair)]=rot(a);R=T@R
    return R
def paint(f,B,c,blank):
    if blank:return
    for s,x,y,w,h,a in f['marks']:
        ratio,fill,paths=ink[s];w=min(w,h*ratio);h=w/ratio
        T=B@rot(a)@np.diag([w,h])
        path([A(p)@T.T+c+B@[x,y] for p in paths],fill[1:] or dark)
def view(m,x,y,W,H,blank=False,angles=None):
    R=projection(m,angles)
    pp=[]
    for part in m['parts']:
        for f in part:
            n=R@f['n']
            if n[2]<1.e-6:continue
            B=(R@A([f['u'],f['v']]).T)[:2];c=(R@f['c'])[:2]
            pp.append((f,B,c,n))
    v=np.vstack([A(f['xy'])@B.T+c for f,B,c,n in pp])
    L=np.diag([1,-1])*min(W/np.ptp(v[:,0]),H/np.ptp(v[:,1]))
    O=A([x,y])-L@((v.max(0)+v.min(0))/2)
    for f,B,c,n in pp:
        shade=max(0,n@A([-.48,.61,.62]))
        color=''.join('%02x'%int(a+(b-a)*shade) for a,b in zip([133,178,182],[250,251,240]))
        path([A(f['xy'])@(L@B).T+L@c+O],color,dark)
        paint(f,L@B,L@c+O,blank)
def header(section,title):
    global pg
    pg=doc.new_page(width=595.276,height=841.89)
    txt(33,34,'ModelTeX  /  3ddice',11,teal,True);txt(395,34,section,9,grey,True)
    line((33,45),(562,45),color='9DC3C0')
    txt(33,75,title,20,dark,True)
    line((33,801),(562,801),color='9DC3C0')
    txt(33,820,'MODEL TEX     /     GEOMETRIA DOS JOGOS                                   PROJEÇÃO ORTOGRÁFICA',8,grey,True)
    txt(536,820,str(len(doc)).zfill(3),9,teal,True)
def pages(m,blank):
    groups=nets[m['id']]
    for idx,g in enumerate(groups):
        fs=m['parts'][idx]
        header('MOLDES    /    '+('EM BRANCO' if blank else 'INSCRITOS'),m['id'].upper()+'   '+m['name'].replace('•','-')+('   / haste' if idx else ''))
        txt(33,96,'Corte nas linhas contínuas. Vinque nas tracejadas. Una bordas com números pequenos iguais.',10)
        txt(33,112,'Deixe as abas para dentro. Imprima em tamanho real. A barra de controle deve medir 30 mm.',9,grey)
        if len(groups)==2:txt(33,128,'Cole a base da haste no centro do tampo do pião. Os códigos recomeçam em cada peça.',9,teal)
        def fit(b):
            x,y,X,Y=b
            return max(min(513/(X-x),576/(Y-y)),min(576/(X-x),513/(Y-y)))
        scale=min(fit(z['box']) for z in groups)
        x,y,X,Y=g['box']
        A0=np.diag([scale,-scale])@rot(math.pi/2 if X-x>Y-y else 0)
        origin=A([297.6,434])-A0@[(x+X)/2,(y+Y)/2]
        for i,r,s,t,u in g['faces']:
            B=A0@A([[r,-s],[s,r]])
            paint(fs[i],B,origin+A0@[t,u],blank)
        for fold,p,q in g['lines']:line(origin+A0@p,origin+A0@q,fold,'558D97' if fold else dark,.45 if fold else .6)
        for number,mid,a,h in g['labels']:
            size=min(7,h*scale*1.12)
            if size<.5:continue
            center=origin+A0@mid
            v=A0@[math.cos(a),math.sin(a)]/scale
            M=pdf.Matrix(v[0],-v[1],v[1],v[0],0,0)
            loc=center+A([-pdf.get_text_length(str(number),fontsize=size)/2,.35*size])
            pg.insert_text(loc.tolist(),str(number),fontname='helv',fontsize=size,color=col('678791'),morph=(pdf.Point(*center),M))
        txt(33,749,m['rule'],10,dark,True)
        line((33,777),(33+30*72/25.4,777),w=1.2)
        for k in (0,30*72/25.4):line((33+k,773),(33+k,781))
        txt(130,780,'30 mm',9);txt(288,780,'Emendas finas exigem ampliação ou fita interna.',9,grey)
if __name__=='__main__':
    for blank in [False,True]:
        doc=pdf.open()
        for m in models:pages(m,blank)
        doc.save('work/Moldes-'+('Brancos' if blank else 'Inscritos')+'.pdf',deflate=True,garbage=3)
    doc=pdf.open()
    for i in range(0,len(models),4):
        header('ATLAS    /    '+str(len(models))+' MODELOS','Dados e piões   /   '+str(i+1).zfill(2)+' a '+str(i+4).zfill(2))
        for j,m in enumerate(models[i:i+4]):
            y=103+174*j
            txt(34,y,m['id'].upper(),12,teal,True)
            txt(118,y,m['name'].replace('•','-'),13,dark,True)
            txt(470,y,str(len(m['parts'][0]))+' faces   /   '+m['source'],9,grey)
            for k in (0,1):view(m,149+260*k,y+72,231,113,k==0)
            txt(34,y+148,m['rule'],9.5)
            line((34,y+158),(562,y+158),color='CBDDDD')
    header('ATLAS    /    LEITURA','Como interpretar os desenhos')
    sections=[('Resultados e faces','Dn indica n resultados possíveis. A coluna de faces conta as superfícies planas do corpo,','inclusive as auxiliares. A haste do pião é contada separadamente. Cada par mostra a mesma','orientação, primeiro sem inscrições e depois com as marcas.'),('A   /   Famílias geométricas','Alea Kybos, Shapes of Dice. Nos isoedros, simetrias levam qualquer face a qualquer outra.','A equiprobabilidade também depende da massa e das condições de lançamento. O D4 usa','três inscrições por face. Nos prismas ímpares, leia a aresta entre dois valores iguais.'),('G   /   Construções geométricas','Os modelos de ordem alta exploram famílias matemáticas. A bipirâmide D100 tem 100','triângulos muito estreitos. As alternativas Dnr usam repetições sobre faces equivalentes.','A numeração ilustra uma convenção e não reproduz um fabricante específico.'),('L   /   The Dice Lab      e      P   /   propostas','L identifica formas descritas em Dice Design. P identifica escolhas de projeto, como as','proporções dos prismas com pontas e o cubo truncado. O D4 e o D8 truncados admitem','apoios auxiliares. Combine antes da partida quando relançar.'),('F   /   Fate     H   /   Pomar     T   /   Pirinola','Fate usa dois sinais de cada tipo e duas faces vazias. O exemplo inspirado no Pomar usa','quatro cores, um cesto e uma ave, com arte própria. A pirinola traz seis instruções.','As versões de papel ilustram a geometria. Abas e cola alteram a distribuição de massa.'),('D   /   Dreidel','Nun, guímel, hê e shin indicam passar, pegar tudo, pegar metade e colocar uma peça.','As iniciais também evocam a frase Um grande milagre aconteceu lá. Em Israel, pê ocupa','o lugar de shin e indica aqui. Cada haste deve ser colada no centro do tampo.')]
    for j,(title,*lines) in enumerate(sections):
        y=120+j*110;txt(34,y,title,13,teal,True)
        for k,s in enumerate(lines):txt(34,y+22+k*15,s,10)
    doc.save('work/Atlas-3ddice.pdf',deflate=True,garbage=3)
