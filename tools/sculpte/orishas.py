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
    def m(p):g=np.abs(((p-c)@R)[:,0]);return np.where(g<1.4,MI['or'],MI['acier']),np.where(g>5.7,.24,np.where(g<1.4,.05,-.03))
    X.add(f,m);X.pointe=X.ma+u*11.5+_axes(X)[1]*7;X.mid=X.ma+u*7
def machette(X): # large lame de fer qui s'élargit jusqu'au bout, coupé en biais
    u=X.axl;h0,h1=X.w(X.ma-u*3.4),X.w(X.ma+u*3.2);c,R=_plat(X,3.2);hot=X.P['chaud']
    X.add(lambda p:cone(p,h0,h1,.75,.7)[0],lambda p:(np.where(cone(p,h0,h1,1,1)[1]>.86,MI['noir'],MI['bois']),np.full(len(p),.12)))
    def f(p):
        g,a,n=((p-c)@R).T;t=np.clip(a/17,0,1);av=1.7+2.3*t**1.3
        return np.maximum(np.maximum(np.maximum(g-av,-g-1.15),np.maximum(-a,a-17.4+.42*(g+1.1))),np.abs(n)-.75)*.8
    def m(p):
        g,a,n=((p-c)@R).T;M=uni(p,'acier');dv=np.where(g>.8+2.3*np.clip(a/17,0,1)**1.3,.2,-.1)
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
def shango_t(X):
    humain(X);h,Rh=X.h,X.Rh;S=[(h(-2.4,.6,s*1.8),X.w(X.b(-3.4,8.6,s*3.)),2.2,1.3) for s in(1,-1)]+[(h(-2.2,-.6,s*2.8),X.w(X.b(-2.4,11.,s*4.6)),1.4,1.) for s in(1,-1)]
    X.add(lambda p:np.minimum(np.maximum(ell(p,h(-1.,1.2,0),Rh,A(4.3,4.1,4.1)),q_(X,p)[:,0]+.7),np.min([cone(p,*s)[0] for s in S],0)),lambda p:(uni(p,'noir'),np.where(np.floor(p[:,1]*.6+p[:,0]*.4)%2==0,.16,.02)))
    X.add(lambda p:smin(np.maximum(ell(p,h(1.,-3.,0),Rh,A(3.2,2.,2.9)),(q_(X,p)[:,1]+2.1)),cone(p,h(2.3,-3.6,0),h(2.9,-7.2,0),2.3,.7)[0],.8),'noir',.1) # barbe
    ca,cb=h(-.6,3.,0),h(-.8,6.,0)
    def m(p):x,y,z=q_(X,p).T;th=np.arctan2(z,x);r=np.floor((y-1.3)/1.35);bl=r%2==0;return np.where(bl,MI['lin'],MI['rouge']),np.where(np.floor(th*3.2)%2==0,-.1,.06)
    X.add(lambda p:np.maximum(cone(p,ca,cb,4.15,3.9)[0],np.abs(q_(X,p)[:,1]-4.05)-2.05),m)
    pe=h(3.9,4.6,0);X.add(lambda p:np.minimum(cone(p,pe,pe+.01,1.15,1.15)[0],cone(p,h(3.,6,0),h(2.6,8.4,0),1.,.5)[0]),'or',.1)
    T_=[(h(-1.2,5.4,0),h(-1.4+4.6*np.sin(a),11.2-1.6*abs(np.sin(a)),3.*np.cos(3*a))) for a in(-1.1,-.6,-.1,.4,.85)];X.add(lambda p:np.min([cone(p,*t,1.6,.45)[0] for t in T_],0),'noir',.14);_boucles(X,'lin')
def ogun_t(X):
    humain(X);h,Rh=X.h,X.Rh;_cheveux(X,A(4.,3.7,3.7),(-1.,2.,0),.6)
    X.add(lambda p:np.maximum(ell(p,h(1.1,-2.7,0),Rh,A(3.1,2.1,2.7)),np.maximum(q_(X,p)[:,1]+2.2,-1.2-q_(X,p)[:,0])),'noir',.1)
def oshun_t(X):
    humain(X);h,Rh=X.h,X.Rh;_boucles(X);k=h(-3.4,7.6,0)
    def m(p):x,y,z=q_(X,p).T;o=np.sin(y*1.15-x*.95+np.abs(z)*.35);return np.where(y+x*.35<1.6,MI['bois'],MI['or']),np.where(o>.35,.1,np.where(o<-.55,-.2,0))
    X.add(lambda p:np.minimum(np.maximum(smin(ell(p,h(-1.3,3.3,0),Rh,A(5.,4.3,4.9)),ell(p,k,Rh,A(4.6,4.,4.7)),1.4),-(q_(X,p)[:,1]-.4)+.8*(q_(X,p)[:,0]>-1.4)),cone(p,h(3.1,4.2,0),h(3.6,5.4,0),1.5,1.2)[0]),m)
    j=h(4.6,4.9,0);X.add(lambda p:cone(p,j,j+.01,.8,.8)[0],'turq',.2)
ORISHAS=dict(
 shango=dict(peau='cacao',tenue='courte',tissu='rouge',motif='perles',plis=.1,haut=None,pan=('lin','rouge'),torse=1.06,bras=1.1,tete=shango_t,objet=oshe,collier=('rouge','lin','rouge','lin'),col=1.02,oeil='humain',regard=26.,tete_k=1.24),
 ogun=dict(peau='cacao',tenue='courte',tissu='palmier',plis=.24,frange=1,bijou='acier',pan=None,torse=1.16,bras=1.24,jambes=1.12,tete=ogun_t,objet=machette,dos=palmes_ep,collier=('acier','noir','acier','cacao'),col=.62,oeil='humain',regard=26.,tete_k=1.24),
 oshun=dict(fem=1,peau='cacao',tenue='robe',tissu='or',plis=.16,haut='or',pan=None,bras=1.05,tete=oshun_t,objet=miroir,dos=voile,collier=('or','bois','or','cacao'),col=.72,oeil='humain',regard=26.,tete_k=1.18))
RO=dict(
 shango=base(lean=0.,main_l=A(9.6,24.5,-7),lance=A(.14,1,0),main_p=A(.6,19.4,9.6),pied_p=A(-3.8,0,3.4),pied_l=A(3.8,0,-3.1),nod=-2.),
 ogun=base(lean=6.,hip=A(0,19.6,0),main_l=A(8.,20.,-8),lance=A(.86,-.5,0),main_p=A(1.6,18.6,10.6),pied_p=A(-3.8,0,3.8),pied_l=A(4,0,-3.4),nod=3.),
 oshun=base(yaw=32.,lean=-2.,main_l=A(8.6,30,-5),lance=A(.2,1,0),main_p=A(1.2,20.6,7.6),pied_p=A(-1.9,0,2.4),pied_l=A(2.2,0,-2.3),nod=2.))
