"""Les 5 Légendes akan : têtes, objets et fiches (d'après leurs illustrations peintes)."""
from corps import *
from corps import _baton,_axes
# ---------------- objets
def lance_fer(X): # lance de guerre : longue feuille de fer, bague dorée
    c=X.P['lc'];u=X.axl;_baton(X,-(21.5-c),17+c,'bois',.55);q=[X.w(X.ma+u*(a+c)) for a in(16.5,18.5,21,28.5)];s=norme(np.cross(X.w(u),A(0,0,1)))
    X.add(lambda p:cone(p,q[0],q[1],1.05,1.05)[0],'or',.05)
    X.add(lambda p:np.minimum(cone(p,q[1],q[2],.6,1.6)[0],cone(p,q[2],q[3],1.6,.12)[0]),lambda p:(uni(p,'acier'),np.where((p-q[1])@s>0,.22,-.04)));X.pointe=X.ma+u*(28+c);X.mid=X.ma+u*(18+c)
def epee(X): # akrafena : poignée à deux boules d'or, lame qui s'élargit puis se courbe
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);h=[q(-3.1,0),q(3,0)];Q=[(q(3.6,0),1.),(q(9,.1),1.25),(q(14,.5),1.75),(q(17,.1),1.5),(q(20.3,-2.2),.15)]
    X.add(lambda p:cone(p,*h,.6,.6)[0],'noir',.15);X.add(lambda p:np.minimum(cone(p,h[0],h[0]+.01,1.35,1.35)[0],cone(p,h[1],h[1]+.01,1.45,1.45)[0]),'or',.06)
    X.add(lambda p:np.min([cone(p,Q[i][0],Q[i+1][0],Q[i][1],Q[i+1][1])[0] for i in range(4)],0),'acier',.1);X.pointe=X.ma+u*20-f*1.5;X.mid=X.ma+u*4
def calebasse(X): # tenue contre le ventre, pleine de graines
    c=X.w(X.ma+A(1.2,1.8,1.6));R=X.V
    X.add(lambda p:np.maximum(ell(p,c,R,A(4.3,3.7,4.3)),((p-c)@R)[:,1]-.6),lambda p:(np.where(((p-c)@R)[:,1]>-.3,MI['or'],MI['bois']),np.where(((p-c)@R)[:,1]>-.3,.1,.12)));g=c+R@A(0,.7,0)
    X.add(lambda p:ell(p,g,R,A(3.2,1.3,3.2)),'vert',.1)
# ---------------- dos
def pattes(X): # quatre pattes d'araignée : avec ses bras et ses jambes, cela fait huit membres
    for n,(t,y0) in enumerate(((X.P['pu'],10.5),(X.P['pd'],7.))):
        for s in(1,-1):
            r=X.b(-2.6,y0,s*1.7);b_=X.b(*(t*A(1,1,s)));ge,bo=ik(r,b_,13.,16.,A(-.9,1,s*(.7+.3*n)));g,B,r0=X.w(ge),X.w(bo),X.w(r)
            def f(p,r0=r0,g=g,B=B):return np.minimum(np.minimum(cone(p,r0,g,1.35,1.05)[0],cone(p,g,B,1.05,.2)[0]),cone(p,g,g+.01,1.4,1.4)[0])
            def m(p,g=g,B=B):
                h=cone(p,g,B,1,1);M=uni(p,'membrane');M[cone(p,g,g+.01,1.4,1.4)[0]<.12]=MI['or'];M[(h[1]>.78)&(h[0]<0)]=MI['or'];return M,np.full(len(p),-.06)
            X.add(f,m,.02 if s>0 else -.12)
            if n==0 and s>0:X.pointe,X.mid=bo,ge
def ailes_cs(X): # ailes de chauve-souris : os et membrane en festons ; les crochets des pieds
    P,T,b,w,V=X.P,X.T,X.b,X.w,X.V;k=P['aile']
    for s in(1,-1):
        E0=b(-2.9,11.+X.resp,s*2.4);poi=E0+T@((1-k)*A(-4.2,6.2,s*2.8)+k*A(-2.,9.5+P['batt']*3.5,s*11.5));F=[]
        for i,(an,lo,lf) in enumerate(((38,21,25),(0,20,21),(-42,18.5,17),(-84,16,12))):
            a=rad(an+P['batt']*15);d=norme((1-k)*norme(A(-.16-.17*i,-1,s*.1))+k*A(-.1,np.sin(a),s*np.cos(a)));F.append(poi+T@d*((1-k)*lf+k*lo))
        F.append(E0+T@A(-1.5,-9.,s*1.));q=w(poi);e0=w(E0);G=[w(x) for x in F];Tr=[]
        for i in range(4):
            m_=(G[i]+G[i+1])/2;m_=m_+(q-m_)*.2;Tr+=[(q,G[i],m_),(q,m_,G[i+1])]
        Tr.append((e0,q,G[4]))
        def os_(p,q=q,e0=e0,G=G):return np.min([cone(p,e0,q,1.4,1.1)[0]]+[cone(p,q,g,.85,.3)[0] for g in G[:4]],0)
        X.add(lambda p,Tr=Tr:np.min([tri(p,*z,.4) for z in Tr],0),'membrane',-.02 if s>0 else -.12);X.add(os_,'suie',.0 if s>0 else -.12)
        gr=q+V@A(.5,2.6,0);X.add(lambda p,q=q,gr=gr:cone(p,q,gr,.8,.15)[0],'lin')
    for (o,Rp),s in zip(X.pieds,(1,-1)):
        for dz in(-.9,.9):
            Q=[w(o+Rp@A(*v)) for v in((.2,.1,dz),(2.6,.9,dz*1.5),(3.9,-.9,dz*1.5))];X.add(lambda p,Q=Q:np.minimum(cone(p,Q[0],Q[1],.75,.6)[0],cone(p,Q[1],Q[2],.6,.12)[0]),'acier',.12)
    for m,s in zip(X.mains,(1,-1)):
        for dz in(-1,0,1):
            Q=[w(m+A(.6,-.5,dz)),w(m+A(2.7,-1.8,dz*1.2))];X.add(lambda p,Q=Q:cone(p,*Q,.55,.1)[0],'lin')
# ---------------- têtes
def _cheveux(X,r=A(4.2,3.9,4.),c=(-.8,1.4,0),front=.9):
    h,Rh=X.h,X.Rh;X.add(lambda p:np.maximum(ell(p,h(*c),Rh,r),np.minimum(q_(X,p)[:,0]-front,4)-np.clip((q_(X,p)[:,1]-2.2)*4,0,6)),'noir',.12)
def _boucles(X,m='or'):
    o=X.h(-.6,-2.6,3.6);X.add(lambda p:cone(p,o,o-X.Rh@A(0,1.4,0),.75,.95)[0],m,.1)
def tano_t(X):
    humain(X);_cheveux(X);h=X.h;N=[(h(-2.6,0,z),X.w(X.b(-2.6,10.4,z*1.3))) for z in(-2.2,0,2.2)];X.add(lambda p:np.min([cone(p,*n,1.4,.9)[0] for n in N],0),'noir',.12);_boucles(X,'lin')
    F=[]
    for i in range(11):
        a=rad(-78+156*i/10);F.append((h(-.4-.3*(i%2),2.9,np.sin(a)*3.),h(-1.6-1.2*(i%2)+1.6*np.cos(a)*.6,3.+(8.6-1.3*(i%2))*np.cos(a*.78),np.sin(a)*9.6)))
    for z in(-1,1):F.append((h(1.8,3,z),h(4.2,9.4,z*2.6)));F.append((h(-2.6,3,z),h(-6.8,8.4,z*2.4)))
    def m(p):D=np.stack([cone(p,*f,.75,.5)[0] for f in F]);j=D.argmin(0);return uni(p,'palme'),np.where(j%2==0,.1,-.1)
    X.add(lambda p:np.min([cone(p,*f,.75,.5)[0] for f in F],0),m)
    a,b_=h(-.2,2.3,0),h(-.3,3.5,0);X.add(lambda p:cone(p,a,b_,3.75,3.75)[0]+np.clip(np.abs(q_(X,p)[:,1]-2.8)-1.,0,9),lambda p:(np.where(np.floor(np.arctan2(*q_(X,p).T[[2,0]])*3)%3==0,MI['bois'],MI['lin']),np.zeros(len(p))))
def yaa_t(X):
    humain(X);_cheveux(X,A(5.2,5.3,5.2),(-1.2,2.3,0),.5);a,b_=X.h(-.4,1.7,0),X.h(-.7,3.6,0);X.add(lambda p:np.maximum(cone(p,a,b_,4.5,4.9)[0],np.abs(q_(X,p)[:,1]-2.7)-1.15),lambda p:(np.where((np.abs(q_(X,p)[:,1]-2.7)<.35)&(np.floor(q_(X,p)[:,2]*.6)%2==0),MI['rouge'],MI['or']),np.full(len(p),.03)));_boucles(X)
def anansi_t(X):
    humain(X);_cheveux(X,A(4.0,3.7,3.8),(-.6,1.6,0),.7);X.sourire=X.h(3.,-1.75,1.6);o=X.h(-.4,-.4,3.4);X.add(lambda p:cone(p,o,o+.01,1.05,1.05)[0],X.C['peau'],.06)
    c=X.w(X.b(3.7,8.6+X.resp,1.2));X.add(lambda p:ell(p,c,X.Rb,A(1.,1.7,1.4)),'or',.15) # pendentif araignée
def asase_t(X):
    humain(X);h,Rh=X.h,X.Rh;_boucles(X,'bois')
    def m(p):x,y,z=q_(X,p).T;o=np.sin(y*1.25+x*.55+z*.35)>.25;return np.where(o,MI['feuille'],MI['ocre']),np.where(o,.06,0)
    k=h(-2.2,5.2,0);X.add(lambda p:np.minimum(np.maximum(ell(p,h(-.9,2.7,0),Rh,A(4.7,3.7,4.5)),-(q_(X,p)[:,1]+.0)+1.1*(q_(X,p)[:,0]>-1.5)),ell(p,k,Rh,A(4.1,3.6,3.9))),m)
    for v,l in(((-.6,8.1,1),(2.6,11.6,2)),((-2,8.4,0),(-3.6,12.2,1)),((-3,8,-1),(-7,9.8,-1))):
        a,b_=h(*v),h(*l);X.add(lambda p,a=a,b_=b_:np.minimum(cone(p,a,(a+b_)/2,.5,1.35)[0],cone(p,(a+b_)/2,b_,1.6,.2)[0]),'feuille',.12)
def sasa_t(X):
    h,Rh=X.h,X.Rh;K='suie';mc=h(4.4,-2.6,0)
    X.add(lambda p:smin(smin(ell(p,h(.2,.2,0),Rh,A(4.3,4.2,3.9)),cone(p,h(2.6,-1.4,0),h(4.6,-1.9,0),2.3,1.7)[0],.9),cone(p,h(-.8,-1.8,0),X.cou,3.4,4.4)[0],1.6),K,.05)
    X.add(lambda p:ell(p,h(5.4,-2.7,0),Rh,A(1.3,.75,1.7)),'membrane',-.2);D=[h(5.9,-2.1,z) for z in(-1.1,1.2)];X.add(lambda p:np.min([cone(p,d,d-Rh@A(-.2,1.7,0),.6,.12)[0] for d in D],0),'lin',.2)
    ar=h(3.1,1.9,0);X.add(lambda p:ell(p,ar,Rh,A(1.2,.8,3.)),K,-.02)
    for s in(1,-1):
        C_=[h(-.4,3.2,s*2.4),h(-1.6,6.4,s*4.6),h(-.2,9.4,s*5.4),h(2.2,11.4,s*4.6)];X.add(lambda p,C_=C_:np.min([cone(p,C_[i],C_[i+1],[1.6,1.25,.85,.1][i],[1.6,1.25,.85,.1][i+1])[0] for i in range(3)],0),lambda p:(uni(p,'bois'),np.where(np.floor(q_(X,p)[:,1]*.75)%2==0,.12,-.05)),.03 if s>0 else -.1)
        o=[h(-1.,.6,s*3.4),h(-4.2,3.4,s*6.6)];X.add(lambda p,o=o:cone(p,*o,1.4,.2)[0],K,.02 if s>0 else -.1)
    X.oeil=h(3.2,.7,2.7);X.bouche=h(6,-2.6,0)
AKAN=dict(
 tano=dict(peau='p_tano',cou_h=.4,cou_x=-.5,tissu='lapis',motif='grille',plis=0,haut='lapis',toge='lin',pan=None,tete=cou,objet=lance_fer,collier=('or','or','bois','or'),col=.82,oeil=0),
 yaa=dict(fem=1,peau='p_yaa',cou_h=.4,cou_x=-.5,tissu='rouge',motif='kente',plis=0,haut='rouge',toge='rouge',pan=None,tete=cou,objet=epee,collier=('or','or','bois','or'),col=.8,oeil=0,jambes=1.1,bras=1.1),
 sasabonsam=dict(peau='suie',tenue='courte',tissu='noir',plis=.3,court=1,bijou='suie',pan=None,torse=1.14,bras=1.2,jambes=1.05,tete=sasa_t,collier=None,dos=ailes_cs,oeil=(255,62,48)),
 anansi=dict(peau='p_anansi',cou_h=.4,cou_x=-.5,tissu='violet',motif='galon',plis=.08,haut='violet',toge='or',pan=None,bras=.86,jambes=.86,torse=.92,tete=cou,dos=pattes,collier=('or','or','noir','or'),col=.66,oeil=0),
 asase=dict(fem=1,peau='p_asase',cou_h=.4,cou_x=-.5,tenue='robe',tissu='ocre',motif='feuilles',plis=0,haut='ocre',pan=None,bras=1.15,tete=cou,objet=calebasse,collier=('bois','bois','bois','or'),col=.86,oeil=0))
RA=dict(
 tano=base(yaw=36.,lean=5.,main_l=A(9.,25,-7),lance=A(.36,.93,0),lc=2.5,main_p=A(-2.4,20.5,10)),
 yaa=base(lean=2.,main_l=A(8.4,20.4,-6.6),lance=A(.62,.78,0),main_p=A(.4,20.4,8.6),pied_p=A(-3.2,0,3),pied_l=A(3.4,0,-2.6)),
 sasabonsam=base(aile=.12,yaw=34.,lean=19.,hip=A(-1,17.8,0),main_p=A(6.4,15.4,11),main_l=A(12.4,18.4,-8.4),pied_p=A(-3.8,0,4),pied_l=A(3.4,0,-3.8),nod=-10.),
 anansi=base(yaw=34.,lean=4.,main_l=A(9.4,28.5,-7),main_p=A(.6,20.6,8.4),pu=A(-19,11,10),pd=A(-15,-9,10)),
 asase=base(yaw=30.,pied_p=A(-1.7,0,2.4),pied_l=A(1.9,0,-2.3),main_l=A(6.8,23.4,-3.4),main_p=A(5.6,27.4,5.8)))
