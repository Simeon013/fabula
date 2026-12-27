"""Essai (27 décembre, pas encore dans le jeu) : marche articulée en 8 images à partir d une seule pose, tools/planches/anim/horus.png.
Usage : python3 tools/marche.py <dossier de sortie>. Jambes redessinées et articulées (hanche, genou, pied), bras libre en balancier."""
import sys,math;R=__file__.rsplit('/',1)[0] if '/' in __file__ else '.';sys.path.insert(0,R);sys.dont_write_bytecode=True
import numpy as np
from PIL import Image,ImageDraw
from planche import poses,reduit,pied
S=sys.argv[1]+'/'
im=Image.open(R+'/planches/anim/horus.png').convert('RGBA');a=np.array(im).astype(int)
r,g,b=a[...,0],a[...,1],a[...,2]
fond=(g>r+40)&(g>b+40)&(r<150)&(abs(b-64)<60)&(abs(g-177)<60)
a[...,3]=np.where(fond,0,255)
halo=(r>225)&(g>235)&(b>225)          # liseré blanc hors du pagne et de la tête
Y,X=np.mgrid[:640,:640]
garde=((Y>360)&(Y<462)&(X>264)&(X<336))|((Y<230)&(X>290))
a[...,3][halo&~garde]=0
base=Image.fromarray(a.astype('uint8'))
A=np.array(base)
bras=A.copy();m=(X>=357)&(Y>=316)&(Y<=366);bras[~m]=0
corps=A.copy();corps[m]=0
jambe=((X>219)&(((X<335)&(Y>=459))|((X>=335)&(X<=372)&(Y>=466))|((X>372)&(Y>=458))))
corps[jambe]=0
bras=Image.fromarray(bras);corps=Image.fromarray(corps)
def cap(d,p,q,w1,w2,c):
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
    d.polygon([(p[0]+nx*w1,p[1]+ny*w1),(q[0]+nx*w2,q[1]+ny*w2),(q[0]-nx*w2,q[1]-ny*w2),(p[0]-nx*w1,p[1]-ny*w1)],fill=c)
    for (x,y),w in((p,w1),(q,w2)): d.ellipse((x-w,y-w,x+w,y+w),fill=c)
def angles(f):
    f%=1
    if f<.5: s=f/.5;return 25-50*s, 4+14*max(0,s-.6)/.4, (-14*(1-s/.2) if s<.2 else (24*(s-.7)/.3 if s>.7 else 0))
    s=(f-.5)/.5;return -25+52*s-0*s, 18*(1-s)+56*math.sin(math.pi*min(1,s*1.08)), 24*(1-s)-14*s
def jambe_pts(f,hx,hy):
    t,k,p=angles(f);t=math.radians(t);u=t-math.radians(k);g=(hx+78*math.sin(t),hy+78*math.cos(t));c=(g[0]+64*math.sin(u),g[1]+64*math.cos(u));p=math.radians(p)
    R=lambda x,y:(c[0]+x*math.cos(p)-y*math.sin(p),c[1]+x*math.sin(p)+y*math.cos(p))
    return g,c,[R(-13,-6),R(-13,14),R(34,14),R(36,7),R(14,-8)]
def dessine(d,f,hx,hy,near):
    g,c,ft=jambe_pts(f,hx,hy);C=((158,78,47,255),(116,40,22,255)) if near else ((118,52,32,255),(88,28,16,255))
    for e,col in((0,C[1]),(5,C[0])):
        o=2 if e else 0
        cap(d,(hx+o,hy),(g[0]+o,g[1]),23-e,18-e,col);cap(d,(g[0]+o,g[1]),(c[0]+o,c[1]),18-e,12-e*.8,col)
    d.polygon(ft,fill=C[1]);cx=sum(x for x,_ in ft)/5;cy=sum(y for _,y in ft)/5;d.polygon([(cx+(x-cx)*.78,cy+(y-cy)*.6) for x,y in ft],fill=C[0])
P=poses('horus');ech=42/(P['repos'].height*540/P['marche1'].height);PX=1/ech
N=8;HX,HY=316,440;SOL=596;F=[]
for i in range(N):
    f=i/N;bas=max(max(y for _,y in jambe_pts(f+o,HX+dx,HY)[2]) for o,dx in((0,4),(.5,-6)));dy=round(round((SOL-bas)/PX+.35)*PX)
    c=Image.new('RGBA',(640,640));d=ImageDraw.Draw(c)
    dessine(d,f+.5,HX-6,HY+dy,False);dessine(d,f,HX+4,HY+dy,True)
    ang=20*math.cos(2*math.pi*f)       # bras libre à l'opposé de la jambe proche
    br=bras.rotate(-ang+4,Image.BICUBIC,center=(362,341))
    t=Image.new('RGBA',(640,640));t.alpha_composite(br);t.alpha_composite(corps)
    c.alpha_composite(t,(0,dy) if dy>=0 else (0,0),(0,0) if dy>=0 else (0,-dy));F.append(c)
W=Image.new('RGB',(4*400,2*640),(90,130,90))
for i,c in enumerate(F): W.paste(c.crop((150,0,550,640)),(i%4*400,i//4*640),c.crop((150,0,550,640)))
W.save(S+'m_grand.png')
box=(150,20,500,612)
px=[]
for c in F:
    q=Image.fromarray(reduit(c.crop(box),ech));px.append(q)
J=Image.new('RGBA',(px[0].width*N,px[0].height))
for i,q in enumerate(px): J.paste(q,(i*q.width,0))
al=J.getchannel('A');J=J.convert('RGB').quantize(48,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGBA');J.putalpha(al);J.save(S+'horus_marche.png')
Z=J.resize((J.width*6,J.height*6),0);W=Image.new('RGB',Z.size,(90,130,90));W.paste(Z,(0,0),Z);W.save(S+'m_petit.png');print(J.size)
