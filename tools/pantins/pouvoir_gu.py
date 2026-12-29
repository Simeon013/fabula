"""Maquette du pouvoir « Lames » de Gu : la forge s'ouvre, une roue de sabres se lève et s'abat sur les huit cases voisines."""
from scene import *;import gu as gg
BRAISE=np.array((255,132,40.));JAUNE=np.array((255,214,120.));BLANC=np.array((255,246,220.))
palette(gg.m,[gg.pose(k,i) for k,i in(('repos',0),('pouvoir',6),('attaque',6))])
def petit(h): # le gubasa, poignée en haut, à la hauteur voulue
    a=np.array(Image.open(gg.D+'/gubasa.png')).astype(np.float32);v=a[...,3]>0;a[...,:3]*=v[...,None];w=int(a.shape[1]*h/a.shape[0]);q=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);q[...,:3]=np.clip(q[...,:3]*255/np.maximum(q[...,3:],1),0,255);q[...,3]=q[...,3]>125;return np.pad(q,((2,2),(2,2),(0,0)))
SA={h:petit(h) for h in(58,74)}
def sabre(im,x,y,ang,h=58,feu=0,al=1,coupe=None):
    """centre en x,y ; ang 0 = pointe vers le bas ; coupe : rien n'est dessiné sous cette ligne (la lame sort de terre)"""
    a=SA[h];n=int(np.hypot(*a.shape[:2]))+4;M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),-ang,1);M[:,2]+=(n/2-a.shape[1]/2,n/2-a.shape[0]/2);w=cv2.warpAffine(a,M,(n,n),flags=cv2.INTER_NEAREST);m=w[...,3]>.5;v=nd.binary_dilation(m)&~m;c=w[...,:3].copy();bas=np.clip((w[...,3]>.5)*1.,0,1);c[m]=np.minimum(c[m]*(1+.12*feu)+np.array((60,22,0))*feu*.6,255);c[v]=mw.CONTOUR;m|=v
    X0,Y0=int(round(x-n/2)),int(round(y-n/2));yy,xx=np.where(m);Y_,X_=yy+Y0,xx+X0;k=(X_>=0)&(X_<W)&(Y_>=0)&(Y_<(H if coupe is None else min(H,coupe)));im[Y_[k],X_[k]]+=(c[yy[k],xx[k]]-im[Y_[k],X_[k]])*al
rs=np.random.RandomState(7);FISS=[]
for j in range(11): # fissures de forge qui partent de ses pieds
    a=2*math.pi*j/11+rs.rand()*.35;x,y,d=0.,0.,0.;L=[(0,x,y)]
    for _ in range(13):a+=rs.uniform(-.5,.5);s=rs.uniform(9,17);x+=math.cos(a)*s;y+=math.sin(a)*s*.5;d+=s;L.append((d,x,y))
    FISS.append(L)
    if j%2:
        k=L[5];b=a+rs.choice([-1,1])*.9;x,y,d=k[1],k[2],k[0];Q=[k]
        for _ in range(6):b+=rs.uniform(-.4,.4);x+=math.cos(b)*11;y+=math.sin(b)*5.5;d+=11;Q.append((d,x,y))
        FISS.append(Q)
def fissures(im,r,f):
    for e,c,k in((9,BRAISE,.25),(5,(150,34,16),1),(3,BRAISE,1),(1,JAUNE,1)):
        m=np.zeros((H,W),np.uint8)
        for L in FISS:
            for (d,x,y),(d2,x2,y2) in zip(L,L[1:]):
                if d2<r:cv2.line(m,(int(CX+x),int(CY+y)),(int(CX+x2),int(CY+y2)),1,e)
        m=m>0;im[m]+=(np.array(c)-im[m])*f*k
CASES=[(dx,dy) for dy in(-1,0,1) for dx in(-1,0,1) if dx or dy];N=72;CO=2.12
def image(i):
    t=i/20;im=FD.copy();nuit=lis(0,.45,t)*(1-lis(2.95,3.4,t));im*=1-nuit*np.array((.56,.68,.66));f=lis(.1,.4,t)*(1-lis(2.75,3.2,t))
    tr=int(round(4*math.sin(t*95)*max(0,1-(t-CO)/.35))) if CO<=t<CO+.35 else 0
    halo(im,CX,CY,170,BRAISE,.4*f);fissures(im,30+210*lis(.12,.95,t),f)
    for j in range(46): # braises
        h=(j*41+i*(4+j%4))%170;x=CX+math.sin(j*3.7)*170+4*math.sin(i*.3+j)
        if f>.2:carre(im,x,CY+40-h,2+(j%5==0),(JAUNE,BRAISE)[j%2])
    HX,HY=CX,CY-122;lev=lis(.45,.95,t);vol=lis(.98,1.42,t);roue=vol*(1-lis(1.9,2.0,t))
    devant=[]
    if t<1.95:
        rot=.35*t+3.1*max(0,t-1.1)**1.5
        if roue>.6:
            g=(roue-.6)/.4;rayons(im,HX,HY,16,rot*.5,BRAISE,.6*g,260);halo(im,HX,HY,96,JAUNE,.62*g)
            d=np.hypot(X-HX,Y-HY);im[(d<27*g)&(d>22*g)]=(255,206,110);im[d<=22*g]=(110,34,20);lum(im,palier(np.clip(1.3-d/20,0,1))*(d<22*g),JAUNE)
        for j in range(16):
            a=2*math.pi*j/16;gx,gy=CX+88*math.cos(a),CY+2+33*math.sin(a);b=a+rot;R=58
            x=gx+(HX+R*math.cos(b)-gx)*vol;y0=gy-29+58*(1-lev);y=y0+(HY+R*math.sin(b)-y0)*vol
            ang=180+((math.degrees(b)+90-180+180)%360-180)*vol # pointe en haut, puis pointe vers l'extérieur
            if lev>0:
                q=(im,x,y,ang,58,.55*(1-vol)+.12,1,int(gy+2) if vol==0 else None)
                (devant.append(q) if math.sin(a)>0 and vol<.3 else sabre(*q))
    A,B=gg.pose('pouvoir',6),gg.pose('attaque',6);E=gg.pose('repos',0)
    def pluie(arriere):
        for n,(dx,dy) in enumerate(CASES):
            if (dy<0)!=arriere:continue
            gx,gy=CX+dx*64,CY+dy*64;k=min(1,max(0,(t-1.9)/(CO-1.9)))**2;fin=lis(2.6,2.95,t);y=-60+(gy-30+60)*k+44*fin
            if fin<1:sabre(im,gx+tr,y,0,74,max(0,.8-(t-CO)*1.2) if t>CO else .8,1-fin*.5,int(gy+2) if k==1 else None)
            if k<1 and y>0:lum(im,(np.abs(X-gx)<5)*(Y<y-30)*(Y>y-150)*.5,JAUNE)
            z=(t-CO)/.45
            if 0<=z<1:
                e=np.hypot((X-gx)/(40*z+10),(Y-gy)/(16*z+4));lum(im,((e<1)&(e>.74))*(1-z),JAUNE)
                for j in range(9):a=-.3-2.5*j/8;v=52*z;carre(im,gx+math.cos(a)*v,gy+math.sin(a)*v+34*z*z,4-int(3*z),((120,62,40),BRAISE,JAUNE)[(j+n)%3])
    if t>=1.9:pluie(True) # les trois lames du fond passent derrière lui
    q=entre(E,A,lis(.1,.55,t)) if t<1.85 else entre(A,B,lis(1.85,2.08,t)) if t<2.6 else entre(B,E,lis(2.6,3.05,t));q['v']='pouvoir' if .3<t<2.7 else 'calme';perso(im,gg.m,q,tr)
    for q in devant:sabre(*q)
    if t>=1.9: # les huit lames géantes tombent
        pluie(False)
        z=(t-CO)/.5
        if 0<=z<1:e=np.hypot((X-CX)/(230*z+20),(Y-CY)/(110*z+10));lum(im,((e<1)&(e>.93))*(1-z),BLANC)
    c=max(0,1-abs(t-CO-.02)/.09)
    if c:im+=(np.array((255,226,176))-im)*(.62*c)
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':ecrit(image,N,'Lames : le fer frappe tout ce qui entoure Gu',(255,190,110),sys.argv[2],sys.argv[3],(5,11,16,21,25,30,36,40,42,44,50,60),(8,20,34,40,46,60,71))
