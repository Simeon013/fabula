"""Mawu : le dessin de Flux découpé en membres, animé, puis réduit au style du jeu.
Écrit mawulisa_planche.png (12 images x 5 mouvements, cases de 160 px fins = 80 px de carte, pied en 72,136)."""
import sys,os,math;import numpy as np,cv2;from PIL import Image;from scipy import ndimage as nd
D=os.path.dirname(os.path.abspath(__file__));CONTOUR=(18,12,20);C=160;K=8;ECH=76*K/711;PX,PY=72,136 # K : finesse de travail avant réduction
PIED=(305,741) # point du dessin posé sur le pied de la case
src=np.array(Image.open(D+'/mawulisa_base.png').convert('RGB')).astype(np.float32);H0,W0=src.shape[:2]
def fond(a,s=26):
    bg=np.median(a[:6].reshape(-1,3),0);d=np.abs(a-bg).max(2);l,n=nd.label((d<s)&(a.max(2)-a.min(2)<14));t=nd.sum(l>0,l,range(n+1))
    b=set(np.unique(np.concatenate([l[0],l[:-1,0],l[:-1,-1]])))-{0};return np.isin(l,list(b)),l
f0,l0=fond(src);f0|=l0==l0[338,237] if l0[338,237] else f0
def poly(pts,h=H0,w=W0):m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array(pts,np.int32)],1);return m>0
def morceau(m,a=src,f=f0):
    v=m&~f;v&=~nd.binary_dilation(f,iterations=1);o=np.zeros((H0,W0,4),np.float32);o[...,3]=v;o[...,:3]=a*v[...,None];return o
def peint(o,m,c,dessous=True):
    m=m&(o[...,3]<.5) if dessous else m;o[m]=(*c,1);return o
PEAU,OMBRE,NOIR,DRAP=(126,58,38),(92,38,32),(14,8,12),(212,212,230)
# --- morceaux (coordonnées du dessin) ---
T=[(212,20),(348,20),(348,146),(328,155),(312,153),(296,147),(282,139),(269,133),(264,150),(258,163),(246,179),(222,179),(214,120)]
mt=poly(T);tete0=morceau(mt)
BP=[(196,176),(240,172),(262,178),(269,196),(268,214),(256,232),(243,250),(240,285),(231,300),(216,312),(198,308),(188,296)]
AP=[(184,292),(232,292),(230,315),(226,338),(216,372),(216,392),(224,418),(224,456),(214,470),(170,470),(170,380)]
brasP=morceau(poly(BP));avP=morceau(poly(AP))
y_=np.arange(H0)[:,None];avP[(y_>400)&(src.min(2)>110)]=0 # pas de robe entre les doigts
AL=[(350,282),(370,288),(404,366),(405,384),(420,420),(414,470),(380,468),(374,440),(384,424),(372,392),(362,360),(354,325)]
avL=morceau(poly(AL))
brasL=np.zeros((H0,W0,4),np.float32)
for e,c in((40,NOIR),(33,PEAU)):
    t=np.zeros((H0,W0),np.uint8);cv2.line(t,(348,205),(363,298),1,e);brasL[t>0]=(*c,1)
t=np.zeros((H0,W0),np.uint8);cv2.line(t,(338,205),(352,298),1,10);brasL[(t>0)&(brasL[...,0]>50)]=(*OMBRE,1)
piedP=morceau(poly([(214,672),(290,672),(290,745),(214,745)]));piedL=morceau(poly([(296,664),(398,664),(398,728),(296,728)]))
for o,x in((piedP,250),(piedL,318)): # la jambe continue sous la robe
    for e,c in((32,NOIR),(25,OMBRE)):
        t=np.zeros((H0,W0),np.uint8);cv2.line(t,(x,560),(x+(-2 if x<300 else 0),680),1,e);peint(o,(t>0),c) if c==OMBRE else None
bras=poly(BP)|poly(AP)
mb=poly([(228,130),(268,132),(312,150),(330,150),(362,185),(362,215),(374,240),(372,262),(362,285),(362,330),(236,330),(236,290),(236,175)])
buste=morceau(mb&~(poly(BP)&(np.arange(W0)[None]<236))&~poly([(350,268),(372,268),(372,335),(356,335)]))
m=poly([(268,118),(314,118),(314,168),(268,168)])&(buste[...,3]<.5);buste[m]=(*OMBRE,1) # cou, sous la tête
mr=poly([(246,290),(358,290),(360,330),(362,380),(384,600),(384,672),(300,676),(180,676),(190,560),(206,470),(206,330)])
robe=morceau(mr&~poly(AP)&~poly(AL)&~poly([(214,674),(290,674),(290,745),(214,745)])&~poly([(299,668),(398,668),(398,728),(299,728)]))
fl=poly([(250,316),(231,342),(219,372),(212,420),(209,470),(232,470),(250,330)]);peint(robe,fl,DRAP)
def visage(f):
    a=np.array(Image.open(f).convert('RGB').resize((192,192),Image.BOX)).astype(np.float32);b=src.copy();b[20:212,190:382]=a;return morceau(mt,b)
VIS=dict(calme=tete0)
for n in('douleur','pouvoir','effort'):
    p=f'{D}/mawulisa_visage_{n}.png';VIS[n]=visage(p) if os.path.exists(p) else tete0
# à la taille du jeu, la lueur des deux yeux se rejoignait en bandeau : on la resserre sur chaque œil
yy_,xx_=np.mgrid[0:H0,0:W0];oeil=np.minimum(((xx_-300)/9)**2,((xx_-331)/7)**2)+((yy_-101)/5.5)**2
z_=(yy_>84)&(yy_<118)&(xx_>276)&(VIS['pouvoir'][...,3]>0)&(VIS['effort'][...,3]>0)
VIS['pouvoir'][z_]=VIS['effort'][z_];VIS['pouvoir'][z_&(oeil<1)]=(236,248,255,1)
EP,CP,EL,CL,COU,TAI=(236,204),(212,302),(348,207),(362,298),(292,158),(305,314)
R=lambda a,p,dx=0,dy=0:(lambda c,s:np.array([[c,-s,p[0]-c*p[0]+s*p[1]+dx],[s,c,p[1]-s*p[0]-c*p[1]+dy],[0,0,1]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
B=np.array([[ECH,0,PX*K-ECH*PIED[0]],[0,ECH,PY*K-ECH*PIED[1]],[0,0,1]])
POSE=dict(x=0,y=0,pen=0,tete=0,bP=0,aP=0,bL=0,aL=0,pP=(0,0,0),pL=(0,0,0),ond=0,ph=0,ty=0,v='calme',sol=(15,-32,1),lun=(-15,-32,1),aura=0,avant=0)
def ondule(o,k,ph):
    y,x=np.mgrid[0:H0,0:W0].astype(np.float32);q=np.clip((y-335)/330,0,1);d=k*q**1.4+4*np.sin(ph+q*4)*q
    return cv2.remap(o,x-d.astype(np.float32),y,cv2.INTER_LINEAR)
def corps(q):
    p={**POSE,**q};c=np.zeros((C*K,C*K,4),np.float32);G=B@R(0,(0,0),p['x'],p['y']);U=G@R(p['pen'],TAI,0,p['ty'])
    def pose(o,M):
        nonlocal c;w=cv2.warpAffine(o,M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
    bl=U@R(p['bL'],EL);bp=U@R(p['bP'],EP)
    loin=lambda:(pose(avL,bl@R(p['aL'],CL)),pose(brasL,bl))
    if not p['avant']:loin()
    for o,k,piv in((piedL,'pL',(318,690)),(piedP,'pP',(250,690))):dx,dy,a=p[k];pose(o,B@R(a,piv,dx+p['x'],dy))
    pose(buste,U);pose(ondule(robe,p['ond'],p['ph']),G)
    if p['avant']:loin()
    pose(VIS[p['v']],U@R(p['tete'],COU));pose(avP,bp@R(p['aP'],CP));pose(brasP,bp)
    return c
def reduit(c):r=c.reshape(C,K,C,K,4).mean((1,3));a=r[...,3];return r[...,:3]/np.maximum(a,.02)[...,None],a>.5
def cl(L,t):
    """valeurs clés (temps, valeur) reliées en douceur"""
    for(a,u),(b,v) in zip(L,L[1:]):
        if t<=b:
            e=(t-a)/(b-a);e=e*e*(3-2*e);return tuple(i+(j-i)*e for i,j in zip(u,v)) if isinstance(u,tuple) else u+(v-u)*e
    return L[-1][1]
def pose(m,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if m=='repos':
        return dict(ty=3.5*s,bP=1.5*s,bL=-1.5*s,ond=2*s,ph=w,tete=.6*s,sol=(15,-32+1.6*s,1),lun=(-15,-32-1.6*s,1))
    if m=='marche':
        pas=lambda f:(38*math.cos(f),-22*max(0,-math.sin(f)),-14*max(0,-math.sin(f)))
        a,b=pas(w),pas(w+math.pi);return dict(y=-5*abs(s),pen=3,ond=-10+5*s,ph=w*2,bP=16*co,aP=-10-6*co,bL=-14*co,aL=-12+6*co,pP=(b[0]+4,b[1],b[2]),pL=(a[0]-22,a[1],a[2]),tete=-2,sol=(15,-33+1.5*s,1),lun=(-16,-33-1.5*s,1))
    if m=='attaque': # élan 0-4, coup 5-6, retour 7-11
        g=lambda *L:cl(list(zip((0,4,5,6,8,11),L)),i)
        return dict(pen=g(0,-7,8,9,5,0),x=g(0,-8,14,16,8,0),bL=g(0,24,-74,-78,-50,0),aL=g(0,-70,-12,-8,-20,0),bP=g(0,14,30,28,14,0),aP=g(0,-24,-14,-14,-8,0),tete=g(0,4,-4,-4,-2,0),ond=g(0,10,-20,-16,10,0),ph=w,avant=0,
            v='effort' if 2<=i<=8 else 'calme',sol=g((15,-32,1.),(12,-41,1.25),(28,-29,1.45),(32,-29,1.3),(24,-32,1.),(15,-32,1.)),lun=g((-15,-32,1.),(-19,-29,1.),(-20,-33,1.),(-20,-33,1.),(-18,-32,1.),(-15,-32,1.)))
    if m=='pouvoir': # 0-3 élan, 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-16*L-3*s*(i>=4),pen=0,bL=-122*L-3*s,aL=-24*L,bP=122*L+3*s,aP=24*L,tete=-5*L,ond=7*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(0,-16*L-3*s,6*L),pL=(0,-16*L-3*s,4*L),
            sol=(15+5*L,-32-16*L+1.2*s,1+.45*L),lun=(-15-5*L,-32-16*L-1.2*s,1+.45*L),aura=L*(1+.12*s))
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-15,-6,-1,0),x=g(0,-20,-18,-8,0),ty=g(0,8,8,3,0),tete=g(0,-9,8,4,0),bP=g(0,-14,-10,-4,0),aP=g(0,-78,-66,-20,0),bL=g(0,8,4,0,0),aL=g(0,-112,-98,-30,0),avant=0,ond=g(0,24,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',
        pP=(g(0,-16,-16,-8,0),0,0),pL=(g(0,-20,-18,-8,0),0,0),sol=g((15,-32,1.),(21,-27,.85),(19,-29,.9),(18,-31,1.),(15,-32,1.)),lun=g((-15,-32,1.),(-22,-28,.85),(-20,-29,.9),(-18,-31,1.),(-15,-32,1.)))
def boule(im,x,y,r,kind,t):
    """soleil ou lune, dessinés au pixel fin ; x,y,r en pixels de carte autour du pied"""
    cx,cy=PX+x*2,PY+y*2;yy,xx=np.mgrid[0:C,0:C];d=np.hypot(xx-cx,yy-cy);R0=6.4*r;l=((xx-cx)*-.55+(yy-cy)*-.8)/R0
    if kind=='sol':
        a=np.arctan2(yy-cy,xx-cx);ray=(d<R0+4.4)&(d>=R0+1)&(np.cos(8*(a+t*.13))>.55);im[ray]=(240,150,48,255)
        T=[(196,84,30),(236,140,44),(250,196,80),(255,236,160)]
    else:T=[(84,92,140),(140,152,196),(196,206,232),(238,242,252)]
    im[(d<R0+1.6)&(d>=R0)]=(*CONTOUR,255);m=d<R0
    for v,c in zip((-9,-.45,.05,.55),T):im[m&(l>v)]=(*c,255)
    if kind=='lun':
        for ox,oy,q in((2,1,1.9),(-2.2,2.6,1.4),(-1.2,-1.8,1.5)):im[(np.hypot(xx-cx-ox*r,yy-cy-oy*r)<q*r)]=(*((168,178,214) if oy<0 else T[1]),255)
def aura(im,k,t):
    """halo au sol et étincelles pendant le pouvoir"""
    yy,xx=np.mgrid[0:C,0:C];e=np.hypot((xx-PX)/(26*k+1),(yy-PY+2)/(7*k+1));r=(e<1)&(e>.84);im[r&(xx<PX)]=(196,206,232,255);im[r&(xx>=PX)]=(250,196,80,255)
    for j in range(10):
        h=(j*37+t*9)%86;x=PX+(-1)**j*(22+(j*13)%16);y=PY-6-h
        if 0<=y<C-2 and h<70:im[int(y):int(y)+2,int(x):int(x)+2]=(*((210,220,244) if x<PX else (255,226,130)),255)
def planche():
    M=['repos','marche','attaque','pouvoir','touche'];P=[[ (lambda q:(q,*reduit(corps(q))))(pose(m,i)) for i in range(12)] for m in M]
    ech=np.concatenate([c[a] for L in P for _,c,a in L[::3]]);pal=Image.fromarray(np.clip(ech,0,255).astype(np.uint8)[None]).quantize(56,Image.MEDIANCUT,kmeans=3)
    out=np.zeros((5*C,12*C,4),np.uint8)
    for r,L in enumerate(P):
        for i,(q,c,a) in enumerate(L):
            q={**POSE,**q};o=np.array(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).quantize(palette=pal,dither=0).convert('RGB')).astype(float)
            l=o.max(2,keepdims=True);o=np.where(l>170,o*(170+(l-170)*66/85)/np.maximum(l,1),o)
            im=np.zeros((C,C,4),np.uint8)
            if q['aura']:aura(im,q['aura'],i)
            boule(im,*q['lun'],'lun',i);derriere=im.copy()
            a=nd.binary_opening(a,iterations=1)|(a&nd.binary_opening(a,np.ones((2,2))));v=nd.binary_dilation(a,iterations=2)&~a;im[v]=(*CONTOUR,255);im[a]=np.dstack([o,np.full((C,C),255)])[a]
            boule(im,*q['sol'],'sol',i);out[r*C:(r+1)*C,i*C:(i+1)*C]=im
    return out
if __name__=='__main__':
    Image.fromarray(planche()).save(D+'/mawulisa_planche.png',optimize=True)
