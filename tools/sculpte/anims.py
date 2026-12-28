import numpy as np
from horus import *
def mel(a,b,t):return {k:(a[k] if k=='oeil' else a[k]*(1-t)+b[k]*t) for k in a}
def pose(**k):P=base();P.update(k);return P
R=base()
def repos(i):
    a=2*np.pi*i/9;s=np.sin(a);P=base();P.update(respire=.45*s,hip=A(0,20.3+.12*s,0),pan=.35*np.sin(a-1),aile=.015+.015*np.sin(a-.6),nod=1.5*np.sin(a-.8),oeil=2 if i==6 else 0)
    P['main_p']=R['main_p']+A(0,.4*s,0);P['main_l']=R['main_l']+A(0,.35*s,0);P['lc']=2-.35*s;return P
def marche(i):
    if i==0:return base()
    f=2*np.pi*(i-1)/8;P=base();Lp=6.4
    def pied(ph,z):
        c=np.cos(ph);lev=max(0,-np.sin(ph));return A(Lp*c+.3,3.4*lev,z),(-24*max(0,-np.sin(ph+.5)) if False else (38*max(0,-np.cos(ph))*(1 if np.sin(ph)<=.35 else .4) -16*max(0,np.cos(ph))*(np.sin(ph)<.2)))
    p1,t1=pied(f,2.7);p2,t2=pied(f+np.pi,-2.7)
    P.update(yaw=24,pied_p=p1,pied_l=p2,tp=t1,tl=t2,hip=A(.4,19.5+.55*np.cos(2*f+np.pi),0),lean=8,twist=-11*np.cos(f),
      main_p=A(-1-6.*np.cos(f),18.6+.9*abs(np.cos(f)),8.4),main_l=A(8.6+.9*np.cos(f),25.3+.4*np.cos(2*f),-6.6),lance=A(.16,1,0),lc=.5,
      pan=.9*np.sin(f*2),aile=.05+.035*np.sin(2*f),nod=2,respire=0.);P['ty']=5*np.cos(f);return P
arme=pose(yaw=44,hip=A(-3.4,18.6,0),lean=-5,twist=16,pied_p=A(-6.6,0,3.4),pied_l=A(4,0,-3),main_l=A(4.6,26.2,1.5),main_p=A(-9.2,25.6,7),lance=A(1,.04,-.4),lc=-8.,nod=-3,aile=.16,pan=-.9,ty=-22)
elan=pose(yaw=34,hip=A(1.5,18.,0),lean=8,twist=2,pied_p=A(-7,0,3.2),pied_l=A(8,3.,-3),main_l=A(11,26,-2),main_p=A(-2.6,25.6,3.5),lance=A(1,.03,-.4),lc=-7.,aile=.32,pan=-1.5,nod=4,ty=-6)
frappe=pose(yaw=20,hip=A(5.4,16.2,0),lean=19,twist=-20,pied_p=A(-7.6,0,3),pied_l=A(12.2,0,-3),tp=26,main_l=A(17.4,24.6,-2.5),main_p=A(7.2,24.4,2),lance=A(1,.0,-.32),lc=-6.,aile=.4,pan=-2.2,nod=10,ty=8)
def attaque(i):
    P=[R,mel(R,arme,.55),arme,elan,frappe,mel(frappe,pose(**{**frappe,'hip':A(5.9,16,0)}),1),mel(frappe,R,.35),mel(frappe,R,.7),mel(frappe,R,.93)][i];P=dict(P);P['oeil']=1 if i in(3,4,5) else 0
    if i in(6,7):P['aile']=[.26,.12][i-6]
    return P
bas=pose(yaw=44,hip=A(-.5,16.2,0),lean=16,pied_p=A(-3.6,0,3.4),pied_l=A(3.6,0,-3.2),main_p=A(-3,16,10),main_l=A(8,23,-7),nod=12,aile=.06,lc=4.)
vol=pose(yaw=62,hip=A(0,27.4,0),lean=-3,pied_p=A(-3.2,6.6,2.8),pied_l=A(1.2,8.8,-2.6),tp=48,tl=42,main_p=A(4,22,14.5),main_l=A(5,39.5,-10),lance=A(.1,1,-.05),lc=-4.,aile=1.,nod=-6)
def pouvoir(i):
    P=[R,mel(R,bas,.7),bas,mel(bas,vol,.6),vol,vol,vol,vol,mel(vol,R,.62)][i];P=dict(P);P['oeil']=1 if 2<=i<=7 else 0
    if 3<=i<=7:P['batt']=[-.4,.9,.35,-.5,.3][i-3];P['hip']=P['hip']+A(0,[0,0,.9,1.3,.6][i-3],0);P['pan']=[0,-.8,.4,.8,.1][i-3]
    if 4<=i<=7:d=[0,.9,1.3,.6][i-4];P['pied_p']=P['pied_p']+A(0,d,0);P['pied_l']=P['pied_l']+A(0,d,0);P['main_l']=P['main_l']+A(0,d*.6,0);P['main_p']=P['main_p']+A(0,d,0)
    return P
choc=pose(yaw=46,hip=A(-4.8,17.8,0),lean=-24,twist=14,pied_p=A(-8.6,0,3.2),pied_l=A(3.4,1.8,-3),tl=-22,main_p=A(-9,28,13),main_l=A(5.4,28.5,-8),lance=A(-.34,1,0),lc=0.,nod=-22,aile=.34,pan=2.4)
def touche(i):
    P=dict([R,mel(R,choc,.65),choc,choc,mel(choc,R,.12),mel(choc,R,.35),mel(choc,R,.6),mel(choc,R,.82),mel(choc,R,.95)][i]);P['oeil']=2 if 1<=i<=4 else 0
    if i==3:P['main_p']=P['main_p']+A(-.6,-1,0);P['nod']=-16;P['aile']=.26
    return P
F=dict(repos=repos,marche=marche,attaque=attaque,pouvoir=pouvoir,touche=touche)
CR,OR,AM,BL=(255,250,214),(255,220,98),(238,172,41),(155,212,250)
def effets(k,i,im,X,pj):
    sz=len(im)
    def d(x,y,c,dessous=False,a=255):
        x,y=int(x),int(y)
        if 0<=x<sz and 0<=y<sz and not(dessous and im[y,x,3]==255):im[y,x]=(*c,a)
    if k=='attaque' and i in(4,5,6):
        x,y=pj(X['pointe']);g=[15,9,4][i-4];x0=x-[30,16,6][i-4]
        if i<6:
            for a in range(x0,x+g):
                u=(a-x0)/(x+g-x0);e=(2.6 if i==4 else 1.4)*np.sin(np.pi*u**1.7)
                for b in range(-3,4):
                    if abs(b)<=e:d(a,y+b,CR if abs(b)<=e-1.2 or i==4 and b==0 else OR,dessous=a<x-9)
            for q in range(3,[9,6][i-4]):
                for sx,sy in((1,1),(1,-1),(-.3,1),(-.3,-1)):d(x+2+sx*q*.8,y+sy*q*.8,CR if q<5 else AM)
        else:
            for a,b in((6,-6),(9,2),(4,7),(11,-3)):d(x+a,y+b,OR)
    if k=='pouvoir' and i>=2:
        cx,cy=pj(X['centre']);cy-=4;r=[0,0,5,13,19,21,20,21,15][i]
        for y in range(sz):
            for x in range(sz):
                q=np.hypot(x-cx,y-cy)
                if q>r+12:continue
                th=np.arctan2(y-cy,x-cx)
                if abs(q-r)<.75:d(x,y,CR,True)
                elif abs(q-r)<1.7:d(x,y,OR,True)
                elif q<r and i<8:d(x,y,OR if (x+y)%2 else AM,True,235 if q>r*.72 else 185)
                elif i in(4,5,6,7) and r+3<q<r+(11 if i%2 else 8) and abs(((th+(i%2)*np.pi/16)%(np.pi/8))-np.pi/16)*q<.75:d(x,y,OR if q<r+7 else AM,True)
        rng=np.random.RandomState(3)
        for n in range(9):
            a,v=rng.rand()*6.28,rng.rand();ph=(i*.13+v)%1;px,py=cx+np.cos(a)*(10+18*v),cy+22-44*ph
            if 3<=i:d(px,py,CR);d(px,py+1,OR,True)
    if k=='touche' and i in(1,2):
        x,y=pj(X['centre']+np.array([6,2,0]));
        for q in range(2,7 if i==1 else 9):
            for sx,sy in((1,0),(.8,.8),(.8,-.8),(0,1),(0,-1)):
                if i==1 or q>5:d(x+sx*q,y+sy*q,CR if q<5 else (240,92,61))
    return im
SZ,PIED,ECH=84,(38,72),.92
def cadre(a):
    k,i=a[:2];sz,ech,pied=a[2] if len(a)>2 else(SZ,ECH,PIED)
    im,X,pj=image(F[k](i),sz,ech,pied);return effets(k,i,im,X,pj)
