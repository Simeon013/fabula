"""Maquette du pouvoir « Jugement » d'Heviosso : un bélier d'orage marque la case, puis la foudre tombe. pouvoir_heviosso.py pouvoir_fond.png sortie.gif controle.png"""
import heviosso as hv;from scene import *
AX,AY=328,239;BL=np.array((255,252,228.));OR=np.array((255,214,100.));BR=np.array((240,150,40.));NUIT=np.array((14,16,40.));GX,GY=212,92
def geant(o):
    """la tête du dieu, taillée dans les nuages d'orage"""
    e=1.42;M=np.float32([[e,0,GX-e*310],[0,e,GY-e*98]]);w=cv2.warpAffine(o,M,(W,H));a=w[...,3]>.5;c=w[...,:3]/np.maximum(w[...,3:],.01);l=c.mean(2)/255;cor=(c[...,0]>c[...,2]+45)&(c[...,0]>90);b=np.random.RandomState(5).rand(H//5+1,W//5+1).repeat(5,0).repeat(5,1)[:H,:W]
    n=np.clip(l*np.where(cor,1.25,2.6)+(b-.5)*.14,0,.999);T=np.array([(22,24,56),(38,42,84),(60,66,118),(92,100,158),(140,150,204),(196,206,240)],float);r=T[(n*6).astype(int)];g=(n>.5)&cor;r[g]=r[g]*.55+OR*.45;return r,a
_v=hv.m.VIS;TETES=[geant(_v['calme']),geant(_v['pouvoir'])];E0=(GX+1.42*35,GY+1.42*7);GU=(GX+1.42*62,GY+1.42*58)
FL=nd.distance_transform_edt(TETES[1][1]);BRU=nd.gaussian_filter(np.random.RandomState(9).rand(H//4,W//4),1.6).repeat(4,0).repeat(4,1);BRU=(BRU-BRU.min())/np.ptp(BRU);BAS=(Y-138)/46<BRU+.0;BAS|=(X>GX+30)&(Y<196)
def nuages(im,k,t):
    """plafond de nuages qui descend et roule"""
    if k<=0:return
    b=np.roll(BRU,int(t*26)//4*4,1);d=(b*46+66*k-26)-Y+10*np.sin(X/34+t);z=d>0;T=[(28,30,62),(44,48,90),(66,72,124),(96,104,162)];q=np.clip((d/13).astype(int),0,3)
    for j,c in enumerate(T[::-1]):im[z&(q==j)]=c
def foudre(im,x0,y0,x1,y1,g,l,n=9,amp=34,br=3):
    r=np.random.RandomState(g);L=[(x0+(x1-x0)*k/n+(r.rand()-.5)*amp*(0<k<n),y0+(y1-y0)*k/n) for k in range(n+1)];q=np.zeros((H,W),np.uint8);cv2.polylines(q,[np.array(L,np.int32)],False,1,1);u=np.zeros((H,W),np.uint8)
    for _ in range(br):a=L[r.randint(2,n-1)];s=r.choice((-1,1));cv2.polylines(u,[np.array([a,(a[0]+s*(14+r.randint(20)),a[1]+20),(a[0]+s*(26+r.randint(34)),a[1]+46)],np.int32)],False,1,1)
    d=nd.distance_transform_edt(q==0);e=nd.distance_transform_edt(u==0) if br else d+99;lum(im,palier(np.clip(1-d/(l*7),0,1)*.75),OR);f=np.minimum(d/l,e/(l*.45));im[f<1]=BR;im[f<.75]=OR;im[f<.45]=BL
def marque(im,x,y,k,t,f):
    """la case jugée : anneau d'or et hache double au sol"""
    if k<=0:return
    e=np.hypot((X-x)/(36*k),(Y-y+3)/(15*k));a=np.arctan2((Y-y+3)*2.4,X-x);b=(e<1)&(e>.88)|(e<.74)&(e>.66)|(e<.88)&(e>.74)&(np.cos(8*a+t*3)>.7);lum(im,(e<1)*.35*f,BR);im[b]=im[b]*(1-f)+OR*f
    u,v=(X-x)/k,(Y-y+3)*2.3/k;h=(np.abs(u)<2)&(np.abs(v)<20)|(np.abs(u)>2)&(np.abs(u)<15)&(np.abs(v+4)<3+np.abs(u)*.7);im[h]=im[h]*(1-f)+BL*f
B_=hv.pose('repos',0);G_={k:v for k,v in hv.pose('pouvoir',8).items() if k not in('L','z')};F_={k:v for k,v in hv.pose('attaque',6).items()};F_.update(x=6,v='pouvoir');palette(hv.m,[B_,G_,F_]);N=84
def image(i):
    t=i/20;im=FD.copy();n=lis(0,.5,t)*(1-lis(3.55,4.0,t));im+=(NUIT-im)*(.64*n)
    marque(im,AX,AY,lis(1.35,1.6,t),t,1-lis(3.0,3.3,t));coup=max([0]+[1-(t-c)/.13 for c in(2.45,2.62,2.8) if 0<=t-c<.13])
    # le bélier d'orage prend forme dans le ciel
    k=lis(.45,1.15,t)*(1-lis(3.3,3.75,t));nuages(im,n,t)
    if k>0:
        r,a=TETES[int(t>=2.0)];z=a&BAS&(BRU<k*1.15);v=nd.binary_dilation(z,iterations=3)&~z;im[v]=(18,18,44);im[z]=r[z]+(BL-r[z])*(.28*coup);s=(FL>0)&(FL<3)&z;im[s]=im[s]*.4+np.array((206,216,250))*.6
        o=lis(1.05,1.25,t)*(1-lis(3.3,3.5,t))
        if o>0:x,y=E0;im[(np.abs(X-x)/(15)+np.abs(Y-y)/(7*o+.1))<1]=OR;im[(np.abs(X-x)/9+np.abs(Y-y)/(4*o+.1))<1]=BL;halo(im,x,y,46,OR,.6*o);lum(im,((np.abs(Y-y)<1.2)&(np.abs(X-x)<46*o))*.8,BL)
        for j in range(3): # éclairs dans les nuages
            if (i*7+j*5)%11<2:x=(j*137+i*31)%W;foudre(im,x,0,x+((i*13)%60-30),46+(j*17)%30,i+j*9,1.6,5,16,0)
    if 1.2<=t<1.6: # le regard désigne la case
        q=lis(1.2,1.45,t);x,y=E0;d=np.abs((X-x)*(AY-y)-(Y-y)*(AX-x))/math.hypot(AX-x,AY-y);p=((X-x)*(AX-x)+(Y-y)*(AY-y))/((AX-x)**2+(AY-y)**2);lum(im,((d<2.5+7*p)&(p>0)&(p<q))*.45,OR);im[(d<1.3)&(p>0)&(p<q)]=BL
    # Heviosso lève la hache, puis juge
    L=lis(.1,.6,t);J=lis(2.2,2.42,t)*(1-lis(3.1,3.6,t));fin=lis(3.3,3.8,t);p=entre({**B_,'ph':t*4},{**G_,'ph':t*4,'cape':-24+10*math.sin(t*5)},L*(1-fin));p=entre(p,{**F_,'ph':t*6,'cape':-46+8*math.sin(t*9)},J);p['v']='pouvoir' if .35<t<3.5 else 'calme'
    hv.m.corps(p);g=hv.m.fer;gx,gy=CX-72+g[0],CY-136+g[1]
    if .55<t<2.2 and (i//2)%3!=2:foudre(im,gx+(i*17%30)-15,40,gx,gy-12,i//2,2.2,6,20,1);halo(im,gx,gy,40,OR,.5)
    e=np.hypot((X-CX)/(62*L*(1-fin)+1),(Y-CY+2)/(23*L*(1-fin)+1));a=np.arctan2((Y-CY+2)*2.6,X-CX);b=(e<1)&(e>.93)|(e<.8)&(e>.76)|(e<.93)&(e>.8)&(np.cos(10*a+t*3)>.75)
    if L>0 and fin<1:im[b]=im[b]*.2+OR*.8;lum(im,(e<.76)*.16,OR)
    perso(im,hv.m,p)
    for c,l,s in((2.45,8,3),(2.62,11,8),(2.8,7,5)): # la foudre tombe de la gueule du bélier
        d=t-c
        if 0<=d<.14:foudre(im,AX+(s-5)*16,0,AX,AY-2,s*5+i//2,l-d*28,10,40,3);foudre(im,GU[0],GU[1],AX,AY-2,s*3+i,l*.6-d*14,5,20,0);im+=(BL-im)*(.24*(1-d/.14))
    for c,x in((2.62,AX-64),(2.7,AX+58)): # et sur les cases voisines
        if 0<=t-c<.16:foudre(im,x+20,0,x,AY-4,i*3+int(x),3.4,8,26,1);halo(im,x,AY,38,OR,.6)
    if 2.45<=t<3.35:
        z=(t-2.45)/.9;
        for q in(0,.22):
            u=(z-q)/(1-q)
            if u>0:e=np.hypot((X-AX)/(18+92*u),(Y-AY)/(7+36*u));lum(im,((e<1)&(e>.86))*(1-u),BL if q else OR)
        for j in range(34):u=(j*19%34)/34;a=-math.pi*(.08+.84*u);h=(60+70*(j%3))*z;carre(im,AX+math.cos(a)*h,AY-8+math.sin(a)*h*1.15+150*z*z,5-int(3*z),(BL,OR,BR,np.array((70,52,44.)))[j%4])
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':ecrit(image,N,'Jugement : la foudre tombe au tour suivant',(255,220,120),sys.argv[2],sys.argv[3],(6,13,18,24,26,31,40,46,49,53,57,72),(12,22,30,44,49,82))
