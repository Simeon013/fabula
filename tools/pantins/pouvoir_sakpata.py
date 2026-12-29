"""Maquette du pouvoir « Fièvre » de Sakpata : un tourbillon de terre et de grains, chassé d'un coup de balai, qui passe d'un ennemi à l'autre."""
from scene import *;import sakpata as sk
TERRE=np.array((196,66,40.));OCRE=np.array((240,156,76.));BLANC=np.array((255,244,224.))
palette(sk.m,[sk.pose(k,i) for k,i in(('repos',0),('pouvoir',6),('attaque',6))])
rs=np.random.RandomState(3);G=640;gh=rs.rand(G)**.8;ga=rs.rand(G)*2*math.pi;gr=.72+.4*rs.rand(G);gc=rs.choice(5,G,p=[.34,.24,.2,.12,.1]);COUL=np.array([(150,44,30),(198,74,42),(236,146,70),(255,244,224),(96,30,28)],float);N=74
CIB=(CX+128,CY);SUI=[(CX+128,CY+64),(CX+64,CY+64)]
def tourbillon(im,x,base,k,t,disp,avant):
    """moitié arrière puis moitié avant, pour que le personnage soit vraiment dedans"""
    HT=196*k
    if HT<8:return
    if not avant:
        b0=(12+66*np.clip((base-Y)/HT,0,1)**1.25)*k;cour=.3*b0*np.sqrt(np.clip(1-((X-x)/np.maximum(b0,1))**2,0,1));Yc=Y-cour;h=np.clip((base-Yc)/HT,0,1);haut_=np.clip((1.02-h)/.3,0,1);R=(12+66*h**1.25)*k+disp*70;s=9*np.sin(h*7-t*8)*h;z=(np.abs(X-x-s)<R)&(Yc<base)&(Yc>base-HT);lum(im,z*haut_*.34*(1-disp)*(1-np.abs(X-x-s)/(R+1)*.4),TERRE)
        b=(np.sin((Yc+(X-x)*.3)/6.5+t*16)>.76);lum(im,z*b*haut_*.34*(1-disp),OCRE)
    a=ga+t*(12-5*gh);R=((12+66*gh**1.25)*gr)*k+disp*(60+50*gr);s=9*np.sin(gh*7-t*8)*gh;px=x+s+R*np.cos(a);py=base-HT*gh+R*.3*np.sin(a)+disp*40*gh
    for j in np.where((np.sin(a)>0)==avant)[0]:
        if (j%100)/100>=disp and not(avant and gh[j]<.55 and j%3):carre(im,px[j],py[j],3+(j%4==0) if gc[j]!=3 else 3,COUL[gc[j]])
def fievre(im,gx,gy,f,t):
    if f<=0:return
    p=.75+.25*math.sin(t*14);e=np.hypot((X-gx)/27,(Y-gy)/11);lum(im,palier(np.clip(1.35-e,0,1)*f*p),TERRE);e=np.hypot((X-gx)/24,(Y-gy+34)/44);lum(im,palier(np.clip(1.1-e,0,1)*.75*f*p),(255,70,44))
    for j in range(11):
        h=(j*17+t*46)%74;carre(im,gx+22*math.sin(j*2.3+t*3),gy-h,3 if j%3 else 4,(BLANC,OCRE,(226,64,44))[j%3]) if h/74<f+.1 else None
def image(i):
    t=i/20;im=FD.copy();nuit=lis(0,.45,t)*(1-lis(3.0,3.45,t));im*=1-nuit*np.array((.46,.66,.70));L=lis(.1,.9,t)*(1-lis(2.6,3.1,t))
    halo(im,CX,CY,210,TERRE,.5*L)
    for n in range(8): # les cercles de points blancs, comme sur sa peau, gagnent toute la terre
        r=24+27*n
        if r<250*lis(.1,1.,t):
            q=10+7*n
            for j in range(q):a=2*math.pi*j/q+(1 if n%2 else -1)*t*.5*(1-n/12);x,y=CX+r*math.cos(a),CY+r*.44*math.sin(a);k=.5+.5*math.sin(t*9-n*1.1);carre(im,x-1,y-1,4 if k>.75 else 3,BLANC*(.62+.38*k)*(L)+im[min(H-1,max(0,int(y))),min(W-1,max(0,int(x)))]*(1-L)) if L>.15 else None
    k=lis(.5,1.25,t);av=lis(1.62,2.02,t);disp=lis(2.05,2.45,t);x=CX+(CIB[0]-CX)*av;base=CY+4;tour=k>0 and disp<1;K=k*(1-.25*av)
    if tour and av<.15:tourbillon(im,x,base,K,t,disp,False)
    A,B,E=sk.pose('pouvoir',6),sk.pose('attaque',6),sk.pose('repos',0);P=sk.pose('attaque',4)
    q=entre(E,A,lis(.1,.6,t)) if t<1.42 else entre(A,P,lis(1.42,1.56,t)) if t<1.56 else entre(P,B,lis(1.56,1.7,t)) if t<2.3 else entre(B,E,lis(2.3,2.8,t));q['v']='pouvoir' if .3<t<2.7 else 'calme';perso(im,sk.m,q)
    if 1.58<t<1.9: # le souffle du balai
        z=(t-1.58)/.32;d=np.hypot(X-CX-10,(Y-CY+46)*1.15);a=np.degrees(np.arctan2(Y-CY+46,X-CX-10));f=np.clip((70-a)/110,0,1);lum(im,((d<74+40*z)&(d>74+40*z-22*f)&(a>-40)&(a<70))*(1-z)*.8,OCRE)
    fievre(im,*CIB,lis(1.95,2.25,t)*(1-lis(3.1,3.5,t)),t)
    if tour and av>=.15:tourbillon(im,x,base,K,t,disp,False)
    if tour:tourbillon(im,x,base,K,t,disp,True)
    for n,(gx,gy) in enumerate(SUI): # la fièvre saute aux voisins
        z=(t-2.3-n*.12)/.3
        if 0<z<1:
            for j in range(9):
                u=min(1,max(0,z*1.35-j*.045));carre(im,CIB[0]+(gx-CIB[0])*u,CIB[1]-26+(gy-CIB[1])*u-40*math.sin(math.pi*u),5-j//2,(BLANC,OCRE,(226,64,44))[j%3])
        z=(t-2.6-n*.12)/.35
        if 0<z<1:e=np.hypot((X-gx)/(38*z+8),(Y-gy)/(15*z+3));lum(im,((e<1)&(e>.72))*(1-z),BLANC)
        fievre(im,gx,gy,lis(2.55+n*.12,2.75+n*.12,t)*(1-lis(3.1,3.5,t)),t)
    c=max(0,1-abs(t-2.05)/.08)
    if c:im+=(np.array((255,214,180))-im)*(.42*c)
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':ecrit(image,N,"Fièvre : la terre brûle un ennemi, puis ses voisins",(255,190,150),sys.argv[2],sys.argv[3],(5,12,18,25,30,33,36,40,44,50,56,64),(14,26,34,42,52,72))
