"""Maquette du pouvoir « Porte fermée » de Legba. pouvoir_legba.py pouvoir_fond.png sortie.gif controle.png"""
import sys,cv2;from pouvoir_mawu import *
import legba as lg
OCRE=np.array((255,206,112.));BLANC=np.array((255,244,214.));SANG=np.array((206,58,40.))
def fabrique():
    """la porte : deux battants de terre rouge cintrés, bordés de cauris, losanges en relief, croisée des chemins au centre"""
    h,w=196,172;y,x=np.mgrid[0:h,0:w].astype(float);u=np.abs(x-w/2+.5);haut=58*(1-np.sqrt(np.clip(1-(u/(w/2))**2,0,1)));m=y>=haut+1;o=np.zeros((h,w,3))
    bruit=np.random.RandomState(4).rand(h//4+1,w//4+1).repeat(4,0).repeat(4,1)[:h,:w];o[:]=(150,62,38);o[bruit>.72]=(164,72,44);o[bruit<.2]=(136,52,34)
    dist=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);cad=(dist<17);o[cad]=(104,38,28);o[(dist>=17)&(dist<20)]=(206,110,62);o[dist<4]=(196,98,56) # cadre et arêtes
    a,b=(x%43)-21.5,((y-20)%44)-22;q=np.abs(a)+np.abs(b)*.98;L=(dist>=22)&(u>5);o[L&(q<17)]=(116,42,30);o[L&(q<13)]=(186,88,52);o[L&(q<13)&(a+b<-4)]=(214,122,74);o[L&(q<4)]=(255,214,120)
    o[(u<5)&m]=(92,32,26);o[(u<2)&m]=(40,14,16)
    def cauri(cy,cx,r=5):
        e=((x-cx)/(r*.8))**2+((y-cy)/r)**2;o[(e<1.5)&m]=(50,18,20);o[e<1]=(244,234,212);o[(e<1)&(x>cx+1.5)]=(204,190,168);o[(np.abs(x-cx)<.9)&(np.abs(y-cy)<r*.6)]=(120,70,52)
    c=[(yy_,s) for yy_ in range(h-9,56,-13) for s in(10,w-11)];[cauri(*k) for k in c]
    for t in np.linspace(.14,math.pi-.14,17):cauri(58-48.5*math.sin(t)+.5,w/2-.5-(w/2-10.5)*math.cos(t))
    d=np.hypot(x-w/2+.5,y-104);z=(d<27)&m;o[z]=(70,24,24);o[(d<27)&(d>23)]=(255,214,120);k=(np.abs(x-w/2+.5)<4)|(np.abs(y-104)<4);o[(d<=23)&k]=(255,206,110);o[(d<7)]=(255,250,226)
    v=nd.binary_dilation(m,iterations=2)&~m;o[v]=mw.CONTOUR;return o,m|v,d<27
PO,PM,PS=fabrique()
def reduite(w,h):
    a=cv2.resize(np.dstack([PO*PM[...,None],PM*255.]).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);m=a[...,3]>128;o=a[...,:3]*255/np.maximum(a[...,3:],1);v=nd.binary_dilation(np.pad(m,2),iterations=1);M=np.pad(m,2);O=np.pad(o,((2,2),(2,2),(0,0)));O[v&~M]=mw.CONTOUR;return O,v
def plaque(im,o,m,x,bas,visible=1.,lueur=0):
    """pose un morceau de porte, x au centre, dont la part visible sort du sol"""
    h,w=m.shape;n=int(h*visible);X0,Y0=int(round(x-w/2)),int(round(bas-n));s0=np.s_
    for j in range(max(0,-Y0),n):
        if Y0+j>=H:break
        k=m[j].copy();c=np.arange(w)+X0;k&=(c>=0)&(c<W);im[Y0+j,c[k]]=o[j,k]*(1-lueur*.35)+OCRE*lueur*.35
G=w_=PO.shape[1]//2
_ps=[lg.pose('pouvoir',i) for i in(0,3,6)];lg.m.pal=Image.fromarray(np.clip(np.concatenate([(lambda r:r[0][r[1]])(lg.m.reduit(lg.m.corps(q))) for q in _ps]),0,255).astype(np.uint8)[None]).quantize(56,Image.MEDIANCUT,kmeans=3)
def bras(t):
    O_=lis(.1,.6,t)*(1-lis(1.36,1.5,t));F_=lis(1.36,1.5,t)*(1-lis(2.5,3.05,t));s=math.sin(t*5)*O_;b=-10*O_
    return dict(y=b-3*s,bL=-84*O_-4*s-62*F_,aL=-52*O_-34*F_,bP=84*O_+4*s-44*F_,aP=52*O_-52*F_,pen=-3*O_+5*F_,tete=-6*O_+3*F_,ond=9*s-8*F_,ph=t*6,v='pouvoir' if .3<t<2.8 else 'calme',pP=(0,b-3*s,6*O_),pL=(0,b-3*s,4*O_))
N=72
def image(i):
    t=i/20;im=FD.copy();nuit=lis(0,.45,t)*(1-lis(2.95,3.35,t));im*=1-nuit*np.array((.60,.66,.58))
    # les quatre routes, le long des cases
    r=lis(.1,.75,t)*(1-lis(2.6,3.1,t))
    if r>0:
        d=np.maximum(np.abs(X-CX),np.abs(Y-CY+6)*1.);A,B=np.abs(X-CX),np.abs(Y-CY+6);ch=((A<25)|(B<25))&(d<260*r);bo=((A<28)|(B<28))&~((A<25)|(B<25))&(d<260*r)
        lum(im,ch*.30*(1-d/420),SANG);lum(im,bo*.85*(1-d/420),OCRE);p=((d-t*110)%46<7)&((A<4)|(B<4))&(d<250*r)&(d>30);lum(im,p*.9,BLANC)
    ouv=lis(.55,1.2,t);cl_=1 if t>=1.5 else (lis(1.32,1.5,t)**2);fin=lis(2.35,2.75,t);choc=max(0,1-abs(t-1.52)/.09);tr=int(round(4*math.sin(t*90)*max(0,1-(t-1.5)/.35))) if 1.5<=t<1.85 else 0
    base=CY-12
    if 0<ouv and fin==0:
        for s,o,m in((-1,PO[:,:G],PM[:,:G]),(1,PO[:,G:],PM[:,G:])):
            x=CX+s*(G/2+74*(1-cl_));plaque(im,o,m,x+tr,base,ouv,max(0,1-(t-1.5)/.5) if t>1.5 else 0)
            e=np.hypot((X-x)/(G*.6),(Y-base)/7);lum(im,palier(np.clip(1.2-e,0,1)*(1 if ouv<1 else .4)),OCRE)
            for j in range(14): # la terre roule au pied des battants
                h=(j*13+i*3)%22;q=ouv*(1-ouv)*4 if t<1.3 else 0
                if h<20*q:xx=int(x-G/2+j*6);yy=int(base+3-h);im[yy:yy+3,max(0,xx):xx+3]=((150,70,44),(206,120,74))[j%2]
        if t>=1.5: # la porte est fermée : le signe du carrefour flamboie
            k=1-lis(2.1,2.35,t)*.4;cy=base-196+104;rayons(im,CX+tr,cy,8,t*.5,OCRE,.62*k*(1-lis(1.55,2.35,t)*.4),300);halo(im,CX+tr,cy,74,BLANC,.7*k)
            lum(im,(np.abs(X-CX-tr)<1.5)*(Y>base-180)*(Y<base)*.9*k,BLANC)
    # les trois portes de garde : la case choisie et ses deux côtés
    for n,(gx,gy) in enumerate(((CX+64,CY-64),(CX+64,CY-128),(CX+64,CY))):
        a=2.35+n*.09;v=lis(a,a+.32,t)
        if v>0:
            wd,hd=int(172+(50-172)*v),int(196+(58-196)*v);o,m=reduite(wd,hd);plaque(im,o,m,CX+(gx-CX)*v,base+(gy+4-base)*v-26*math.sin(math.pi*v),1,.5*(1-lis(a+.3,a+.8,t)))
            z=t-(a+.32)
            if 0<z<.3:e=np.hypot((X-gx)/(44*z/.3+8),(Y-gy-4)/(15*z/.3+3));lum(im,((e<1)&(e>.72))*(1-z/.3),BLANC)
            if v==1 and nuit>0:halo(im,gx,gy-24,40,OCRE,.35*nuit)
    q=lg.m;c,a=q.reduit(q.corps(bras(t)));o,a=q.finit(c,a);coller(im,o[...,:3].astype(float),a)
    if 1.5<=t<2.1: # poussière du choc
        z=(t-1.5)/.6
        for j in range(44):
            s=-1 if j%2 else 1;v=(.35+(j*17%23)/23);x=int(CX+s*(8+v*175*z**.6));y=int(CY-4-(j*7%11)*9*z*(1-z)*1.6*v+(j%5)*2);k=5-int(4*z)
            if 0<x<W-6 and 0<y<H-6 and k>0:im[y:y+k,x:x+k]=((206,150,104),(150,84,54),(240,206,150))[j%3]
    if choc:im+=(np.array((255,240,206))-im)*(.62*choc)
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex:R_=list(ex.map(image,range(N),chunksize=6))
    P=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);O=[]
    for r in R_:
        q=Image.fromarray(r).resize((W*2,H*2),0);d=ImageDraw.Draw(q);d.rectangle((0,0,W*2,36),fill=(26,20,18));d.text((12,5),'Porte fermée : le passage est bloqué 2 tours',font=P,fill=(255,214,120));O.append(q)
    B=Image.new('RGB',(W*4,H*3))
    for n,k in enumerate((6,13,17,22,27,29,31,36,49,52,56,70)):B.paste(O[k].resize((W,H)),(n%4*W,n//4*H))
    B.save(sys.argv[3]);p=Image.new('RGB',(W*2,H*2*6))
    for n,k in enumerate((8,20,30,38,52,70)):p.paste(O[k],(0,H*2*n))
    p=p.quantize(255);Q=[o.quantize(palette=p,dither=0) for o in O]+[O[-1].quantize(palette=p,dither=0)];Q[0].save(sys.argv[2],save_all=True,append_images=Q[1:],duration=[50]*N+[700],loop=0)
