"""Oya, Yemoja, Èṣù et Ochosi : objets et fiches (d'après leurs illustrations peintes et leurs premières planches)."""
from orishas import *
from corps import _axes,_baton
# ---------------- Oya
def sabre(X): # sabre courbe de cuivre, dans la main du spectateur
    m=X.mains[0];u=norme(X.P['fl']);f=norme(A(u[1],-u[0],0));R=np.stack([X.w(f),X.w(u),X.w(np.cross(f,u))],1);L=15.5
    h0,h1,g0=X.w(m-u*2.8),X.w(m+u*2.),X.w(m+u*2.4);po=X.w(m-u*3.2);c=X.w(m+u*2.4)
    X.add(lambda p:cone(p,h0,h1,.7,.65)[0],'noir',.12)
    X.add(lambda p:np.minimum(cone(p,po,po+.01,1.05,1.05)[0],ell(p,g0,R,A(2.,.7,1.3))),'o_cuivre',-.1)
    ax=lambda t:3.4*t-5.8*t*t
    def fo(p):
        g,a,n=((p-c)@R).T;t=np.clip(a/L,0,1);w=(.95+.7*t)*np.clip((1-t)*4.2,0,1)**.6;return np.maximum(np.maximum(np.abs(g-ax(t))-w,np.maximum(-a,a-L)),np.abs(n)-.6)*.75
    def ma(p):g,a,n=((p-c)@R).T;t=np.clip(a/L,0,1);return uni(p,'o_cuivre'),np.where(g-ax(t)>.25,.26,-.04)
    X.add(fo,ma);X.pointe=m+u*(2.4+L)-f*2;X.mid=m+u*5
def oya_dos(X): # pan drapé sur une épaule, tresse que le vent emporte, chasse-mouches (ìrùkẹ̀rẹ̀) à la ceinture
    B=[X.w(X.b(*v)) for v in((2.6,7.6+X.resp,3.6),(4.,9.6+X.resp,.8),(2.9,11.4+X.resp,-2.6),(-.6,12.4+X.resp,-4.6),(-3.,9.,-3.4))]
    X.add(lambda p:np.min([cone(p,B[i],B[i+1],1.15,1.15)[0] for i in range(4)],0),lambda p:(np.where(np.floor((p@A(.7,1,0))*.62)%3==0,MI['o_cuivre'],MI['o_rose']),np.full(len(p),.02)),.02)
    k=X.P['danse'];pn=X.P['pan'];n=9;Q=[];o=X.h(-2.9,-.6,0)
    for i in range(n):
        u=i/(n-1);r=X.h(-3.4-5.2*u-.7*abs(pn)*u,-2.6-9.6*u,.5*np.sin(u*4+pn));v=X.h(-3.-13*u,-1.6+2.6*np.sin(u*2.6+pn*1.5),6.5*u*u);Q.append(r*(1-k)+v*k)
    S=lambda p,q:np.stack([cone(p,Q[i],Q[i+1],q[0]-q[1]*i,q[0]-q[1]*(i+1))[0] for i in range(n-1)])
    X.add(lambda p:S(p,(1.75,.14)).min(0),lambda p:(uni(p,'o_tresse'),.02+.2*np.sin(S(p,(1,0)).argmin(0)*np.pi+.5)+.26*(np.floor((p[:,0]-p[:,1])*.7)%2==0)),0)
    c=X.w(X.hip+A(3.4,1.4,3.2));d=X.w(X.hip+A(4.2-.5*pn,-.4,3.6));e=X.w(X.hip+A(4.6-1.2*pn-3*k,-3.6+1.6*k,3.8))
    X.add(lambda p:cone(p,c,d,.55,.6)[0],'o_cuivre');X.add(lambda p:cone(p,d,e,.75,1.05)[0],'y_ecume',-.1)
# ---------------- Yemoja
def eventail(X): # grand éventail plissé, ouvert, tourné vers le joueur
    m=X.mains[0];u=X.w(norme(X.P['fl']));o=X.w(m)+A(0,0,.9);n=norme(A(.12,.12,1)-u*(u@A(.12,.12,1)));s=np.cross(u,n);R=np.stack([s,u,n],1);k=X.P['ouvre'];r=8.6-1.2*(1-k);O=6+66*k
    def loc(p):q=(p-o)@R;return np.hypot(q[:,0],q[:,1]),np.degrees(np.arctan2(q[:,0],q[:,1])),q[:,2]
    def fo(p):
        d,a,z=loc(p);bo=r-.35*np.abs(np.sin(np.radians(a*6)));return np.maximum(np.maximum(d-bo,(np.abs(a)-O)*.0175*np.maximum(d,.6)),np.abs(z)-.55)*.7
    def ma(p):
        d,a,z=loc(p);M=uni(p,'y_ecume');pl=np.floor((a+O)/12)%2;dv=np.where(pl==0,.1,-.2);i=d<3.9;M[i]=MI['y_mer'];dv[i]=np.where(pl[i]==0,.12,-.16);i=(d>7.5);M[i]=MI['y_ecume'];dv[i]=.05;return M,dv
    X.add(fo,ma);w=X.V.T@u;X.pointe=m+w*8;X.mid=m+w*3
def manteau(X): # nœud dans le dos et traîne de la robe, bord d'écume ; le voile fait partie de la tête
    pn=X.P['pan'];S=[]
    for z in(-3.4,-1.2,1.2,3.4):
        q=[X.w(X.hip+A(-2.4-(8.6+.9*abs(pn)-.35*abs(z))*u**1.25-.5*np.sin(u*5+pn),3.-(19.4-.35*abs(z))*u,z*(.7+.6*u))) for u in np.linspace(0,1,8)]
        S+=[(q[i],q[i+1],1.3+.22*i,1.3+.22*(i+1)) for i in range(7)]
    def ma(p):
        D=np.stack([cone(p,*q)[0] for q in S]);j=D.argmin(0);u=(j%7)/6.;M=uni(p,'y_mer');h=np.sin(p[:,0]*4.3+np.floor(p[:,1])*2.1)*.5+.5;o=h<np.clip((u-.62)*1.9,0,.8);M[o]=MI['y_ecume'];return M,np.where(o,.0,np.where((j//7)%2==0,-.04,-.24))
    X.add(lambda p:np.min([cone(p,*q)[0] for q in S],0),ma,0)
    for z in(1.6,-1.6):
        a,b_=X.w(X.hip+A(-2.6,3.4,z*.4)),X.w(X.hip+A(-6.2-.6*abs(pn),5.,z));X.add(lambda p,a=a,b_=b_:cone(p,a,b_,.8,1.6)[0],'y_mer',-.1)
    B=[X.w(X.b(*v)) for v in((-1.2,10.4+X.resp,4.6),(2.6,9.9+X.resp,3.2),(4.2,9.9+X.resp,0),(2.6,9.9+X.resp,-3.2))];X.add(lambda p:np.min([cone(p,B[i],B[i+1],.62,.62)[0] for i in range(3)],0),'y_ecume',-.06)
# ---------------- Èṣù
def crochu(X): # bâton noueux, taillé dans une branche, qui finit en crochet
    c=X.P['lc'];u,f=_axes(X);q=lambda a,g,z=0:X.w(X.ma+u*(a+c)+f*g+A(0,0,z));Q=[(q(-24.8,0),.5),(q(-14,.45),.62),(q(-7,-.35),.58),(q(0,0),.62),(q(7,.5),.66),(q(13,-.3),.75),(q(17.4,-.1),.9),(q(20.4,.9),1.0),(q(21.6,3.2),.95),(q(20.4,5.6),.8),(q(17.8,6.4),.55)]
    X.add(lambda p:np.min([cone(p,Q[i][0],Q[i+1][0],Q[i][1],Q[i+1][1])[0] for i in range(len(Q)-1)],0),lambda p:(uni(p,'bois'),np.full(len(p),.16)))
    B=[q(9,.3),q(10.4,.3)];X.add(lambda p:cone(p,*B,1.05,1.05)[0],'e_rouge',.1);C_=[q(9.2,-1.,.6),q(6.2,-1.6,.8)];X.add(lambda p:cone(p,*C_,.5,.75)[0],'lin')
    X.pointe=X.ma+u*(20+c)+f*5;X.mid=X.ma+u*(9+c)
def cauris(X): # écharpe de cauris en travers de la tunique
    P_=[A(1.2,12.6+X.resp,3.9),A(4.4,9.8+X.resp,1.8),A(4.9,6.4,-.4),A(4.,3.,-2.6)];n=7;K=[]
    for i in range(n):
        t=i/(n-1)*2.999;j=int(t);K.append(X.w(X.b(*(P_[j]*(1-t+j)+P_[j+1]*(t-j)))))
    X.add(lambda p:np.min([cone(p,o,o+.01,.92,.92)[0] for o in K],0),'lin',.06)
    # pan de tunique qui flotte derrière : noir au-dehors, rouge au-dedans
    pn=X.P['pan'];S=[(X.w(X.b(-3.2,9.5,z)),X.w(X.hip+A(-4.2-.9*abs(pn),0,z*1.2)),X.w(X.hip+A(-5.8-1.8*abs(pn),-6.4+.7*pn,z*1.3))) for z in(-2.2,0,2.2)]
    X.add(lambda p:np.min([np.minimum(cone(p,a,b_,1.0,1.2)[0],cone(p,b_,c,1.2,1.15)[0]) for a,b_,c in S],0),lambda p:(np.where((p-X.w(X.hip))@X.V[:,2]<.4,MI['e_noir'],MI['e_rouge']),np.full(len(p),-.02)))
# ---------------- Ochosi
def arc(X): # arc de chasse à double courbure ; la corde et la flèche partent de la main qui tire
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);t=X.P['corde'];S=[]
    for s in(1,-1):
        b_=[q(0,0),q(s*4.5,.7),q(s*(9.2-.7*t),-.9-1.5*t),q(s*(12.8-1.6*t),-3.6-2.4*t),q(s*(15.-1.9*t),-3.5-3.2*t)];S+=[(b_[i],b_[i+1],[.85,.95,.8,.6,.45][i],[.85,.95,.8,.6,.45][i+1]) for i in range(4)]
    g=[q(-1.9,0),q(1.9,0)]
    X.add(lambda p:np.min([cone(p,*z)[0] for z in S],0),lambda p:(np.where(np.stack([cone(p,*z)[0] for z in S]).argmin(0)%4==3,MI['or'],MI['bois']),np.full(len(p),.18)))
    X.add(lambda p:cone(p,*g,1.1,1.1)[0],'cuir',.1)
    X.bouts=[X.ma+u*s*(15.-1.9*t)+f*(-3.5-3.2*t) for s in(1,-1)];X.encoche=(X.bouts[0]+X.bouts[1])/2*(1-t)+X.mains[0]*t;X.pointe=X.ma+f*3;X.mid=X.ma
    co=[X.w(X.bouts[0]),X.w(X.encoche),X.w(X.bouts[1])];X.add(lambda p:np.minimum(cone(p,co[0],co[1],.46,.46)[0],cone(p,co[1],co[2],.46,.46)[0]),'creme',.25)
    if X.P['fleche']>.5:
        n=X.encoche if t>.12 else X.mains[0];d=norme(X.ma+u*.9-n) if t>.12 else norme(X.P['fl']);L=19.5;a,b_,c=X.w(n),X.w(n+d*L),X.w(n+d*(L+3.2));e=X.w(n+d*3.6)
        X.add(lambda p:cone(p,a,b_,.5,.5)[0],'bois',.3);X.add(lambda p:cone(p,b_,c,1.15,.1)[0],'acier',.2);X.add(lambda p:cone(p,a+(e-a)*.15,e,1.05,.6)[0],'lin',.05);X.pointe=n+d*(L+3)
def carquois(X): # carquois de cuir et ses flèches empennées, baudrier, bandes aux mollets
    a,b_=X.w(X.b(-4.6,1.2,2.6)),X.w(X.b(-6.4,12.4+X.resp,-.6));ax=norme(b_-a)
    X.add(lambda p:np.maximum(cone(p,a,b_+ax*2,1.9,2.5)[0],(p-b_)@ax),lambda p:(np.where((cone(p,a,b_,1,1)[1]>.86)|(np.abs(cone(p,a,b_,1,1)[1]-.3)<.06),MI['or'],MI['cuir']),np.full(len(p),.06)))
    F=[(b_-ax*1.+X.V@A(dx,0,dz),b_+ax*(5.6+h)+X.V@A(dx*1.7,0,dz*1.7)) for dx,dz,h in((-1.1,.7,0),(.2,-.6,1.),(1.1,.9,.2))]
    X.add(lambda p:np.min([cone(p,*z,.45,.45)[0] for z in F],0),'bois',.1);G=[(o+(e-o)*.5,e) for o,e in F];X.add(lambda p:np.min([cone(p,*z,.75,1.15)[0] for z in G],0),'lin')
    baudrier(X)
G_=lambda **k:dict(cou_h=.4,cou_x=-.5,tete=cou,oeil=0,**k)
ORISHAS2=dict(
 oya=dict(cou_h=-1.1,cou_x=-.3,tete=cou,oeil=0,fem=1,peau='p_oya',tissu='o_rose',plis=.12,long=11.5,fuite=.5,fondu='oya',haut='o_rose',bandeau=(5.4,10.9),sous=('o_prune',7.4),bijou='o_cuivre',ceinture='o_prune',fin=1,pan=None,ampleur=1.12,bras=1.04,jambes=1.04,objet=sabre,dos=oya_dos,collier=None),
 yemoja=G_(fem=1,peau='p_yemoja',tenue='robe',tissu='y_mer',fondu='yemoja',plis=.1,haut='y_mer',haut_max=8.4,bijou='y_ecume',ceinture='y_mer',fin=1,pan=None,ampleur=1.26,evase=.62,bras=1.34,objet=eventail,dos=manteau,collier=('y_ecume','p_yemoja','p_yemoja','p_yemoja'),col=.74),
 esu=G_(peau='p_esu',tenue='courte',tissu='e_rouge',motif='moitie',plis=0,haut='e_rouge',haut_max=20,court=1,bijou='e_noir',pan=None,torse=.88,bras=.88,jambes=.9,objet=crochu,dos=cauris,collier=('lin','e_rouge','lin','p_esu'),col=.66),
 ochosi=G_(peau='p_ochosi',tenue='courte',tissu='h_bleu',plis=.16,haut=None,muscles=1,bijou='cuir',pan=('h_bleu','orfin'),torse=.98,bras=1.05,objet=arc,dos=carquois,collier=('orfin','cuir','orfin','p_ochosi'),col=.66))
RO2=dict(
 oya=base(yaw=17.,lean=2.,main_p=A(1.4,18.4,9.),fl=A(.72,-.7,.1),main_l=A(4.6,20.,-7.4),pied_p=A(-3.2,0,2.8),pied_l=A(3.2,0,-2.6)),
 yemoja=base(yaw=18.,lean=-1.,ouvre=0.,main_p=A(1.8,18.6,9.8),fl=A(.5,-1,0),main_l=A(5.4,18.6,-8.2),pied_p=A(-1.9,0,2.6),pied_l=A(2.2,0,-2.5),nod=1.),
 esu=base(yaw=18.,lean=1.,main_l=A(9.8,24.5,-6.4),lance=A(.05,1,0),lc=2.,main_p=A(-.4,20.6,8.6),pied_p=A(-3.4,0,2.8),pied_l=A(4.,0,-2.4),nod=-3.),
 ochosi=base(yaw=17.,lean=2.,main_l=A(11.6,24.6,-6.6),lance=A(.06,1,0),main_p=A(-1.4,18.8,9.4),pied_p=A(-3.4,0,3.2),pied_l=A(3.6,0,-2.9),fl=A(1,.0,0)))
