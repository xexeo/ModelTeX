import importlib
from pathlib import Path
p=importlib.import_module('print')
p.doc=p.pdf.open('work/Atlas-3ddice.pdf')
p.header('GUIA    /    01','ModelTeX-3ddice    /    Guia do pacote')
t=p.txt
for i,(title,example,explain,key) in enumerate([
('Vista padrão',r'\DiceThreeD[width=35mm]{d20}','O identificador escolhe o sólido e suas inscrições.','d20'),
('Orientação em graus',r'\DiceThreeD[x=-45,y=22,z=10]{d10}','As rotações são aplicadas em X, depois Y e depois Z.','d10'),
('Cubo com cores',r'\DiceThreeD{cores}','O índice identifica a face geométrica, não o valor inscrito.','cores'),
('Sólido em branco',r'\DiceThreeD[blank]{d4t}','Para gerar o molde, use o comando DiceNet com a opção blank.','d4t'),
('Dreidel',r'\DiceThreeD{dreidel}   \DiceThreeD{acoes}','Use frase para a interpretação tradicional e israel para pê.','dreidel')]):
    y=150+i*132
    t(33,y-21,title,13,p.teal,True)
    p.pg.insert_text((33,y+4),example,fontname='cour',fontsize=9,color=p.col(p.dark))
    t(33,y+26,explain,9)
    p.view(next(m for m in p.models if m['id']==key),483,y,124,100,i==3,[-45,22,10] if i==1 else None)
    p.line((33,y+65),(562,y+65),color='B2CDCF')
t(33,784,'Os desenhos do guia são vistas de referência do gerador geométrico. O código exemplifica a API em teste.',9)
p.header('GUIA    /    02','Camadas, inscrições e montagem')
for i,(title,*lines) in enumerate([
('Instalação','Use o arquivo .sty e todos os .def do pacote no caminho do TeX. Carregue','\\usepackage{modeltex-3ddice}. O pacote requer TikZ e graphicx. A fonte .dtx','e o instalador .ins regeneram o estilo e os exemplos.'),
('Camadas','background define a base das faces. foreground controla contornos e inscrições.','hidden colore o verso. hidden lines e hidden faces são independentes e iniciam','desligados. hidden opacity ajusta a tinta de fundo do verso, por padrão 0,15.'),
('Paleta e inscrições','Use shading=false para cores chapadas ou monochrome para impressão. A chave','face drawings recebe pares índice={código TikZ}. A origem é o centro local da face.','Use transform shape nos nós. O conteúdo personalizado deve caber no polígono.'),
('Identificadores','Use d2 até d30 e d100. As variantes são d4t, d6t, d8t, d12r, d24t e dNr para N igual','a 2 ou ímpar entre 3 e 29. Cubos especiais usam pontos, cores, fate e pomar.','Piões usam piao, pirinola, dreidel, acoes, frase e israel.'),
('Impressão','As linhas sólidas indicam corte. Vinque as tracejadas e cole cada aba à borda com','o mesmo código. Imprima sólidos de muitas faces em papel maior. Um D100','em especial requer ampliação. Os modelos de papel não foram testados fisicamente.'),
('Escopo','Os desenhos são projeções ortográficas. Cada Dn inicia com n no topo. O D4 usa o','vértice superior e os prismas ímpares usam a aresta superior. O modelo de pião tem','dois sólidos, corpo e haste. Cada parte recebe sua própria planificação.')]):
    y=121+110*i;t(33,y,title,13,p.teal,True)
    for j,l in enumerate(lines):t(33,y+21+j*16,l,10)
p.header('GUIA    /    03','Vistas padronizadas')
t(33,100,'A vista típica privilegia a forma do dado. A vista de leitura dá destaque ao resultado.',10)
t(33,116,'O eixo vertical de cada dado aponta para o valor máximo. As seis vistas ortográficas usam esse referencial.',9)
for i,(key,name) in enumerate([('typical','Típica'),('reading','Leitura'),('isometric','Isométrica'),
                               ('front','Frontal'),('right','Direita'),('left','Esquerda'),
                               ('back','Posterior'),('top','Superior'),('bottom','Inferior')]):
    x=40+178*(i%3);y=150+157*(i//3)
    t(x,y,name,11,p.teal,True)
    t(x,y+15,'view='+key,9,p.grey)
    m=p.models[4]
    p.view(m,x+76,y+82,115,102,False,m['views'][key])
p.line((33,620),(562,620),color='B2CDCF')
t(33,647,'O que define o topo?',13,p.teal,True)
for i,(key,title) in enumerate([('d4','Vértice do D4'),('d7','Aresta do D7'),('d20','Face do D20')]):
    m=next(m for m in p.models if m['id']==key)
    p.view(m,118+i*177,706,146,88,False)
    t(73+i*177,771,title,10,p.dark,True)
p.doc.select([16,17,18]+list(range(16)))
for i,pg in enumerate(p.doc):
    pg.draw_rect(p.pdf.Rect(528,804,564,829),fill=(1,1,1),color=None)
    pg.insert_text((536,820),str(i+1).zfill(3),fontsize=9,fontname='hebo',color=p.col(p.teal))
p.doc.save('work/atlas-reference.pdf',garbage=3,deflate=True)
