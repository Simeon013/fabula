"""Pantin : un dessin entier, découpé en morceaux articulés, puis animé. La tête reste celle du dessin.
Repère de la source : pixels de l'image de base, y vers le bas. Angles en degrés, sens des aiguilles d'une montre."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
V=lambda *a:np.array(a,float)
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
def R(a):a=np.radians(a);return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
CONTOUR=(13,8,18)
class Piece:
    """rgb, masque, relief (pour la lumière). mat : 1 = peau (remise en teinte sur sa gamme), 0 = couleur gardée."""
    def __init__(s,rgb,masque,mat,pivot,creux=.0,sigma=16,force=1.,trait=1):
        s.rgb=rgb.astype(float);s.m=masque;s.mat=mat;s.p=V(*pivot);s.trait=trait
        b=np.array(Image.fromarray((masque*255).astype('uint8')).filter(ImageFilter.GaussianBlur(sigma)),float)/255
        gy,gx=np.gradient(b);s.nx,s.ny=-gx*sigma*2.2*force,-gy*sigma*2.2*force
def polygone(taille,pts):
    im=Image.new('L',taille);ImageDraw.Draw(im).polygon([tuple(p) for p in pts],fill=255);return np.array(im)>0
def capsule(taille,a,b,r1,r2):
    yy,xx=np.mgrid[:taille[1],:taille[0]];d=V(*b)-V(*a);h=np.clip(((xx-a[0])*d[0]+(yy-a[1])*d[1])/(d@d+1e-9),0,1);return np.hypot(xx-a[0]-h*d[0],yy-a[1]-h*d[1])<r1+(r2-r1)*h
def ik(a,t,l1,l2,s): # deux os : renvoie les angles monde (0 = vers le bas) et le genou
    d=t-a;L=min(np.hypot(*d),l1+l2-.5);u=d/(np.hypot(*d)+1e-9);c=(l1*l1+L*L-l2*l2)/(2*l1*L);h=np.arccos(np.clip(c,-1,1))*s;k=a+R(np.degrees(h))@u*l1;return k
def angle(v):return np.degrees(np.arctan2(-v[0],v[1])) # angle d'un os par rapport à « vers le bas »
def rendu(calques,sz,ech,pied,racine,gammes,peau,ss=4,lum=(-.55,-.83)):
    """calques : du fond vers l'avant, (pièce, position monde du pivot, angle, déformation ou None, retourne)"""
    n=sz*ss;g=(np.arange(n)+.5)/ss;X,Y=np.meshgrid(g,g);wx=(X-pied[0])*ech+racine[0];wy=(Y-pied[1])*ech+racine[1]
    rgb=np.zeros((n,n,3));idp=np.full((n,n),-1);lu=np.zeros((n,n));mat=np.zeros((n,n))
    for i,(P,pos,a,defo) in enumerate(calques):
        M=R(-a);dx,dy=wx-pos[0],wy-pos[1];sx=M[0,0]*dx+M[0,1]*dy+P.p[0];sy=M[1,0]*dx+M[1,1]*dy+P.p[1]
        if defo:sx,sy=defo(sx,sy)
        ix,iy=np.round(sx).astype(int),np.round(sy).astype(int);H,W=P.m.shape;ok=(ix>=0)&(iy>=0)&(ix<W)&(iy<H);o=np.zeros((n,n),bool);o[ok]=P.m[iy[ok],ix[ok]]
        rgb[o]=P.rgb[iy[o],ix[o]];idp[o]=i;mat[o]=P.mat[iy[o],ix[o]] if isinstance(P.mat,np.ndarray) else P.mat
        nx,ny=P.nx[iy[o],ix[o]],P.ny[iy[o],ix[o]];Q=R(a);lu[o]=(Q[0,0]*nx+Q[0,1]*ny)*lum[0]+(Q[1,0]*nx+Q[1,1]*ny)*lum[1]
    B=lambda a:a.reshape(sz,ss,sz,ss,*a.shape[2:]).swapaxes(1,2).reshape(sz,sz,ss*ss,*a.shape[2:])
    I,C,L,T=B(idp),B(rgb),B(lu),B(mat);out=np.zeros((sz,sz,4),np.uint8);ID=np.full((sz,sz),-1);ton=np.zeros((sz,sz),int);gam=np.zeros((sz,sz),int)
    lumi=lambda c:c@V(.3,.59,.11)
    for y,x in zip(*np.where((I>=0).mean(2)>=.5)):
        v,c=np.unique(I[y,x][I[y,x]>=0],return_counts=True);k=v[c.argmax()];s=I[y,x]==k;ID[y,x]=k;co=C[y,x][s].mean(0);l=L[y,x][s].mean()
        if T[y,x][s].mean()>2.5:out[y,x]=(*np.median(C[y,x][s],0),255);continue # trait du visage : couleur exacte
        if 1.5<T[y,x][s].mean():gi=len(gammes)-1 if co[0]>100 else 0;t=len(gammes[gi])-1 if gi else 0
        elif T[y,x][s].mean()>.5:e=(lumi(co)-peau[0])/peau[1];gi=0;t=2.35+e*.9+l*1.9
        else: # couleur gardée : on trouve sa gamme, puis la lumière la fait monter ou descendre
            q=[np.abs(G-co).sum(1).min() for G in gammes[1:]];gi=1+int(np.argmin(q));t=np.abs(gammes[gi]-co).sum(1).argmin()+l*1.1
        gam[y,x]=gi;ton[y,x]=int(np.clip(np.round(t),0,len(gammes[gi])-1 if gi else 3));out[y,x]=(*gammes[gi][ton[y,x]],255) # la peau reste unie : jamais de tache claire
    tr=[c[0].trait for c in calques];im=out.copy()
    for y,x in zip(*np.where(ID>=0)): # trait d'ombre là où un morceau passe devant un autre
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            a,b=y+dy,x+dx
            if 0<=a<sz and 0<=b<sz and ID[a,b]>ID[y,x] and tr[ID[a,b]]:im[y,x,:3]=gammes[gam[y,x]][max(0,ton[y,x]-2)] if tr[ID[a,b]]==1 else CONTOUR
    p=ID>=0;v=np.zeros_like(p);v[1:]|=p[:-1];v[:-1]|=p[1:];v[:,1:]|=p[:,:-1];v[:,:-1]|=p[:,1:];im[v&~p]=(*CONTOUR,255);return im,ID
def cles(K,t): # poses clés lissées
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:u=(t-a)/(b-a+1e-9);u=u*u*(3-2*u);return {k:p[k]*(1-u)+q[k]*u for k in p}
    return dict(K[-1][1])
