"""Normaliza desenhos vetoriais no quadrado [-.5,.5]². Fonte DejaVu Sans Mono Bold."""
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
import os,json,math
from pathlib import Path
Path('work').mkdir(exist_ok=True)
font=TTFont(os.environ.get('DICE_FONT','C:/Windows/Fonts/DejaVuSansMono-Bold_0.ttf'))
glyph=font.getGlyphSet()
class Pen(BasePen):
    def _moveTo(self,p):self.ps.append([p])
    def _lineTo(self,p):self.ps[-1].append(p)
    def _qCurveToOne(self,q,r):
        p=self.ps[-1][-1]
        for i in range(1,6):
            t=i/5
            self._lineTo(tuple((1-t)**2*a+2*(1-t)*t*b+t*t*c for a,b,c in zip(p,q,r)))
    def _closePath(self):pass
def dot(x,y,r):
    return [(x+r*math.cos(i*math.pi/16),y+r*math.sin(i*math.pi/16)) for i in range(32)]
def shape(s):
    if s.startswith('@'):
        n=int(s[1])
        return [dot(x,y,.104) for x,y in ([(0,0)] if n%2 else [])+([(-.36,.36),(.36,-.36)] if n>=2 else [])+([(-.36,-.36),(.36,.36)] if n>=4 else [])+([(-.36,0),(.36,0)] if n==6 else [])]
    if s.startswith('#'):return [dot(0,0,.49)]
    if s=='basket':return [[(0,5),(2,0),(8,0),(10,5)],[(1,6),(3,9),(7,9),(9,6),(8,6),(6.5,8),(3.5,8),(2,6)]]
    if s=='bird':return [[(0,1),(2,3),(2,6),(3,8),(5,8),(6,6),(9,5),(6,4.8),(5,2),(4,1)],dot(4.4,6.7,.43)]
    if s=='ur_tip':return [dot(0,0,.46)]
    if s=='stick_bar':return [[(-4,-1),(4,-1),(4,1),(-4,1)]]
    if s=='yut_x':return [[(-3,-4),(-2,-4),(0,-1.3),(2,-4),(3,-4),(3,-3),(.8,0),(3,3),(3,4),(2,4),(0,1.3),(-2,4),(-3,4),(-3,3),(-.8,0),(-3,-3)]]
    if s=='hakata_chito':return [[(0,5),(4,2.5),(0,0),(-4,2.5)],[(0,4),(2.5,2.5),(0,1),(-2.5,2.5)],[(0,0),(4,-2.5),(0,-5),(-4,-2.5)],[(0,-1),(2.5,-2.5),(0,-4),(-2.5,-2.5)]]
    if s=='hakata_chirume':return [[(-0.7,-5),(0.7,-5),(0.7,5),(-0.7,5)],[(-4,3),(0,5),(4,3),(4,1.8),(0,3.8),(-4,1.8)],[(-4,-1),(0,1),(4,-1),(4,-2.2),(0,-0.2),(-4,-2.2)]]
    if s=='hakata_kwami':return [dot(0,2.6,1.9),dot(0,2.6,1.0),dot(0,-2.6,1.9),dot(0,-2.6,1.0)]
    if s=='hakata_nokwara':return [[(-4,3.5),(4,3.5),(4,2.2),(-4,2.2)],[(-4,0.6),(4,0.6),(4,-0.6),(-4,-0.6)],[(-4,-2.2),(4,-2.2),(4,-3.5),(-4,-3.5)]]
    if s=='cowrie_slit':
        # Central serrated slit of a cowrie shell mouth
        slit=[(-4.5,-0.45),(4.5,-0.45),(4.5,0.45),(-4.5,0.45)]
        teeth=[[(x,-1.6),(x+0.42,-1.6),(x+0.42,1.6),(x,1.6)] for x in (-3.4,-2.2,-1.0,0.2,1.4,2.6)]
        return [slit]+teeth
    if s=='patolli_hole':return [dot(0,0,2.2),dot(0,0,1.05)]
    if s=='peach_mark':return [dot(0,0,3.2)]
    if s=='obi_cleft':return [[(-0.35,-4.2),(0.35,-4.2),(0.35,4.2),(-0.35,4.2)],[(-1.8,0),(0,1.4),(1.8,0),(0,-1.4)]]
    if s=='opele_open':return [dot(0,0,3.8),dot(0,0,2.3)]
    heb={'נ':[[(2,10),(6,10),(7,0),(0,0),(0,2),(4.6,2),(4,8),(2,8)]],
    'ג':[[(2,10),(6,10),(7,0),(5,0),(4.6,3),(1,0),(0,2),(4.3,5),(4,8),(2,8)]],
    'ה':[[(0,10),(9,10),(9,0),(7,0),(7,8),(0,8)],[(0,6),(2,6),(2,0),(0,0)]],
    'ש':[[(0,10),(2,10),(3,5),(5,6),(5.5,10),(7.5,10),(7,5),(3.5,3),(4,2),(8,2),(10,4),(11,10),(13,10),(12,3),(9,0),(2,0)]],
    'פ':[[(0,10),(8,10),(10,8),(10,0),(0,0),(0,2),(8,2),(8,7),(7,8),(2,8),(2,6),(5,6),(5,4),(0,4)]]}
    if s in heb:return heb[s]
    paths=[]
    for i,c in enumerate(s):
        pen=Pen(glyph);pen.ps=[]
        glyph[font.getBestCmap()[ord(c)]].draw(pen)
        paths.extend([[(x+i*1233,y) for x,y in ps] for ps in pen.ps])
    if s in ['6','9']:paths.append([(170,-270),(1060,-270),(1060,-135),(170,-135)])
    return paths
def ink(s):
    paths=shape(s)
    x,y=zip(*sum(paths,[]));w=max(x)-min(x);h=max(y)-min(y)
    ratio=w/h
    if s in ['−','+']:ratio=1
    if s.startswith('@'):w=h=1
    elif s in ['−','+']:w=h=max(w,h)
    return [round(ratio,5),s if s.startswith('#') else '',[[[round((i-(max(x)+min(x))/2)/w,5),round((j-(max(y)+min(y))/2)/h,5)] for i,j in p] for p in paths]]
ms=json.loads(Path('models.json').read_text(encoding='utf8'))
keys=sorted({s[0] for m in ms for part in m['parts'] for f in part for s in f['marks']})
Path('ink.json').write_text(json.dumps({s:ink(s) for s in keys},ensure_ascii=False),encoding='utf8')
