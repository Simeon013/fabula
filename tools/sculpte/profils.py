"""Têtes de profil dessinées à la main, pixel par pixel, posées sur les corps sculptés.
La 3D donne de beaux gestes, mais pas un beau visage en 10 pixels : front, nez, lèvres, oreille, cheveux se dessinent.
Deux tailles : « g » (portrait, 132 px) et « p » (carte, 80 px). Regard vers la droite. Le contour noir est ajouté tout seul.
Lettres : k h H g G cheveux, du bord sombre au reflet ; b B barbe ; 0-5 peau ; e œil ; w blanc cassé ; s sourcil ; l L lèvres ; R r perles rouges ; C c perles crème ;
A-F étoffe d'or (sauf C) ; Y or ; M métal. « ancre » : (colonne, ligne) de l'oreille."""
import numpy as np
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
BASE=dict(k='140c13',h='20171a',H='34292a',g='4c3f3e',G='6d5b57',b='1b1218',B='35272e',e='0c0709',w='9c8573',s='1a0f11',l='6e2f2c',L='93473d',R='c22a2c',r='7c1722',C='efe2c8',c='b5a48e',Y='f2bd45',y='a86a1c',
    q='4c280f',Q='7f4a14',a='b4741d',A='dba035',E='f3cd66',F='ffeeb0',M='9aa3ae',T='2bb591')
PEAUX=dict(sombre='1d0c0e 3c1c19 5a2d23 78402e 965941 b77c57',brun='280f12 4e2520 743c2c 95533a b4714a d59a6b')
TETES=dict(
 ogun=dict(peau='sombre',g=(5,8,"""
....kHHHk.....
..kHHgGGHHk...
.kHgHGgGgHHk..
.HgHgHgHgHHh..
kHHgHgHgHHh34.
kHHHgHHHhh334.
khHHhHHhh3333.
khhHhhhh32111.
.khhh44h33we3.
.kkhh42h333333
..kkh32b33333.
....222bb3bbb.
....122bBbb2b.
.....12bBbbbb.
.......bbbbb..
"""),p=(3,5,"""
..HgGH...
.HgHgHk..
kHgHgHh3.
kHHgHh33.
khhhh211.
.kh4h3we.
..k2h3333
...2bb33.
...1bBbb.
....bbb..
""")),
 shango=dict(peau='sombre',g=(7,10,"""
.....kHgHk.....
....kHgGgHk....
....hHgHGHh....
.....khHhk.....
....kHhHrCRCY..
...HgHrCRCRrCY.
..kHrCRCRcRcRr.
.kHgCRcRrHh333.
.HgHhrhHhh3334.
kgHHgHhHh32111.
hHgHhgk44h3we3.
HgHhHgk42h33333
kHgHgHhYhb3333.
hHgHhgHhbB3bbb.
HgHhHgHhbBbb2b.
kHgHgHkbBbBbbb.
hHHgHhk.bbBbBb.
.kHhHk...bbbb..
..kHk..........
"""),p=(4,7,"""
...HgH....
...hHgh...
...HrCRCY.
.HrCRCRrC.
.gHRrHh33.
kHgHhH333.
HgHhHh211.
kHgHY43we.
HgHhgh3333
kHgHhbb33.
HhHgkbBbb.
.kHh..bbb.
..k.......
""")),
 oshun=dict(peau='brun',g=(7,10,"""
..aAEAa.......
.AEFFEEAa.....
aEFFEAaAEAa...
AEFEAaQaEEAa..
aEEAaQaAEFEAa.
QaEAaQaAEFEAQ.
qQaAaQaAEEAaQ.
.qQaAaQaAa333.
..qQaAaQQ3334.
...kqQaQh2111.
....khh4h3we3.
.....kh4233333
......2Y23333.
......1Yy3332.
........23333.
"""),p=(4,7,"""
.aEAa....
aEFEAEa..
AEFAaEEa.
aEAaQAEQ.
qaAaQAa3.
..qQaQ33.
...qh211.
....43we.
....Y3333
.....333.
"""),face=(4,6,"""
..aAEAa..
.aAEFEAa.
aEAaEFEAa
.QaAEFAQ.
..QaAaQ..
..h334h..
..hs3sh..
..Y333Y..
...3l3...
...232...
"""),dos=(4,6,"""
..aAEAa..
.aAEFEAa.
aEFAaAEEa
.QaAEFAQ.
..QAEaQ..
..hhhhh..
..hhhhh..
...333...
...232...
""")))
def grille(t):
    L=[l for l in t.strip('\n').split('\n')];n=max(map(len,L));return [l.replace(' ','').ljust(n,'.') for l in L]
def poser(im,Z,X,pj,k,big):
    """Pose la tête sur l'image d'un corps. Ce qui est nettement devant (arme, bras, miroir) reste devant."""
    f=X.Rh@np.array([1.,0,0]);T=TETES[k];v='g' if big else 'p'
    if 'face' in T and not big and abs(f[0])<.4:v='face' if f[2]>0 else 'dos'
    cx,cy,t=T[v];L=grille(t);P=[hx(c) for c in PEAUX[T['peau']].split()];sz=len(im)
    u=X.Rh@np.array([0,1.,0]);sg=1 if f[0]>=0 else -1;a=np.arctan2(u[0],u[1])
    if abs(a)<.1:a=0
    ox,oy=pj(X.C0);px={}
    for j,l in enumerate(L):
        for i,ch in enumerate(l):
            if ch=='.':continue
            dx=(i-cx)*sg;dy=j-cy;dx-=int(round(np.tan(a)*dy));dy+=int(round(np.sin(a)*dx))
            px[(ox+dx,oy+dy)]=P[int(ch)] if ch.isdigit() else hx(BASE[ch])
    dev=lambda x,y:Z[y,x]>X.C0[2]+3.6
    ins=lambda x,y:0<=x<sz and 0<=y<sz
    for (x,y) in list(px): # trous laissés par l'inclinaison
        for q in((x+1,y),(x,y+1)):
            if q not in px and (2*q[0]-x,2*q[1]-y) in px:px[q]=px[(x,y)]
    pose=[]
    for (x,y),c in px.items():
        if ins(x,y) and not dev(x,y):im[y,x]=(*c,255);pose.append((x,y))
    P0=set(px);ombre={}
    for x,y in pose:
        for q,v in(((x+1,y),.6),((x-1,y),.6),((x,y-1),.6),((x,y+1),.3),((x,y+2),.72),((x,y+3),.86)): # sous le menton : trait sombre, puis cou dans l'ombre
            if q in P0 or not ins(*q):continue
            if not im[q[1],q[0],3]:
                if v in(.6,.3):im[q[1],q[0]]=(13,8,18,255)
            elif not dev(*q) and Z[q[1],q[0]]>-90:ombre[q]=min(v,ombre.get(q,1))
    for (x,y),v in ombre.items():im[y,x,:3]=(im[y,x,:3]*np.array([v,v**1.25,v**1.35])).astype(np.uint8)
    return pose
