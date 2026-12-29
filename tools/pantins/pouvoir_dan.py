"""Maquette du pouvoir « Arc-en-ciel » de Dan : son corps enjambe la rivière et devient un pont. pouvoir_dan.py pouvoir_fond_dan.png sortie.gif controle.png"""
import dan as dn;from scene import *
DX=-95;SX=105;SH=np.array(Image.open('shango_en_jeu.png').convert('RGBA')).astype(float);BL=np.array((246,250,255.));NUIT=np.array((16,20,62.))
ARC=np.array(dn.ARC,float);A0,A1=112,352;MX=(A0+A1)/2;DA=(A1-A0)/2;SOL=234
D_=dn.m;_t=np.zeros((dn.HA,dn.WA,4),np.float32)
for o in(cv2.warpAffine(D_.p['mach'],dn.R(8,(540,190))[:2],(dn.WA,dn.HA)),cv2.warpAffine(D_.p['langue'],dn.R(6,(561,197))[:2],(dn.WA,dn.HA)),D_.VIS['pouvoir']):_t=o+_t*(1-o[...,3:])
def tete(x,y,ang,e):
    """la tête de Dan, posée au bout de l'arc et tournée dans son sens"""
    q=4;M=np.array([[e*q,0,(80-e*470)*q],[0,e*q,(80-e*140)*q],[0,0,1]])@dn.R(ang,(470,140));o=cv2.resize(cv2.warpAffine(_t,M[:2],(160*q,160*q)),(160,160),interpolation=cv2.INTER_AREA);a=o[...,3]>.5;return o[...,:3]/np.maximum(o[...,3:],.01),a
def colle(im,o,a,x,y):
    v=nd.binary_dilation(a,iterations=2)&~a;o=o.copy();o[v]=dn.CONTOUR;a=a|v;yy,xx=np.nonzero(a);Y_,X_=yy+int(round(y))-80,xx+int(round(x))-80;k=(Y_>=0)&(Y_<min(H,SOL+7))&(X_>=0)&(X_<W);im[Y_[k],X_[k]]=o[yy[k],xx[k]]
def arche(im,b,tip,R_,lu,t,f=1.):
    """b : hauteur ; tip : part déjà tracée ; R_ : demi-épaisseur ; lu : 0 corps de serpent, 1 lumière"""
    u=(X-MX)/DA;yc=SOL-b*(1-u*u);p=2*b*u/DA;d=-(Y-yc)/np.sqrt(1+p*p);z0=(np.abs(d)<R_)&(X>A0)&(X<A0+(A1-A0)*tip);bo=(np.abs(d)<R_+2.5)&(X>A0)&(X<A0+(A1-A0)*tip)&~z0
    sol=Y<SOL+4+3*np.sqrt(np.clip(1-((np.abs(X-MX)-DA+12)/16)**2,0,1));z0&=sol;bo&=sol;xs=np.linspace(A0,A1,500);ps=2*b*((xs-MX)/DA)/DA;s=np.interp(X[0],xs,np.r_[0,np.cumsum(np.sqrt(1+ps[1:]**2)*(xs[1]-xs[0]))]);s=np.broadcast_to(s,X.shape);w=(d+R_)/(2*R_) # 0 ventre, 1 dos
    c=np.zeros((H,W,3));bl=np.array((34,58,142.));c[:]=bl;n=np.clip(((1-w)*1.0/(.16+.84*lu)*1.*6 if lu==0 else (1-w)*6),0,5.99).astype(int)
    if lu<1: # corps : crinière, arc-en-ciel sur le dos, écailles bleues, ventre doré
        q=np.clip((.97-w)/.36*6,0,5.99).astype(int);z=(w>.61);c[z]=ARC[q[z]];z=w<.2;c[z]=(226,190,120);c[z&((s%9)<1.6)]=(120,84,52)
        r=np.floor(d/4.5);ec=((s+(r%2)*4)%8<1.4)|((d%4.5)<1.);z=(w>=.2)&(w<=.61);c[z&ec]=(14,18,60);c[z&~ec&((w>.44))]=(48,82,176);z=(w>.61)&ec;c[z]*=.78
    if lu>0:
        L=ARC[n]*1.0+(255-ARC[n])*.18;g=((s-t*90)%64)/64;L=L+(255-L)*(np.clip(1-np.abs(g-.5)*7,0,1)*.6)[...,None];r=np.floor(d/4.5);ec=((s+(r%2)*4)%8<1.4);L[ec]*=.9;c=c*(1-lu)+L*lu
    if lu<1:cr=(d>=R_-1)&(d<R_+3+6*(1-((s%12)/12)))&(X>A0+4)&(X<A0+(A1-A0)*tip)&sol;im[cr]=im[cr]*(lu)+np.array((226,52,64))*(1-lu)
    halo_=np.clip(1-(np.abs(d)-R_)/26,0,1)*(np.abs(d)>=R_)*(X>A0-6)*(X<A0+(A1-A0)*tip+6)*sol;lum(im,palier(halo_*(.22+.3*lu)*f),ARC[2]*.4+BL*.6)
    im[bo]=im[bo]*(1-f)+(np.array((255,255,255.))*lu+np.array((14,12,28.))*(1-lu))*f;im[z0]=im[z0]*(1-f)+c[z0]*f
    # le reflet dans la rivière
    e=(Y>SOL+6)&(X>138)&(X<328);v=np.clip((SOL+12+b*.42*(1-u*u)-Y)/7+3*0,None,None);k=np.floor((SOL+16+b*.4*(1-u*u)-Y+2*np.sin(Y/3+t*6))/5);m=e&(k>=0)&(k<6)&(X<A0+(A1-A0)*tip);im[m]=im[m]*(1-.42*f)+ARC[np.clip(k,0,5).astype(int)][m]*.42*f
    return lambda x:SOL-b*(1-((x-MX)/DA)**2)-R_*math.sqrt(1+(2*b*(x-MX)/DA/DA)**2),lambda x:math.degrees(math.atan2(2*b*(x-MX)/DA/DA,1))
base=dn.pose('repos',0);G_=dn.pose('pouvoir',8);G_={k:v for k,v in G_.items() if k not in('L','z')};palette(dn.m,[base,G_]);N=88
def heros(im,x,y,i,marche):
    o=SH[80 if marche else 0:160 if marche else 80,(i//2)%12*80:(i//2)%12*80+80];o=cv2.resize(o,(160,160),interpolation=cv2.INTER_NEAREST);a=o[...,3]>120;e=np.hypot((X-x)/22,(Y-y)/7);im[e<1]*=.72;yy,xx=np.nonzero(a);Y_,X_=yy+int(round(y))-140,xx+int(round(x))-82;k=(Y_>=0)&(Y_<H)&(X_>=0)&(X_<W);im[Y_[k],X_[k]]=o[yy[k],xx[k],:3]
def image(i):
    t=i/20;im=FD.copy();n=lis(0,.45,t)*(1-lis(3.0,3.6,t));im+=(NUIT-im)*(.58*n)
    for j in range(46): # pluie fine : l'arc-en-ciel naît du ciel mouillé
        if n>.1:x=(j*71+i*5)%W;y=(j*113+i*17)%H;lum(im,((np.abs(X-x+(Y-y)*.3)<.9)&(Y>y)&(Y<y+12))*.35*n,(170,196,240))
    tip=lis(.55,1.4,t);b=62+110*(1-lis(1.55,2.05,t)**1.);lu=lis(1.5,1.95,t);R_=17-3*lu
    f_=None
    if tip>0:
        rayons(im,MX,SOL-60,10,t*.3,BL,.3*n*lu,300);f_=arche(im,b,tip,R_,lu,t)
        if lu<.75:x=A0+(A1-A0)*tip;y=SOL-b*(1-((x-MX)/DA)**2);an=math.degrees(math.atan2(2*b*(x-MX)/DA/DA,1));o,a=tete(x,y,an*.96-6,.36);o=o*(1-lu)+BL*lu;colle(im,o,a&(np.random.RandomState(2).rand(40,40).repeat(4,0).repeat(4,1)>lu*1.3),x,y)
    c=max(0,1-abs(t-1.42)/.14)
    if c:lum(im,np.ones((H,W))*.3*c,BL)
    for x0,t0 in((A1-6,1.36),(A0+26,1.5)): # les deux pieds du pont touchent la terre
        z=(t-t0)/.55
        if 0<z<1:
            e=np.hypot((X-x0)/(12+56*z),(Y-SOL)/(5+20*z));lum(im,((e<1)&(e>.84))*(1-z),BL)
            for j in range(18):a=-math.pi*(j+.5)/18;h=78*z;carre(im,x0+math.cos(a)*h,SOL+math.sin(a)*h+50*z*z,4-int(2*z),ARC[j%6])
    if tip>=1:
        for j in range(20):u=(j*.381+t*.22)%1;x=A0+(A1-A0)*u;y=SOL-b*(1-((x-MX)/DA)**2)-R_-6-((j*23+i*2)%34);carre(im,x,y,2+(j+i//3)%2,ARC[j%6] if j%2 else BL)
    # Shango attend au bord, puis traverse
    k=lis(2.15,2.45,t);T=min(1,max(0,(t-2.45)/1.35));dev=t<2.15
    def sh():
        if T>0:x=140+(A1+8-140)*T;y=min(SOL,f_[0](min(x,A1-1))+7);heros(im,x,y,i,T<1)
        else:heros(im,72+68*k,292-(292-f_[0](140)-7)*k if k>0 else 292,i,k>0)
    L=lis(.05,.6,t)*(1-lis(3.0,3.5,t));p=entre({**base,'ph':t*4,'queue':6*math.sin(t*4),'ond':3},{**G_,'ph':t*4,'la':8*math.sin(t*9)-8,'queue':10+7*math.sin(t*4)},L);p['v']='pouvoir' if .3<t<3.3 else 'calme';
    c_,a=dn.m.reduit(dn.m.corps(p));o,a=dn.m.finit(c_,a);o=o[...,:3].astype(float);yy,xx=np.nonzero(a);X_=xx+SX-72;Y_=yy+CY-136;q=(X_>=0)&(X_<W)&(Y_>=0)&(Y_<H);im[Y_[q],X_[q]]=o[yy[q],xx[q]];sh()
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':ecrit(image,N,'Arc-en-ciel : un pont pour les tiens pendant 3 tours',(255,226,130),sys.argv[2],sys.argv[3],(8,14,18,22,27,33,38,43,51,60,70,86),(16,22,30,44,60,86))
