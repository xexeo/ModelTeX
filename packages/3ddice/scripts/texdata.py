"""Compila as tabelas geométricas para uso em TeX sem execução externa."""
from print import *
out=Path('package');out.mkdir(exist_ok=True)
def export(name,t): (out/name).write_text(t+'\n',encoding='utf8')
def fmt(x):return str(round(float(x),6)).removesuffix('.0')
def vec(a):return ''.join('{'+fmt(q)+'}' for q in a)
def pt(p):return '('+','.join(map(fmt,p))+')'
def polygon(q):return '--'.join(map(pt,q))+'--cycle'
def cm(x,y,r,s,w,h):return 'cm={'+','.join(map(fmt,[r*w,s*w,-s*h,r*h]))+','+pt([x,y])+'}'
def scope(op,txt):return r'\begin{scope}['+op+']\n'+txt+'\n'+r'\end{scope}'
def art(f):
    t=''
    for s,x,y,w,h,a in f['marks']:
        index=list(ink).index(s)
        w=min(w,ink[s][0]*h);h=w/ink[s][0]
        t+=scope(cm(x,y,math.cos(a),math.sin(a),w,h),r'\csname mtdInk'+str(index)+r'\endcsname')+'\n'
    return t
code=[]
for i,(s,(ratio,color,paths)) in enumerate(ink.items()):
    if color:code.append(r'\definecolor{mtdC'+str(i)+'}{HTML}{'+color[1:]+'}')
    fill=r'\mtdPaint' if not color else r'\ifmtdmono black\else mtdC'+str(i)+r'\fi'
    code.append(r'\expandafter\def\csname mtdInk'+str(i)+r'\endcsname{\fill[even odd rule,fill='+fill+'] '+'\n'.join(polygon(p) for p in paths)+';}')
for m in models:
    id=m['id']
    x,y,z=pose(m)
    code.append(r'\expandafter\def\csname mtdPose'+id+r'\endcsname{x='+str(x)+',y='+str(y)+',z='+str(z)+'}')
    for label,(vx,vy,vz) in m['views'].items():
        code.append(r'\expandafter\def\csname mtdView'+id+'-'+label+r'\endcsname{\def\mtdVX{'+str(vx)+r'}\def\mtdVY{'+str(vy)+r'}\def\mtdVZ{'+str(vz)+'}}')
    for label,(vx,vy,vz) in m.get('results',{}).items():
        code.append(r'\expandafter\def\csname mtdRes'+id+'-'+label+r'\endcsname{\def\mtdVX{'+str(vx)+r'}\def\mtdVY{'+str(vy)+r'}\def\mtdVZ{'+str(vz)+'}}')
    parts=[];base=0
    for fs in m['parts']:
        part=[]
        for j,f in enumerate(fs,base+1):
            part.append(r'\mtdFace{'+str(j)+'}'+''.join('{'+vec(f[k])+'}' for k in ('u','v','c'))+'{'+polygon(f['xy'])+'}{'+art(f)+'}')
        parts.append(r'\mtdPart{'+'\n'.join(part)+'}');base+=len(fs)
    export('mtd-'+id+'.def',r'\mtdBody{'+parts[0]+'}{'+''.join(parts[1:])+'}')
    code2=[];offset=0;net_base=0
    for k,g in enumerate(nets[id]):
        fs=m['parts'][k]
        x,y,X,Y=g['box']
        body=[]
        for i,r,s,t,u in g['faces']:
            body.append(scope(cm(t,u,r,s,1,1),r'\mtdArt{'+str(net_base+i+1)+'}{'+art(fs[i])+'}'))
        for fold,p,q in g['lines']:
            body.append(r'\draw['+(r'densely dashed,draw=\mtdHidden' if fold else r'draw=\mtdFg')+'] '+pt(p)+'--'+pt(q)+';')
        for number,mid,a,h in g['labels']:
            body.append(r'\node[inner sep=0pt,text=\mtdHidden,rotate='+fmt(math.degrees(a))+'] at '+pt(mid)+r' {\resizebox{!}{'+fmt(.74*h)+r'cm}{\sffamily '+str(number)+'}};')
        code2.append(scope('shift={'+pt([offset-x,-y])+'}','\n'.join(body)))
        offset+=X-x+.4;net_base+=len(fs)
    export('net-'+id+'.def','\n'.join(code2))
export('modeltex-3ddice-ink.def','\n'.join(code))
