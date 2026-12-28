"""Têtes de profil dessinées à la main, pixel par pixel, posées sur les corps sculptés.
La 3D donne de beaux gestes, mais pas un beau visage en 10 pixels : front, nez, lèvres, oreille, cheveux se dessinent.
Deux tailles : « g » (portrait, 132 px) et « p » (carte, 80 px). Regard vers la droite. Le contour noir est ajouté tout seul.
Lettres : h H g cheveux ; b B barbe ; 0-5 peau ; e œil ; w blanc cassé ; s sourcil ; l L lèvres ; R r perles rouges ; C c perles crème ;
A-F étoffe d'or (sauf C) ; Y or ; M métal. « ancre » : (colonne, ligne) de l'oreille."""
import numpy as np
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
BASE=dict(h='120d12',H='251c20',g='43363a',b='140e12',B='2b2023',e='0c0709',w='bfa48e',s='1a0f11',l='6e2f2c',L='93473d',R='c22a2c',r='7c1722',C='efe2c8',c='b5a48e',Y='f2bd45',y='a86a1c',
    q='4c280f',Q='7f4a14',a='b4741d',A='dba035',E='f3cd66',F='ffeeb0',M='9aa3ae',T='2bb591')
PEAUX=dict(sombre='1d0c0e 3c1c19 5a2d23 78402e 965941 b77c57',brun='280f12 4e2520 743c2c 95533a b4714a d59a6b')
TETES=dict(
 ogun=dict(peau='sombre',g=(4,7,"""
...hHhhH...
.hHhgHhHh..
hhHhHhgHhh.
hHhhHhhHh3.
hhhhhhh344.
hhhhhh3345.
.hhhh2sss3.
.h4hh33we2.
.h3h3332234
..2h3443344
..2bb3332l.
...hbBb3lL.
...hbBbbbb.
....hbbbb..
"""),p=(3,5,"""
..hHhh..
.hHhgHh.
hhHhhHh.
hHhhh34.
hhhh2ss.
.4hh3we.
.3h33334
..bb33l.
..bBbbb.
...bbb..
""")),
 shango=dict(peau='sombre',g=(5,8,"""
.....hH.gh...
....hHhgHh...
.....hHhh.Y..
..CrCrCrCrYY.
.RCRRCRRCRCY.
.hcRcRcRcRc..
hHhhhhh334...
hhHhhh2sss3..
.hHh4h33we2..
hHhY3h3332234
hhHhCh3443344
.hHhhbb3332l.
hhHhbBbbb3lL.
hHghhbBbbbbb.
.hhHhhbbBbbb.
.hHh..bbbbb..
..h....bb....
"""),p=(4,6,"""
...hH.h...
...HhgH.Y.
..CrCrCrY.
.hRcRcRc..
hHhhhh34..
hhHhh2ss..
.hHYh3we..
hhHhh33334
hHhhbb33l.
.hHhbBbbb.
hhHh.bbb..
.hh...b...
""")),
 oshun=dict(peau='brun',g=(5,10,"""
....aAEAa...
..aAEFFEAa..
.aEFFEAaAEa.
QaEEAaQAEFEa
QaAaQaEFFEAa
qQaQaAEFEAaQ
.qQaAEEAaQa.
..QaAAaQQa..
...hhhh334..
...hhh2sss..
...h4h33we..
...hh3333234
....Y3443334
....Yy3333l.
......2333L.
.......1233.
"""),p=(4,8,"""
..aAEAa..
.aEFEEAa.
QaEAaAEEa
QaAQAEFAa
.QQAEEAQ.
..QaAaQ..
...hhh34.
...hh2ss.
...4h3we.
...Y33334
....233l.
.....23..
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
    for x,y in pose:
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in px or not ins(*q):continue
            if not im[q[1],q[0],3]:im[q[1],q[0]]=(13,8,18,255)
            elif not dev(*q) and Z[q[1],q[0]]>-90:im[q[1],q[0],:3]=(im[q[1],q[0],:3]*.5).astype(np.uint8) # ombre portée sur le cou
    return pose
