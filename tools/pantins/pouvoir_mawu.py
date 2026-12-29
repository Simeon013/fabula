"""Maquette du pouvoir « Deux visages » de Mawu, posée sur une capture du jeu. pouvoir_mawu.py fond.png sortie.gif controle.png"""
import sys,math;import numpy as np;from PIL import Image,ImageDraw,ImageFont
import mawulisa as mw
from scipy import ndimage as nd
FD=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float);H,W=FD.shape[:2];CX,CY=200,239 # pied de Mawu
Y,X=np.mgrid[0:H,0:W].astype(float)
OR=np.array((255,200,84.));ORC=np.array((255,240,184.));BR=np.array((246,140,44.));AR=np.array((176,196,248.));ARC=np.array((236,242,255.))
lis=lambda a,b,t:(lambda e:e*e*(3-2*e))(min(1,max(0,(t-a)/(b-a))))
palier=lambda v,n=5:np.floor(np.clip(v,0,1)*n+.5)/n # lumière en paliers nets, comme le reste du jeu
def lum(im,v,c):im+= (np.asarray(c)-im*.35)*np.clip(v,0,1)[...,None]
PAL=None
def corps(L,s,v):
    global PAL
    c,a=mw.reduit(mw.corps(dict(y=-34*L-3*s,bL=-122*L-4*s,aL=-24*L,bP=122*L+4*s,aP=24*L,tete=-5*L,ond=10*s*L+6*L,ph=s*2,v=v,pP=(0,-34*L-3*s,10*L),pL=(0,-34*L-3*s,8*L))))
    if PAL is None:PAL=Image.fromarray(np.clip(np.concatenate([c[a]]),0,255).astype(np.uint8)[None]).quantize(56,Image.MEDIANCUT,kmeans=3)
    o=np.array(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).convert('RGB')).astype(float);l=o.max(2,keepdims=True);o=np.where(l>170,o*(170+(l-170)*66/85)/np.maximum(l,1),o)
    a=a&nd.binary_opening(a,np.ones((2,2)));v=nd.binary_dilation(a,iterations=2)&~a;o[v]=mw.CONTOUR;return o,a|v
def coller(im,o,a):
    x,y=CX-mw.PX,CY-mw.PY;y0=max(0,-y);im[y+y0:y+160,x:x+160][a[y0:]]=o[y0:][a[y0:]]
def astre(im,x,y,r,k,t,ombre=0):
    d=np.hypot(X-x,Y-y);l=((X-x)*-.55+(Y-y)*-.8)/r
    if k=='sol':
        an=np.arctan2(Y-y,X-x);T=[(214,92,30),(240,150,44),(252,204,88),(255,242,180)];q=r+3+r*.45*(np.cos(8*(an+t))>.2)*(.8+.2*math.sin(t*7));z=(d<q)&(d>=r+1.5);im[z]=(250,170,60)
    else:T=[(92,100,150),(146,158,204),(204,214,238),(244,247,255)]
    im[(d<r+1.6)&(d>=r)]=mw.CONTOUR
    m=d<r
    for v,c in zip((-9,-.45,.05,.55),T):im[m&(l>v)]=c
    if k=='lun':
        for ox,oy,q in((.3,.15,.28),(-.35,.4,.2),(-.15,-.3,.22),(.42,-.35,.14)):im[np.hypot(X-x-ox*r,Y-y-oy*r)<q*r]=(172,182,216)
def halo(im,x,y,r,c,f):lum(im,palier(f*np.clip(1-np.hypot(X-x,Y-y)/r,0,1)**1.4),c)
def rayons(im,x,y,n,t,c,f,L):
    d=np.hypot(X-x,Y-y);an=np.arctan2(Y-y,X-x);v=(np.cos(n*(an+t))>.55)*.6+(np.cos((n+4)*(an-t*.7)+1)>.8)*.4;lum(im,palier(f*v*np.clip(1-d/L,0,1)),c)
def cercle(im,t,k,f,dore):
    """grand cercle au sol : moitié lune, moitié soleil, avec des repères qui tournent"""
    e=np.hypot((X-CX)/(150*k+1),(Y-CY+2)/(60*k+1));an=np.arctan2((Y-CY+2)*2.5,X-CX);c=np.where((np.sin(an*.5+t)>0)[...,None],OR,AR) if dore is None else np.broadcast_to(OR if dore else AR,(H,W,3))
    m=((e<1)&(e>.955))|((e<.86)&(e>.835))|((e<.955)&(e>.86)&(np.cos(12*(an+t))>.75));im[m]=im[m]*(1-f)+c[m]*f;v=(e<.835)*.16*f;im+=(c-im)*v[...,None]
N=66
def image(i,soleil):
    t=i/20;im=FD.copy();nuit=lis(0,.45,t)*(1-lis(2.85,3.25,t));L=lis(.05,.6,t)*(1-lis(2.8,3.2,t))
    im*=1-nuit*np.array((.66,.62,.42))
    c1=OR if soleil else AR;c2=ORC if soleil else ARC;kind='sol' if soleil else 'lun'
    ecl=lis(1.35,1.65,t);rev=lis(1.85,2.05,t);fin=lis(2.75,3.2,t);HX,HY=CX,CY-128
    if L>0:cercle(im,t*1.6,L,.85*L,None if t<1.85 else soleil)
    # étoiles qui montent du sol
    for j in range(34):
        a=j*2.4;h=((j*29+i*(3+j%3))%150);x=int(CX+math.cos(a)*(40+j*37%100));y=int(CY+math.sin(a)*34-h)
        if L>.3 and 1<y<H-3 and 1<x<W-3 and h<130:im[y:y+2,x:x+2]=(ORC if j%2 else ARC) if t<1.85 else c2
    # l'orbite : de plus en plus vite, de plus en plus haut, avec une traînée
    def pos(u,q):
        w=2*math.pi*(.35*u+1.15*u*u)+q;e=lis(1.35,1.65,u);r=lis(0,.5,u);R=30+38*r;x=CX+math.cos(w)*R*(1-e);y=CY-66-20*r+math.sin(w)*20*r*(1-e);return x+(HX-x)*e,y+(HY-y)*e,math.sin(w)*(1-e),6.4+5.5*r+14*e
    avant=[]
    if t<1.85:
        for k,q in(('sol',0),('lun',math.pi)):
            cc=OR if k=='sol' else AR
            for n in range(12,0,-1):
                u=t-n*.022
                if u>.1 and t<1.6:
                    x,y,z,r=pos(u,q);z>-.05 and avant.append((x,y,r,n,cc));lum(im,(np.hypot(X-x,Y-y)<r*(1-n/14))*(.5-n*.035)*lis(.35,.75,t),cc) if z<=-.05 else None
        A=[(k,)+pos(t,q) for k,q in(('sol',0),('lun',math.pi))]
    o,a=corps(L,math.sin(t*5),'pouvoir' if .3<t<2.95 else 'calme')
    if t<1.85:
        for k,x,y,z,r in A:
            if z<=0 or ecl>0:
                halo(im,x,y,r*3.2,OR if k=='sol' else AR,.55*L)
                if k=='sol' and ecl>.5:rayons(im,x,y,9,t*.8,OR,.7*ecl,190)
                astre(im,x,y,r,k,t)
        if ecl>0:
            _,x,y,z,r=A[1];astre(im,x,y,r*.97,'lun',t)
            if ecl>.9: # l'éclipse : la lune cache le soleil, seule la couronne brille
                d=np.hypot(X-x,Y-y);im[d<r]=im[d<r]*.22+np.array((26,20,46))*.78;lum(im,palier(np.clip(1.25-(d-r)/16,0,1)*(d>=r)),ORC);q=np.hypot(X-x-r*.72,Y-y+r*.72);lum(im,palier(np.clip(1-q/11,0,1)),(255,255,255))
        coller(im,o,a)
        for x,y,r,n,cc in avant:lum(im,(np.hypot(X-x,Y-y)<r*(1-n/14))*(.5-n*.035)*lis(.35,.75,t),cc)
        for k,x,y,z,r in A:
            if z>0 and ecl==0:halo(im,x,y,r*3.2,OR if k=='sol' else AR,.55);astre(im,x,y,r,k,t)
    else:
        g=rev*(1-fin);r=(26+26*rev)*(1-fin)+6.4*fin;x=HX+(CX+30-HX)*fin*(1 if soleil else -1);y=HY+(CY-64-HY)*fin
        rayons(im,x,y,10,t*.6,c1,.85*g,300);halo(im,x,y,r*2.6,c1,.75*g);astre(im,x,y,r,kind,t)
        if fin>0:s2=1-fin;astre(im,CX-30 if soleil else CX+30,CY-64,max(1.5,6.4*fin),'lun' if soleil else 'sol',t)
        # l'effet sur les cases voisines
        cib=[(CX+128,239),(CX+64,303)] if soleil else [(CX-128,239),(CX-64,303)]
        q=lis(1.95,2.2,t)*(1-lis(2.65,2.95,t))
        for tx,ty in cib:
            w=13+3*math.sin(t*20);m=(np.abs(X-tx)<w)&(Y<ty);lum(im,palier(m*q*(.75-.3*np.abs(X-tx)/w)),c2);e=np.hypot((X-tx)/26,(Y-ty)/9);lum(im,palier(np.clip(1.3-e,0,1)*q),c1)
            for j in range(9):
                h=(j*17+i*4)%62;xx=int(tx-20+j*5);yy=int(ty-h)
                if q>.2:
                    if soleil:im[yy:yy+4,xx:xx+3]=BR if j%2 else ORC
                    else:im[yy-1:yy+2,xx]=ARC;im[yy,xx-1:xx+2]=ARC
        onde=lis(1.85,2.4,t)
        if 0<onde<1:e=np.hypot((X-CX)/(210*onde+1),(Y-CY)/(84*onde+1));lum(im,((e<1)&(e>.9))*(1-onde),c2)
        coller(im,o,a)
    f=max(0,1-abs(t-1.87)/.09)
    if f:im+=(np.array((255,250,232))-im)*(.72*f) # un seul éclair doux, pas de clignotement
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    F=[(i,s) for s in(True,False) for i in range(N)]
    with ProcessPoolExecutor(4) as ex:R=list(ex.map(image,*zip(*F),chunksize=6))
    P=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);O=[]
    for (i,s),r in zip(F,R):
        q=Image.fromarray(r).resize((W*2,H*2),0);d=ImageDraw.Draw(q);d.rectangle((0,0,W*2,36),fill=(26,20,18));d.text((12,5),'Visage du Soleil : brûle les ennemis proches' if s else 'Visage de la Lune : soigne les alliés proches',font=P,fill=(255,214,120) if s else (206,218,250));O.append(q)
    K=[O[j] for j in(4,10,14,18,22,26,30,40,N+36,N+42,N+48,N+60)];B=Image.new('RGB',(W*4,H*3))
    for n,k in enumerate(K):B.paste(k.resize((W,H)),(n%4*W,n//4*H))
    B.save(sys.argv[3]);p=Image.new('RGB',(W*2,H*2*8))
    for n in range(8):p.paste(O[[20,30,36,44,N+20,N+37,N+44,N+50][n]],(0,H*2*n))
    p=p.quantize(255);G=[o.quantize(palette=p,dither=0) for o in O];G[0].save(sys.argv[2],save_all=True,append_images=G[1:],duration=50,loop=0)
