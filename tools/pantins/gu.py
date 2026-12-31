"""Gu, dieu du fer : découpage, gestes et effets. Écrit gu_planche.png."""
from marionnette import *
PEAU,OMBRE,FER=(116,58,36),(78,34,24),(62,30,24)
m=Marionnette('gu_base.png',(0,0),620,37,(290,742),dict(EP=(198,258),CP=(160,338),EL=(360,252),CL=(386,338),ML=(424,456),cou=(290,192),taille=(292,385),pP=(208,640),pL=(326,640)),(400,240),sol=692)
P=m.poly;p=m.p
tete=P((183,42),(215,32),(240,14),(332,12),(378,32),(378,60),(354,102),(377,125),(377,150),(333,163),(331,200),(320,213),(300,209),(280,195),(267,182),(262,176),(250,171),(247,163),(225,162),(194,149),(194,124),(219,117),(200,85))
p['tete']=m.morceau(tete)
bP=P((164,248),(173,232),(200,224),(216,231),(230,250),(236,268),(229,286),(222,306),(206,326),(191,340),(191,352),(126,352),(129,338),(146,300),(162,270));aP=P((126,330),(191,330),(191,360),(184,376),(180,418),(192,440),(200,466),(191,472),(181,464),(186,486),(175,494),(128,470),(122,420),(120,368))
p['brasP']=m.morceau(bP);p['avP']=m.morceau(aP)
aL=P((360,332),(392,322),(412,345),(420,360),(428,364),(441,408),(434,413),(454,455),(447,464),(431,461),(430,470),(421,481),(400,476),(398,455),(404,431),(398,431),(370,402),(361,376));bL=P((366,236),(386,250),(384,285),(394,325),(402,342),(384,354),(361,354),(360,310),(372,290))
sabre=P((426,456),(446,458),(468,490),(480,478),(503,520),(512,580),(498,640),(432,695),(424,690),(443,620),(448,560),(424,535),(426,524),(445,512),(438,495),(424,472))
p['avL']=m.morceau(aL);p['brasL']=m.sous(m.morceau(bL),m.os((360,254),(382,328),42,PEAU,OMBRE));p['armeL']=None
p['piedP']=m.sous(m.morceau(P((180,640),(238,643),(227,662),(218,690),(219,750),(148,750),(148,715),(178,680))),m.os((210,606),(208,652),42,OMBRE));p['piedL']=m.sous(m.morceau(P((300,650),(348,646),(348,668),(412,694),(412,728),(292,714),(298,680))),m.os((326,606),(326,656),36,OMBRE))
bu=P((186,216),(235,184),(332,204),(367,222),(372,235),(371,290),(366,352),(364,380),(222,380),(218,362),(224,346),(204,324),(222,302),(236,268),(226,246),(210,226))
p['buste']=m.morceau(bu&~tete&~bP&~(bL&(np.arange(m.W)[None]>368)));m.peint(p['buste'],P((252,165),(326,165),(320,225),(262,225)),OMBRE);m.peint(p['buste'],P((192,228),(242,228),(244,322),(214,324),(200,290)),FER)
p['robe']=m.morceau(P((222,368),(364,368),(364,400),(377,440),(399,580),(384,592),(386,624),(342,644),(290,648),(225,644),(172,624),(176,592),(161,575),(184,520),(198,470),(216,400))&~aP&~aL)
Y_,X_=np.mgrid[0:m.H,0:m.W]
z=(Y_<112)[...,None];p['tete'][...,:3]=np.where(z&(p['tete'][...,:3].max(2,keepdims=True)>60),np.minimum(p['tete'][...,:3]*1.55+14,236),p['tete'][...,:3]);p['tete']=m.epaissit(p['tete'],Y_<112,2) # les tiges des outils restent visibles à la taille du jeu
def fer(o): # la tunique tirait sur la couleur de la peau : on la refroidit vers le fer
    r,v,b=o[...,0],o[...,1],o[...,2];z=(o[...,3]>.5)&(r>v+6)&(r<175)&(v>=b-4)&(Y_>205)&~((X_>286)&(X_<328)&(Y_<295));g=o[...,:3]@np.array([.45,.4,.15],np.float32);o=o.copy()
    for k,t in enumerate((1.12,1.02,1.06)):o[...,k]=np.where(z,o[...,k]*.28+g*t*.72,o[...,k])
    return o
p['buste']=fer(p['buste']);p['robe']=fer(p['robe'])
ar=np.array(Image.open(D+'/gubasa.png')).astype(np.float32);ar=np.dstack([ar[...,:3]*(ar[...,3:]>0),ar[...,3]>0]).astype(np.float32) # main en (58,76)
p['armeL']=cv2.warpAffine(ar,(R(-17,(58,76),424-58,456-76))[:2],(m.W,m.H),flags=cv2.INTER_NEAREST)
m.visages('gu',tete,(170,8,220))
fv=P((238,134),(336,134),(336,212),(238,212)) # seul le visage change : le chapeau garde ses outils épaissis
for v in('douleur','pouvoir','effort'):o=p['tete'].copy();z=fv&(m.VIS[v][...,3]>.5);o[z]=m.VIS[v][z];m.VIS[v]=o
_tete=p['tete'];yeux=np.minimum(((X_-292)/8)**2,((X_-321)/6)**2)+((Y_-156)/5)**2<1
o=m.VIS['pouvoir']=m.VIS['pouvoir'].copy();o[yeux]=(255,196,84,1)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3.5*s,bP=1.8*s,aP=-1.5*s,bL=-1.2*s,wL=1.2*s,ond=2*s,ph=w,tete=.6*math.sin(w+.6))
    if M=='marche':
        a_,b_,d_=pieds(i,267,208,326,0.95)
        return dict(y=d_,pen=4,ond=-9+6*s,ph=w*2,bP=18*co,aP=-12-6*co,bL=-13*co,aL=-8+4*co,wL=6*co,pP=a_,pL=b_,tete=-2)
    if M=='attaque': # le sabre monte derrière la tête puis s'abat
        g=lambda *L:cl(list(zip((0,4,5,6,8,11),L)),i)
        return dict(pen=g(0,-10,10,14,8,0),x=g(0,-14,26,32,16,0),bL=g(0,-158,-84,-44,-26,0),aL=g(0,-46,-14,-4,-6,0),wL=g(0,-22,-6,2,3,0),bP=g(0,-14,34,38,18,0),aP=g(0,-34,-30,-30,-14,0),tete=g(0,4,-6,-7,-3,0),ond=g(0,12,-24,-22,12,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,-2,14,16,8,0),0,0),pP=(g(0,2,-16,-18,-8,0),0,0))
    if M=='pouvoir': # sabre dressé vers le ciel, les lames se lèvent autour de lui ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-8*L-3*s*(i>=4),bL=-156*L-3*s,aL=-14*L,wL=-2*L+3*s,bP=44*L+3*s,aP=-62*L,tete=-5*L,ond=9*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(-12*L,0,0),pL=(12*L,0,0),L=L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-13,-7,-1,0),x=g(0,-24,-20,-8,0),ty=g(0,8,8,3,0),tete=g(0,-8,8,4,0),bP=g(0,20,14,6,0),aP=g(0,-92,-78,-24,0),bL=g(0,-22,-16,-6,0),aL=g(0,-26,-20,-6,0),wL=g(0,16,10,4,0),ond=g(0,22,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0),pL=(g(0,2,1,0,0),0,0))
def _petit(): # le même sabre que dans sa main, pointe en haut, réduit et cerné
    a=np.array(Image.open(D+'/gubasa.png')).astype(np.float32)[118:360,20:104];v=nd.binary_fill_holes(a[...,3]>0);a[(a[...,3]==0)&v]=(130,136,152,255);a[...,3]=v*255
    n=(11,30);w=cv2.resize(a*np.dstack([v]*3+[np.ones_like(v)]),n,interpolation=cv2.INTER_AREA)[::-1];q=w[...,3]>120;o=np.zeros((n[1]+2,n[0]+2,4),np.uint8);k=np.zeros((n[1]+2,n[0]+2),bool);k[1:-1,1:-1]=q
    c=np.clip(w[...,:3]/np.maximum(w[...,3:]/255,.01)*1.08,0,255);c[-6:]=c[-6:]*.35+np.array((250,130,44))*.65;c[-2:]=(255,196,90);o[1:-1,1:-1,:3]=c;o[1:-1,1:-1,3]=q*255;o[nd.binary_dilation(k)&~k]=(*CONTOUR,255);return o
LAME=_petit()
def lame(im,x,y,h):
    n=max(2,min(len(LAME),int(h)));x,y=int(x)-LAME.shape[1]//2,int(y) # elle sort de terre : on ne voit que le haut
    for j in range(n):
        for i in range(LAME.shape[1]):
            if LAME[j,i,3] and 0<=y-n+j<C and 0<=x+i<C:im[y-n+j,x+i]=LAME[j,i]
def effets(im,q,M,i,devant):
    if M=='pouvoir' and q.get('L',0)>0:
        k=q['L']
        if not devant:
            e=np.hypot((xx-PX)/(48*k+1),(yy-PY+2)/(17*k+1));z=(e<1)&(e>.93);im[z]=(255,176,70,255);z=e<.93;im[z,:3]=(220,84,30);im[z,3]=(90*e[z]**3).astype(int)
        A=sorted((math.sin(2*math.pi*j/8+(i-4)*math.pi/32),2*math.pi*j/8+(i-4)*math.pi/32,j) for j in range(8))
        for s,a,j in A:
            if (s>0)==bool(devant):lame(im,PX+44*k*math.cos(a),PY-1+15*k*s-3*k-(2*math.sin(i*math.pi/2+j)),32*k)
        if devant:
            for j in range(10):
                h=(j*19+(i-4)*9)%72
                if h<64*k:eclat(im,PX+(-1)**j*(26+(j*11)%22),PY-8-h,((255,226,130),(246,130,44))[j%2])
    if M=='attaque' and not devant and i in(5,6,7): # la trace du sabre
        cx,cy=PX+12,PY-52;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-88,-16),(-60,34),(-14,40))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<52)&(d>52-13*f)
        im[z]=((255,250,236,235),(240,240,246,200),(200,206,222,120))[i-5]
if __name__=='__main__':m.planche(pose,effets,'gu_planche.png')
