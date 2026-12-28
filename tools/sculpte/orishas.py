"""Les Orishas sculptés : têtes, objets et fiches (d'après leurs illustrations peintes)."""
from corps import *
from corps import _baton,_axes
from akan import _cheveux,_boucles
def _plat(X,a,g=0): # repère d'une lame plate : colonnes tranchant, manche, épaisseur
    u,f=_axes(X);R=np.stack([X.w(f),X.w(u),X.w(np.cross(f,u))],1);return X.w(X.ma+u*a+f*g),R
# ---------------- objets
def oshe(X): # double hache du tonnerre : deux lames en croissant, dos à dos
    u=X.axl;_baton(X,-9.5,15.2,'bois',.62,(.07,.95));c,R=_plat(X,11.2)
    def f(p):
        g,a,n=((p-c)@R).T;g=np.abs(g);lim=1.4+.15*np.clip(g,0,8)**1.95
        return np.maximum(np.maximum(np.abs(a)-lim,g-7.2+.05*a*a),np.abs(n)-(1.0-.11*g))*.72
    def m(p):g=np.abs(((p-c)@R)[:,0]);return np.where(g<1.4,MI['orfin'],MI['fer']),np.where(g>5.7,.24,np.where(g<1.4,.05,-.03))
    X.add(f,m);X.pointe=X.ma+u*11.5+_axes(X)[1]*7;X.mid=X.ma+u*7
def machette(X): # large lame de fer qui s'élargit jusqu'au bout, coupé en biais
    u=X.axl;h0,h1=X.w(X.ma-u*3.4),X.w(X.ma+u*3.2);c,R=_plat(X,3.2);hot=X.P['chaud']
    X.add(lambda p:cone(p,h0,h1,.75,.7)[0],lambda p:(np.where(cone(p,h0,h1,1,1)[1]>.86,MI['noir'],MI['bois']),np.full(len(p),.12)))
    def f(p):
        g,a,n=((p-c)@R).T;t=np.clip(a/17,0,1);av=1.7+2.3*t**1.3
        return np.maximum(np.maximum(np.maximum(g-av,-g-1.15),np.maximum(-a,a-17.4+.42*(g+1.1))),np.abs(n)-.75)*.8
    def m(p):
        g,a,n=((p-c)@R).T;M=uni(p,'fer');dv=np.where(g>.8+2.3*np.clip(a/17,0,1)**1.3,.2,-.1)
        if hot>.4:o=a>3.2;M[o]=MI['sang'];o=a>5.5;M[o]=MI['bec'];dv=np.where(a>3.2,.12+.1*np.sin(a),dv)
        return M,dv
    X.add(f,m);X.pointe=X.ma+u*20;X.mid=X.ma+u*6
def enclume(X):
    e=X.P['forge']
    if e<.3:return
    o=A(19.,0,0);w=lambda x,y,z=0:X.w(o+A(x,y*min(1,e),z));H=13.6
    S=[(w(0,1.5),A(5.2,1.5,3.6)),(w(0,5.8),A(2.7,3.6,2.2)),(w(-.4,H-2.6),A(5.6,2.1,3.1))];co=[w(4.5,H-2.4),w(11.4,H-1.6)]
    X.add(lambda p:np.minimum(np.min([boite(p,c,X.V,h,.4) for c,h in S],0),cone(p,*co,2.,.35)[0]),lambda p:(uni(p,'suie'),np.full(len(p),.12)));X.choc=X.w(o+A(-1,H+1.5,0))
def miroir(X): # rond, cadre d'or, toujours lisible : la glace regarde le joueur
    u=X.axl;_baton(X,-2.6,4.4,'or',.62);c=X.w(X.ma+u*8.);n=norme(A(.42,.12,1));e1=norme(np.cross(A(0,1,0),n));R=np.stack([e1,np.cross(n,e1),n],1);r=4.3
    def m(p):q=(p-c)@R;d=np.hypot(q[:,0],q[:,1]);re=np.abs(q[:,0]-q[:,1]*.8)<.75;return np.where(d>3.05,MI['or'],np.where(re,MI['lin'],MI['azur'])),np.where(d>3.05,.1,.16)
    X.add(lambda p:ell(p,c,R,A(r,r*1.06,1.05)),m);X.pointe=X.ma+u*8.;X.mid=X.ma
# ---------------- dos et épaules
def palmes_ep(X): # frange de palmes (màrìwò) sur les épaules, et baudrier de cuir
    F=[]
    for s in(1,-1):
        o=X.b(.1,12.6+X.resp,s*5.)
        for i in range(7):
            a=rad(-78+26*i);d=X.T@norme(A(np.sin(a)*1.05,-.75-.35*np.cos(a),s*(.35+.85*np.cos(a))));F.append((X.w(o),X.w(o+X.T@A(0,.7,s*.8)+d*(3.8)),X.w(o+d*(9.6+1.1*(i%2))+A(0,-1.4,0)),s))
    fr=lambda p,q:np.minimum(cone(p,q[0],q[1],1.1,1.25)[0],cone(p,q[1],q[2],1.2,.2)[0])
    for s in(1,-1):
        G=[q for q in F if q[3]==s];X.add(lambda p,G=G:np.min([fr(p,q) for q in G],0),lambda p,G=G:(uni(p,'palmier'),np.where(np.stack([fr(p,q) for q in G]).argmin(0)%2==0,.14,-.1)),.03 if s>0 else -.08)
    B=[X.w(X.b(*v)) for v in((1.6,13.+X.resp,-3.6),(4.9,9.6+X.resp,-1.),(4.4,4.6,2.4),(2.4,1.6,4.6))];X.add(lambda p:np.min([cone(p,B[i],B[i+1],.95,.95)[0] for i in range(3)],0),'bois',.12)
    enclume(X)
def voile(X): # long voile clair : il tombe du turban, et s'enroule autour d'elle quand elle danse
    k=X.P['danse'];pn=X.P['pan'];n=14;Q=[]
    for i in range(n):
        u=i/(n-1);re=(X.w(X.b(-3.6-3.4*u,20.5-17*u,0))*(1-u)+X.w(X.hip+A(-9.-1.6*abs(pn)-2*u,-1-12*u+.8*pn,0))*u)
        a=2*np.pi*(1.5*u)+np.pi;r=8.5+6.5*u;da=X.w(A(X.hip[0]+np.cos(a)*r,35-27*u+1.2*np.sin(3*a),np.sin(a)*r));Q.append(re*(1-k)+da*k)
    if k<.5: # au repos : trois pans souples qui s'écartent en ondulant
        L_=[]
        for z in(-1.7,0,1.7):
            q=[X.w(X.b(-3.4-3.2*np.sin(u*2.1)-.8*u,20.5-16.5*u,z*(1+u*.9)))*(1-u*u)+X.w(X.hip+A(-6.6-1.5*np.sin(u*5+pn)-1.4*abs(pn)-abs(z)*.5*u,1-12.5*u+abs(z)*.6,z*(1+u*.9)))*u*u for u in np.linspace(0,1,7)];L_+=[(q[i],q[i+1],1.1+.08*i,1.1+.08*(i+1)) for i in range(6)]
        X.add(lambda p:np.min([cone(p,*q)[0] for q in L_],0),lambda p:(uni(p,'voile'),np.where(np.stack([cone(p,*q)[0] for q in L_]).argmin(0)//6==1,-.12,.08)),.04);return
    l=1.9-.75*k;X.add(lambda p:np.min([cone(p,Q[i],Q[i+1],l*(.75+.35*np.sin(np.pi*(i+.5)/n)),l*(.75+.35*np.sin(np.pi*(i+1.5)/n)))[0] for i in range(n-1)],0),'voile',.08)
# ---------------- têtes
def cou(X): # seul le cou est sculpté : la tête est dessinée à la main (profils.py)
    # le cou part sous l'oreille et s'élargit jusqu'aux épaules (trapèzes), d'un seul tenant avec le buste
    K=X.C['peau'];fem=X.C.get('fem');r=1.25 if fem else 1.75;a=X.h(.5,-1.6,0);y=11.4+X.resp;c=X.w(X.b(.2,y+.4,0))
    E=[X.w(X.b(-.1,y-(.6 if fem else .2),s*(2.6 if fem else 4.4))) for s in(1,-1)];m=a*.45+c*.55
    X.add(lambda p:smin(cone(p,a,c,r,r*1.3)[0],np.min([cone(p,m,e,r*.8,1.2)[0] for e in E],0),1.6),K,0.)
def baudrier(X): # baudrier de cuir en travers du torse, et l'enclume du pouvoir
    B=[X.w(X.b(*v)) for v in((1.6,13.+X.resp,-3.6),(5.2,9.6+X.resp,-1.),(4.7,4.6,2.4),(2.6,1.6,4.8))];X.add(lambda p:np.min([cone(p,B[i],B[i+1],.8,.8)[0] for i in range(3)],0),'bois',-.05)
    enclume(X)
ORISHAS=dict(
 shango=dict(peau='sombre',tenue='courte',tissu='drap',motif='perles',plis=.14,haut=None,muscles=1,pan=('creme','drap'),bijou='orfin',torse=1.1,bras=1.16,cou_h=.4,cou_x=-.5,tete=cou,objet=oshe,collier=('drap','creme','drap','creme'),col=.95,oeil=0),
 ogun=dict(peau='sombre',tenue='courte',tissu='raphia',plis=.26,frange=1,bijou='fer',pan=None,muscles=1,torse=1.2,bras=1.32,jambes=1.14,cou_h=.4,cou_x=-.5,tete=cou,objet=machette,dos=baudrier,collier=('fer','noir','fer','sombre'),col=.66,oeil=0),
 oshun=dict(fem=1,peau='brun',tenue='robe',tissu='orfin',plis=.2,haut='orfin',bijou='orfin',pan=None,bras=1.05,cou_h=.4,cou_x=-.5,tete=cou,objet=miroir,dos=voile,collier=('orfin','brun','orfin','brun'),col=.72,oeil=0))
RO=dict(
 shango=base(yaw=17.,lean=0.,main_l=A(11.6,21.,-7),lance=A(.3,1,0),main_p=A(.6,19.4,9.6),pied_p=A(-3.8,0,3.4),pied_l=A(3.8,0,-3.1),nod=-2.),
 ogun=base(yaw=17.,lean=5.,hip=A(0,19.6,0),main_l=A(8.,20.,-8),lance=A(.86,-.5,0),main_p=A(1.6,18.6,10.6),pied_p=A(-3.8,0,3.8),pied_l=A(4,0,-3.4),nod=3.),
 oshun=base(yaw=18.,lean=-2.,main_l=A(11.2,27.5,-5),lance=A(.34,1,0),main_p=A(1.2,20.6,7.6),pied_p=A(-1.9,0,2.4),pied_l=A(2.2,0,-2.3),nod=2.))
