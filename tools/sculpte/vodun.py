"""Les 7 Légendes du Vodun : têtes (profils.py), objets et fiches. Dan est un serpent : il a son propre corps et ses propres mouvements."""
from corps import *
from corps import _baton,_axes
from orishas import _plat
# ---------------- objets
def sossiovi(X): # hache d'Heviosso : tête de bélier de cuivre, une seule lame qui sort de sa gueule
    u=X.axl;_baton(X,-9.,13.,'bois',.72,(.06,.9));c,R=_plat(X,13.4);w=lambda g,a,n=0:c+R@A(g,a,n)
    X.add(lambda p:np.minimum(ell(p,w(.6,.4),R,A(2.9,2.1,1.7)),cone(p,w(1.8,.2),w(4.2,-.5),1.6,1.1)[0]),'v_rouille',.06)
    for n in(1.3,-1.3):
        Q=[w(-.4,1.6,n),w(-3.,2.4,n*1.6),w(-4.2,.2,n*1.8),w(-2.8,-1.4,n*1.8)];X.add(lambda p,Q=Q:np.min([cone(p,Q[i],Q[i+1],[.95,.8,.6,.3][i],[.95,.8,.6,.3][i+1])[0] for i in range(3)],0),'creme',.05)
    def f(p):
        g,a,n=((p-c)@R).T;h=1.+.62*np.clip(g-3.6,0,9)**1.15;return np.maximum(np.maximum(np.maximum(np.abs(a+.6)-h,3.4-g),np.hypot(g-1.5,a+.6)-9.6),np.abs(n)-.8)*.75
    X.add(f,lambda p:(uni(p,'fer'),np.where(np.hypot(((p-c)@R)[:,0]-1.5,((p-c)@R)[:,1]+.6)>8.3,.26,-.02)));X.pointe=X.ma+u*13+_axes(X)[1]*9;X.mid=X.ma+u*8
def houe(X): # longue houe de paysan : fer large, emmanché de travers
    c=X.P['lc'];u,f=_axes(X);_baton(X,-(21.5-c),15.5+c,'bois',.62,(0,1.1));q=lambda a,g,z=0:X.w(X.ma+u*(a+c)+f*g+A(0,0,z))
    a,b_=q(15.6,-1.2),q(15.2,2.2);X.add(lambda p:cone(p,a,b_,1.15,.9)[0],'bois',.1)
    e0,e1,R=q(14.8,2.),q(9.6,7.4),None;d=norme(e1-e0);n=norme(np.cross(d,A(0,0,1)));z_=norme(n*.8+A(0,0,1)*.6);n=norme(np.cross(z_,d));z_=np.cross(d,n);R=np.stack([d,n,z_],1);L=np.linalg.norm(e1-e0)
    def fo(p):x,y,z=((p-e0)@R).T;t=np.clip(x/L,0,1);return np.maximum(np.maximum(np.abs(x-L/2)-L/2,np.abs(y)-.6),np.abs(z)-(1.+2.*t))*.8
    X.add(fo,lambda p:(uni(p,'fer'),np.where(((p-e0)@R)[:,0]>L*.8,.25,.02)));X.pointe=X.ma+u*(10+c)+f*7;X.mid=X.ma+u*(9+c)
def recade(X): # récade : le bâton des messagers, crosse coudée et petite plaque de cuivre
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);Q=[(q(-7,0),.62),(q(3,.25),.66),(q(9.4,0),.8),(q(12.6,1.),1.15),(q(12.2,4.4),1.),(q(9.8,6.2),.55)]
    X.add(lambda p:np.min([cone(p,Q[i][0],Q[i+1][0],Q[i][1],Q[i+1][1])[0] for i in range(5)],0),'bois',.16)
    for a,b_ in((-6.8,-5.6),(7.4,8.8)):
        z=[q(a,0),q(b_,0)];X.add(lambda p,z=z:cone(p,*z,1.05,1.05)[0],'v_rouille',.1)
    k=q(12.6,1.6);X.add(lambda p:cone(p,k,k+A(0,0,.6),1.5,1.5)[0],'v_rouille',.14);X.pointe=X.ma+u*12+f*5;X.mid=X.ma+u*4
def _gubasa(X,o,u,L=15.,dv=0.): # sabre de Gu : lame large, courbe et ajourée
    u=norme(u);f=norme(A(u[1],-u[0],0));R=np.stack([X.w(f),X.w(u),X.w(np.cross(f,u))],1);c=X.w(o+u*2.6);h=[X.w(o-u*2.8),X.w(o+u*2.4)]
    X.add(lambda p:cone(p,*h,.75,.65)[0],'v_rouille',dv+.05)
    ax=lambda t:-1.2*np.sin(np.pi*t)+2.6*t*t
    def fo(p):
        g,a,n=((p-c)@R).T;t=np.clip(a/L,0,1);w=(1.4+1.7*np.sin(np.pi*t**1.4))*np.clip((1-t)*5,0,1)**.5;d=np.maximum(np.maximum(np.abs(g-ax(t))-w,np.maximum(-a,a-L)),np.abs(n)-.7)
        for s,r in((.34,.85),(.55,1.05),(.74,.8)):d=np.maximum(d,r-np.hypot(g-ax(s),a-s*L))
        return d*.75
    X.add(fo,lambda p:(uni(p,'fer'),dv+np.where(((p-c)@R)[:,0]-ax(np.clip(((p-c)@R)[:,1]/L,0,1))>1.,.26,.02)));return o+u*(2.6+L)+f*2,o+u*5
def lames(X): # un sabre dans chaque main
    X.pointe,X.mid=_gubasa(X,X.ma,X.axl);X.bout2,X.mil2=_gubasa(X,X.mains[0],X.P['fl'],12.5,.02)
def astres(X): # le soleil au-dessus d'une main, la lune au-dessus de l'autre
    k=1+.35*X.P['ouvre'];a=X.w(X.ma+A(.6,4.2,0));b_=X.w(X.mains[0]+A(.6,4.4,0))
    X.add(lambda p:cone(p,a,a+.01,2.3*k,2.3*k)[0],'v_soleil',.22)
    X.add(lambda p:np.maximum(cone(p,b_,b_+.01,2.5*k,2.5*k)[0],2.2*k-np.linalg.norm(p-(b_+A(1.5,.9,1.2)*k),axis=1))*.8,'argent',.2);X.pointe=X.ma+A(.6,4.2,0);X.mid=X.ma;X.lune=X.w(X.mains[0]+A(.6,4.4,0))
# ---------------- dos, épaules
def nuee(X): # manteau d'orage : il tombe en volutes derrière lui
    s=X.P['queue'];pn=abs(X.P['pan']);S=[]
    for z,l in((-4.2,1.),(-1.6,0),(1.4,1.4),(4.4,.4)):
        a,m,e=X.b(-2.4,12.4+X.resp,z),X.b(-5.2-.5*pn,4.6,z*1.12),X.hip+A(-6.6-1.6*pn-.6*l,-10.6+l+.5*pn,z*1.2+s*.5);S+=[(X.w(a),X.w(m),1.5,1.8),(X.w(m),X.w(e),1.8,1.9)]
    X.add(lambda p:np.min([cone(p,*q)[0] for q in S],0),lambda p:(np.where(p[:,1]<X.w(X.hip)[1]-8.2,MI['creme'],MI['v_orage']),np.where((np.stack([cone(p,*q)[0] for q in S]).argmin(0)//2)%2==0,.06,-.1)),-.02)
    B=[X.w(X.b(*v)) for v in((-1.6,12.9+X.resp,5.),(2.4,12.6+X.resp,4.2),(3.7,12.2+X.resp,0),(2.4,12.6+X.resp,-4.2))];X.add(lambda p:np.min([cone(p,B[i],B[i+1],1.,1.)[0] for i in range(3)],0),'v_orage',.04)
def paille(X): # courte cape de paille sur les épaules
    F=[]
    for i in range(22):
        a=2*np.pi*i/22;d=A(np.cos(a)*.8,0,np.sin(a));o=X.b(.2,13.4+X.resp,0)+X.T@(d*A(1.6,0,2.4));e=X.b(.2,5.6+1.1*(i%2)+X.resp,0)+X.T@(d*A(6.4,0,8.4))+A(-.4*X.P['pan'],0,0);F.append((X.w(o),X.w(e)))
    D=lambda p:np.stack([cone(p,a,b_,1.1,.95)[0] for a,b_ in F])
    X.add(lambda p:D(p).min(0),lambda p:(uni(p,'v_paille'),np.where(D(p).argmin(0)%2==0,.12,-.24)),.02)
def besace(X): # gourde à la hanche et bandoulière de cauris
    B=[X.w(X.b(*v)) for v in((.6,12.8+X.resp,-3.4),(3.6,9.4+X.resp,-.8),(3.4,4.6,2.6),(.6,1.4,4.6))];X.add(lambda p:np.min([cone(p,B[i],B[i+1],.75,.75)[0] for i in range(3)],0),lambda p:(np.where(np.floor((p@A(.7,1,0))*.7)%2==0,MI['lin'],MI['cuir']),np.full(len(p),.02)))
    a=X.w(X.hip+A(-2.6+.4*X.P['pan'],.4,5.8));b_=X.w(X.hip+A(-2.8+.6*X.P['pan'],-3.6,6.2));X.add(lambda p:smin(cone(p,a,a+.01,1.3,1.3)[0],cone(p,b_,b_+.01,2.3,2.3)[0],1.),'bois',.18)
def serpent_mw(X): # le serpent sur les épaules de Mami Wata : sa tête suit la main avant
    q=X.P['queue'];g=X.P['danse'];m=X.ma;t=norme(X.P['fl'])
    P_=[X.b(-4.8,1.2+.3*q,5.),X.b(-5.2,6.,5.4),X.b(-2.6,12.4+X.resp,4.6),X.b(-2.4,14.2+X.resp,0),X.b(1.2,13.6+X.resp,-5.),X.b(5.2,12.6+X.resp,-6.4),m*(1-g)+(X.b(6,12,-6)+m)/2*g+A(-.6,3.8-2.*g,1.6),m+A(2.6+2.*g,4.6-2.6*g+.3*q,1.6),m+A(3.4+4*g,8.4*(1-g)+2.2*g+.4*q,1.6),m+t*(5.+9*g)+A(.6,10.*(1-g)+1.4*g+.4*q-t[1]*4*(1-g),1.6)]
    Q,_=courbe(P_,30);n=len(Q);r=[.45+1.05*min(1,i/9) for i in range(n)];r[-3:]=[1.3,1.15,1.1];W=[X.w(x) for x in Q]
    S=lambda p:np.stack([cone(p,W[i],W[i+1],r[i],r[i+1])[0] for i in range(n-1)])
    def ma(p):j=S(p).argmin(0);return np.where(j%3>0,MI['creme'],MI['v_nuit']),np.where(j%3>0,.02,.08)
    X.add(lambda p:S(p).min(0),ma,.02);d=norme(Q[-1]-Q[-2]);h=Q[-1];a,b_=X.w(h),X.w(h+d*2.4);X.add(lambda p:cone(p,a,b_,2.,1.)[0],'creme',.04);X.pointe=h+d*2.8;X.mid=h
    o=X.w(h+d*.9+A(0,.9,1.2));X.add(lambda p:cone(p,o,o+.01,.5,.5)[0],'noir',-.2)
def nageoire(X): # la robe finit en queue de poisson : deux grands voiles
    pn=X.P['pan'];F=[];x0=(X.pieds[0][0][0]+X.pieds[1][0][0])/2-1.5
    for s in(1,-1):
        for i in range(8):
            u=i/7;F.append((X.w(A(x0+2.6-5.2*u,5.6,s*2.6)),X.w(A(x0+7.4-1.*u-19.*u**1.3-.6*abs(pn)*u,.7+4.6*max(0,u-.45)*1.8+.5*pn*u,s*(3.8-1.4*u)))))
    D=lambda p:np.stack([cone(p,a,b_,1.5,1.15)[0] for a,b_ in F]);X.add(lambda p:D(p).min(0),lambda p:(uni(p,'v_corail'),np.where(D(p).argmin(0)%2==0,.12,-.1)),0)
def ferrures(X): # plaques de fer aux épaules et cloche double à la ceinture
    for s in(1,-1):
        c=X.w(X.b(0,12.2+X.resp,s*6.4));X.add(lambda p,c=c:np.maximum(ell(p,c,X.Rb,A(3.2,2.5,2.9)),-((p-c)@X.Rb)[:,1]-.9),lambda p,c=c:(np.where(((p-c)@X.Rb)[:,1]<-.1,MI['v_rouille'],MI['fer']),np.full(len(p),.08)),.02 if s>0 else -.08)
    for dx in(-1.4,1.2):
        a,b_=X.w(X.hip+A(dx-1.2,1.,5.6)),X.w(X.hip+A(dx-1.4+.4*X.P['pan'],-3.4,6.2));X.add(lambda p,a=a,b_=b_:cone(p,a,b_,.6,1.45)[0],'v_rouille',.1)
def halo(X): # derrière la tête, le disque du monde : lune d'un côté, soleil de l'autre
    h=X.h;c=h(.2,1.6,0)+A(0,0,-4.5);g=lambda p:(p-c)
    def fo(p):
        x,y,z=g(p).T;r=np.hypot(x,y);a=np.arctan2(y,x);ra=8.8+np.where(x>0,1.7*(np.abs(((a*8/np.pi)%1)-.5)<.27),0);return np.maximum(r-ra,np.abs(z)-.6)*.6
    def ma(p):
        x,y,z=g(p).T;r=np.hypot(x,y);M=np.where(x>0,MI['v_soleil'],MI['v_nuit']);o=(x<=0)&(r>7.3);M[o]=MI['argent'];return M,np.where(x>0,np.where(r>8.6,.1,-.05),np.where(r>7.3,.16,-.02))
    X.add(fo,ma,0)
# ---------------- Dan
def courbe(P_,n): # courbe lisse par des points de passage (Catmull-Rom), points également espacés
    P_=[np.array(q,float) for q in P_];E=[2*P_[0]-P_[1]]+P_+[2*P_[-1]-P_[-2]];O=[]
    for i in range(1,len(E)-2):
        a,b_,c,d=E[i-1:i+3]
        for t in np.linspace(0,1,14,endpoint=False):O.append(.5*(2*b_+(c-a)*t+(2*a-5*b_+4*c-d)*t*t+(3*b_-a-3*c+d)*t**3))
    O.append(P_[-1]);O=np.array(O);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))];u=np.linspace(0,s[-1],n);return [A(*[np.interp(x,s,O[:,j]) for j in range(3)]) for x in u],s[-1]
D_LOVE=[(-19,.9,4),(-13,1.5,7.5),(-3,2.6,9.4),(8,2.7,6.6),(11.5,2.8,-1),(4,3,-7.6),(-7,3.4,-6),(-9.4,4.6,1.4),(-3,6.6,6.4),(5.2,7.4,4.4),(7,9.4,-1.4),(1.4,13.4,-3.2),(-4.4,18.6,-.6),(-3.6,25,.6),(1.4,29.4,.4),(6.4,29.4,.2)]
D_BANDE=[(-19,.9,3),(-13,1.5,6.5),(-4,2.6,8.6),(6,2.7,6.2),(9.5,2.8,-1),(3,3,-7),(-8,3.4,-5.6),(-11,4.8,1.4),(-6,7,6),(2,7.6,4.6),(4,9.4,-1),(-3,12.4,-3),(-10,17,-.6),(-10.6,23.4,.6),(-5,27.6,.4),(0,26.8,.2)]
D_FRAPPE=[(-20,.9,3),(-15,1.5,6),(-7,2.5,8),(3,2.7,6),(7.5,2.8,0),(2,3,-6),(-7,3.2,-4.6),(-7.4,4.6,2),(-1,6,4.6),(5.6,7.6,2),(9.4,11,-1),(12,16,-1),(15.6,20.4,0),(20,22.6,.4),(24.6,22.4,.4),(29.4,20.8,.2)]
D_HAUT=[(-15,.9,4),(-9,1.5,8),(1,2.6,9),(9,2.8,4),(8,3,-4.6),(-1,3.4,-7),(-7.4,4.4,-1),(-4,6.4,5),(3.4,8,3.6),(5,12,-1),(0,17.6,-2.6),(-5,24,0),(-3.4,31,1.4),(2,36,.6),(4.6,40.6,.2),(9,43.4,0)]
D_RECUL=[(-21,.9,3),(-15,1.5,6.5),(-6,2.6,8.6),(4,2.7,6.2),(8.5,2.8,-1),(2,3,-7),(-8,3.4,-5.6),(-11,4.6,1.4),(-7,6.6,6),(0,7.4,4),(2,9.2,-1),(-6,11.4,-3),(-14,14.6,-.6),(-17,20.6,1),(-13.6,25.4,1),(-8.6,27.6,.6)]
def dan_pose(m,t):
    a=2*np.pi*t;L_=lambda *Q:[A(*q) for q in Q[0]];s,c=np.sin(a),np.cos(a);K=L_(D_LOVE);g=0.;lg=0.
    mx=lambda U,V,u:[p*(1-u)+q*u for p,q in zip(U,V)];ez=lambda u:u*u*(3-2*u)
    def cl(Z,x):
        for (a0,U),(b0,V) in zip(Z,Z[1:]):
            if x<=b0:return mx(U,V,ez((x-a0)/(b0-a0+1e-9)))
        return list(Z[-1][1])
    H=[0]*9+[.05,.2,.5,.8,1,1.,.95]
    if m=='repos':
        K=[q+A(.5*h*np.sin(a-.9*i*.4),.55*h*s,.4*np.sin(a+i)*(h>.1)) for i,(q,h) in enumerate(zip(K,H))];lg=1. if .3<t<.55 else 0.
    elif m=='marche': # il glisse : une onde court de la tête à la queue
        K=[]
        for i in range(16):
            u=i/15;x=-24+40*u if u<.72 else 4.8+[0,2.2,2.2,3.4,8.][min(4,int(round((u-.72)*15)))];y=1.2+1.6*min(1,u*3) if u<.72 else [4.,9.5,16.,21.,22.6][min(4,int(round((u-.72)*15)))]
            K.append(A(x,y+.35*np.sin(2*a+i),(6.6*np.sin(a+u*9.5) if u<.72 else 1.5*np.sin(a+u*9.5)*(1-u)*3)*(min(1,u*4)*.6+.4)))
        lg=1. if t>.6 else 0.
    elif m=='attaque':K=cl([(0,L_(D_LOVE)),(.2,L_(D_BANDE)),(.29,L_(D_BANDE)),(.5,L_(D_FRAPPE)),(.62,L_(D_FRAPPE)),(1,L_(D_LOVE))],t);g=float(np.clip(1-abs(t-.45)/.13,0,1))
    elif m=='pouvoir':
        i=t*12
        if i<4:K=cl([(0,L_(D_LOVE)),(1.6,L_(D_BANDE)),(4.2,L_(D_HAUT))],i)
        else:b=2*np.pi*(i-4)/8;K=[q+A(1.5*h*np.sin(b-.5*j),.7*h*np.sin(b),.8*h*np.cos(b-.4*j)) for j,(q,h) in enumerate(zip(L_(D_HAUT),H))]
    else:K=cl([(0,L_(D_LOVE)),(.16,L_(D_RECUL)),(.36,L_(D_RECUL)),(1,L_(D_LOVE))],t);g=.5 if .05<t<.4 else 0.
    return dict(pts=K,gueule=g,langue=lg,yaw=16.)
ARC=('d_rouge','d_orange','d_or','d_vert','d_bleu','d_violet')
def dan_corps(P,C):
    parts=[];V=ry(rad(P['yaw']));w=lambda v:V@v;add=lambda f,m,dv=0.:parts.append(Part(f,m if callable(m) else fixe(m),dv));n=46;Q,L=courbe(P['pts'],n);W=[w(q) for q in Q]
    r=[.5+2.7*np.sin(np.pi*min(1,(i/n)*1.5)/2)**.8-.95*max(0,(i/n-.62)/.38) for i in range(n)]
    S=lambda p:np.stack([cone(p,W[i],W[i+1],r[i],r[i+1])[0] for i in range(n-1)])
    T=[norme(W[min(n-1,i+1)]-W[max(0,i-1)]) for i in range(n)]
    def ma(p):
        d=S(p);j=d.argmin(0);u=j/(n-1);M=np.array([MI[ARC[int(min(5,x*6))]] for x in u]);dv=np.where(j%3==0,-.14,.03)
        q=p-np.array(W)[j];t=np.array(T)[j];q=q-t*(q*t).sum(1)[:,None] # le ventre : dessous au sol, devant quand il se dresse
        av=np.where(np.abs(t[:,1])>.55,q[:,0]*1.,-q[:,1]);o=av>np.array(r)[j]*.5;M[o]=MI['creme'];dv[o]=np.where(j[o]%2==0,-.1,.04);return M,dv
    add(lambda p:S(p).min(0),ma)
    h=Q[-1];d=norme(Q[-1]-Q[-3]);d=norme(d*A(1,.35,1)+A(.35,0,0));up=norme(A(0,1,0)-d*d[1]);sd=np.cross(d,up);R=np.stack([w(d),w(up),w(sd)],1);g=P['gueule']*.62;at=lambda x,y,z=0:w(h)+R@A(x,y,z)
    U=[at(-.6,.5),at(2.6,.7+.9*g),at(6.6,.1+3.2*g)];D=[at(.4,-1.),at(5.8,-1.2-3.*g)]
    add(lambda p:smin(cone(p,U[0],U[1],2.5,2.5)[0],cone(p,U[1],U[2],2.4,1.25)[0],.8),lambda p:(np.where((((p-w(h))@R)[:,1]<-.5)&(((p-w(h))@R)[:,0]>1),MI['creme'],MI['d_violet']),np.full(len(p),.05)),.05)
    add(lambda p:cone(p,D[0],D[1],1.7,.85)[0],'creme',-.05)
    if g>.15:G=[at(1.8,-.2),at(4.8,0)];add(lambda p:cone(p,*G,1.3,.9)[0],'rouge',-.12);K_=[at(5.4,.2+2.6*g,z) for z in(-.9,.9)];add(lambda p:np.min([cone(p,k,k-R@A(.2,1.7,0),.5,.12)[0] for k in K_],0),'lin',.2)
    if P['langue']>.5:
        l=[at(6.8,-.7),at(9.6,-.9)];b1,b2=at(11.2,-.1),at(11.2,-1.7);add(lambda p:np.minimum(cone(p,*l,.42,.4)[0],np.minimum(cone(p,l[1],b1,.4,.3)[0],cone(p,l[1],b2,.4,.3)[0])),'rouge',.1)
    j=n-7;B=[W[j],W[j+1]];add(lambda p:np.maximum(cone(p,B[0],B[1],r[j]+.55,r[j]+.55)[0],np.abs((p-(B[0]+B[1])/2)@T[j])-1.05),'or',.1)
    X=Ctx();X.P,X.C,X.V,X.w=P,C,V,w;X.C0=w(h);X.Rh=R;X.oeil=at(2.6,1.5,2.);X.bouche=at(6.5,0);X.pointe=at(6,0);X.mid=at(-4,0);X.main=X.mainp=X.pointe;X.centre=w(A(0,16,0));X.sol=w(A(0,0,0));return parts,X
def _f(**k):return dict(cou_h=.4,cou_x=-.5,tete=cou,oeil=0,**k)
VODUN=dict(
 heviosso=_f(peau='p_heviosso',tissu='creme',motif='eclairs',plis=.08,long=9.,haut=None,muscles=1,bijou='v_rouille',ceinture='v_orage',pan=('v_orage','v_rouille'),torse=1.2,bras=1.24,jambes=1.1,objet=sossiovi,dos=nuee,collier=('lin','v_orage','lin','p_heviosso'),col=.8),
 sakpata=_f(peau='p_sakpata',tenue='robe',tissu='v_terre',motif='points',plis=0,haut='v_terre',haut_max=20,bijou='v_paille',ceinture='v_paille',fin=1,pan=None,torse=.9,bras=.88,jambes=.9,ampleur=1.12,evase=.18,objet=houe,dos=paille,collier=None),
 legba=_f(peau='p_legba',tenue='courte',tissu='v_mauve',plis=.3,frange=1,ampleur=1.3,long=9.4,haut=None,bijou='lin',ceinture='lin',pan=None,torse=.86,bras=.82,jambes=.84,objet=recade,dos=besace,collier=('v_mauve','lin','v_mauve','p_legba'),col=.7),
 mamiwata=_f(fem=1,peau_j='v_corail',peau='p_mami',tenue='robe',tissu='v_ecaille',motif='ecailles',plis=0,haut='v_corail',haut_max=8.4,bandeau=(5.2,9.6),bijou='or',ceinture='or',fin=1,pan=None,ampleur=1.1,bras=1.06,objet=None,dos=lambda X:(nageoire(X),serpent_mw(X)),collier=('or','v_corail','or','p_mami'),col=.72),
 gu=_f(peau='p_gu',tissu='fer',motif='mailles',plis=0,long=11.,haut='fer',haut_max=20,bijou='v_rouille',ceinture='v_rouille',pan=None,torse=1.12,bras=1.16,jambes=1.08,objet=lames,dos=ferrures,collier=('v_rouille','fer','v_rouille','p_gu'),col=.74),
 dan=dict(serpent=dan_corps,peau='d_vert',oeil=(255,214,70)),
 mawulisa=_f(fem=1,peau='p_mawu',tenue='robe',tissu='v_soleil',motif='astres',plis=0,haut='v_soleil',haut_max=20,bijou='argent',ceinture='argent',fin=1,pan=None,ampleur=1.3,evase=.5,bras=1.1,objet=astres,dos=halo,collier=('argent','v_nuit','argent','p_mawu'),col=.72))
RV=dict(
 heviosso=base(yaw=17.,lean=1.,main_l=A(11.4,20.4,-7),lance=A(.42,1,0),main_p=A(-.4,18.8,10.4),pied_p=A(-3.8,0,3.6),pied_l=A(4.,0,-3.2),nod=1.),
 sakpata=base(yaw=17.,lean=5.,main_l=A(9.4,25.4,-6.4),lance=A(.05,1,0),lc=2.,main_p=A(5.,21.,7.4),pied_p=A(-2.,0,2.6),pied_l=A(2.2,0,-2.5),nod=5.),
 legba=base(yaw=17.,lean=11.,hip=A(-1,18.6,0),main_l=A(9.6,19.6,-6.4),lance=A(.72,.72,0),main_p=A(-3.6,17.6,7.4),pied_p=A(-2.8,0,2.8),pied_l=A(3.2,0,-2.6),nod=-6.),
 mamiwata=base(yaw=17.,lean=-3.,main_l=A(10.4,25.6,-5.6),fl=A(1,.3,0),main_p=A(1.6,19.6,8.6),pied_p=A(-1.7,0,2.4),pied_l=A(2.,0,-2.3),nod=0.),
 gu=base(yaw=17.,lean=1.,main_l=A(9.8,21.4,-7),lance=A(.3,1,0),main_p=A(-1.,18.2,10.4),fl=A(.62,-.78,0),pied_p=A(-3.8,0,3.6),pied_l=A(3.8,0,-3.2)),
 mawulisa=base(yaw=17.,ouvre=0.,lean=0.,main_l=A(9.6,24.,-6.8),main_p=A(-7.6,23.2,8.2),pied_p=A(-1.7,0,2.4),pied_l=A(1.9,0,-2.3)),
 dan=base())

# ================ Mami Wata, reine des eaux : buste de femme, longue queue de serpent des mers
def _tube(X,Q,r,mat,dv=0.):
    n=len(Q);W=[X.w(q) for q in Q];S=lambda p:np.stack([cone(p,W[i],W[i+1],r[i],r[i+1])[0] for i in range(n-1)]);X.add(lambda p:S(p).min(0),(lambda p:mat(p,S(p).argmin(0),W)) if callable(mat) else mat,dv);return W
def queue_mw(X):
    P=X.P;s=P['queue'];o=P['ouvre'];h=X.hip;y=h[1];q=lambda *a:A(*a);on=P['onde']
    K=[h+A(0,4.2,0),h+A(-.6,.2,0),q(h[0]*.9+.8,y*.74,.4),q(h[0]*.6+6.4,y*.45,1.4),q(8.8+.4*on,y*.2+.8,3.),q(4.4,4.4,8.4+.6*on),q(-8.4,3.8,8.4-.8*on),q(-16.6,4.2,4.2+.5*s),q(-21.6,8.4,.4+s),q(-21.2+.5*s,15.4+.4*s,-1.4+s),q(-23.4+.9*s,21.4+.6*s,-1.6+s)]
    n=54;Q,_=courbe(K,n);r=[float(np.interp(i/(n-1),[0,.1,.2,.42,.62,.8,.93,1],[3.3,5.,5.5,5.2,4.4,3.2,1.8,1.3])) for i in range(n)]
    def ma(p,j,W):
        W_=np.array(W);T_=np.array([norme(W_[min(n-1,i+1)]-W_[max(0,i-1)]) for i in range(n)])[j];a=p-W_[j];l=(a*T_).sum(1);a=a-T_*l[:,None]
        e=np.cross(T_,A(0,0,1));e/=np.linalg.norm(e,axis=1)[:,None]+1e-9;g=np.cross(e,T_);u=(a*e).sum(1);z=(a*g).sum(1);th=np.arctan2(z,u) # tour du corps
        pas=np.linalg.norm(W_[1]-W_[0]);L_=(j*pas+l)/2.5;ra=np.floor(L_);k=L_%1;ph=((th*1.75+.5*(ra%2))%1-.5)*2
        M=uni(p,'v_ecaille');dv=.1-.2*k;bord=k>.93-.62*ph*ph;t=j/n
        M[(t>.6)&(ra%2==0)]=MI['m_lagon'];M[t>.86]=MI['m_lagon'];M[bord]=MI['m_or'];dv[bord]=-.16+.1*(k[bord]<.5)
        v=-u>np.array(r)[j]*.5;M[v]=MI['m_ventre'];dv[v]=np.where((L_[v]*1.35)%1<.3,-.24,.05)
        return M,dv
    W=_tube(X,Q,r,ma)
    # crête le long de la queue
    C_=[]
    for i in range(27,51):
        d=norme(Q[i+1]-Q[i-1]);up=norme(A(d[1],-d[0],0));C_.append((X.w(Q[i]+up*r[i]*.6),X.w(Q[i]+up*(r[i]+1.9*np.sin(np.pi*(i-26)/26)+.3)-d*.8)))
    X.add(lambda p:np.min([cone(p,a,b_,.85,.4)[0] for a,b_ in C_],0),lambda p:(np.where(np.stack([cone(p,a,b_,1,1)[1] for a,b_ in C_]).max(0)>.9,MI['m_rose'],MI['m_corail']),np.full(len(p),.06)),.05)
    # grande nageoire en éventail
    b0=Q[-1];d0=norme(Q[-1]-Q[-4]);an=np.degrees(np.arctan2(d0[1],d0[0]));R_=[]
    for i in range(13):
        u=(i-6)/6;a=rad(an+u*(64+12*o));lo=(11.5+6.2*abs(u)**1.1-1.6*(abs(u)>.95))*(.92+.1*o);e=b0+A(np.cos(a)*lo,np.sin(a)*lo,s*.8*abs(u)+1.4*np.sin(u*3+s));m=b0+A(np.cos(a)*lo*.55,np.sin(a)*lo*.55,.8*np.sin(u*3+s));R_.append((X.w(b0),X.w(m),X.w(e)))
    f=lambda p:np.stack([np.minimum(cone(p,a,m,.8,1.0)[0],cone(p,m,e,1.0,1.05)[0]) for a,m,e in R_]);bw=X.w(b0);Te=[(R_[i][0],R_[i][2]*.9+R_[i][0]*.1,R_[i+1][2]*.9+R_[i+1][0]*.1) for i in range(12)]
    def fm(p):
        D=f(p);j=D.argmin(0);t=np.linalg.norm(p-bw,axis=1)/17.;M=uni(p,'m_corail');M[t>.5]=MI['m_rose'];M[t>.86]=MI['m_nacre'];M[t<.2]=MI['m_or'];return M,np.where(D.min(0)<.25,np.where(j%2==0,.14,-.02),-.2)
    X.add(lambda p:np.minimum(f(p).min(0),np.min([tri(p,*t,.45) for t in Te],0)),fm,0)
    for z in(1,-1): # nageoires des hanches, posées comme un pagne
        F=[(X.w(h+A(-.6,2.2,z*3.6)),X.w(h+A(-1.2-7.4*np.sin(rad(a))-.4*s,2.6-9.6*np.cos(rad(a)),z*(5.4+.6*np.sin(a))))) for a in(8,28,48,68,86)]
        X.add(lambda p,F=F:np.min([cone(p,a,b_,1.0,.85)[0] for a,b_ in F],0),lambda p,F=F:(np.where(np.linalg.norm(p-F[0][0],axis=1)>7.4,MI['m_nacre'],MI['m_corail']),np.where(np.stack([cone(p,a,b_,1.,.85)[0] for a,b_ in F]).argmin(0)%2==0,.12,-.14)),.02 if z>0 else -.1)
def cheveux_mw(X): # chevelure immense, portée par un courant invisible
    pn=X.P['pan'];k=X.P['danse'];S=[]
    for i,(z,l,e) in enumerate(((-3.,27,5.5),(-1.2,31,9.),(.6,30,7.),(2.4,27,4.),(3.4,22,2.))):
        L=[]
        for u in np.linspace(0,1,8):
            a=X.h(-2.2-1.6*np.sin(u*3.1),1.6-4*u,z);x=-3.4*np.sin(u*2.6)-e*u*u-1.5*np.sin(u*6.+pn+i*.9)*u-k*13*u**1.2;y=-l*u*(1-.62*k)+k*5*np.sin(u*3+i*.6+pn);L.append(a+X.V@A(x,y,z*.9*u))
        S.append(L)
    seg=[(L[j],L[j+1],[1.9,2.3,2.5,2.4,2.2,1.8,1.2,.25][j],[1.9,2.3,2.5,2.4,2.2,1.8,1.2,.25][j+1]) for L in S for j in range(7)];D=lambda p:np.stack([cone(p,*q)[0] for q in seg])
    def ma(p):
        j=D(p).argmin(0);b_=j//7;t=j%7;M=uni(p,'m_cheveu');o=(t==4)&(b_%2==1);M[o]=MI['m_or'];return M,np.where(o,.05,.02+.16*np.sin((p[:,0]*.9+p[:,1]*.35)*1.7+b_*1.3))
    X.add(lambda p:D(p).min(0),ma,-.02)
def parure_mw(X): # plastron, ceinture d'or, étole d'eau
    b=X.b;y=X.resp;w=X.w;c=w(b(.55,12.3+y,0));R=X.Rb@rz(-rad(24))
    def col(p):q=(p-c)@R;ra=np.sqrt((q[:,0]/5.)**2+(q[:,2]/5.6)**2);an=np.arctan2(q[:,2],q[:,0]);M=uni(p,'m_or');dv=np.zeros(len(p));o=(ra<.86)&(ra>.7);M[o]=MI['m_lagon'];o=ra<.54;M[o]=MI['m_corail'];o=ra>.9;dv[o]=np.where(np.floor(an[o]*5)%2==0,.12,-.2);return M,dv
    X.add(lambda p:np.maximum(ell(p,c-R@A(0,1.7,0),R,A(5.,3.3,5.6)),-((p-c)@R)[:,1]-2.4),col,.03)
    for z in(1.9,-1.9):
        o=w(b(3.,8.7+y,z));X.add(lambda p,o=o:ell(p,o,X.Rb,A(1.75,1.7,1.8)),lambda p,o=o:(np.where(np.linalg.norm(((p-o)@X.Rb)[:,1:],axis=1)<.7,MI['m_nacre'],MI['m_or']),np.full(len(p),.02)))
    g=w(X.hip+A(.1,3.2,0));RR=X.V@rz(rad(-8));X.add(lambda p:np.maximum(ell(p,g,RR,A(4.3,2.6,5.)),np.abs(((p-g)@RR)[:,1])-1.05),lambda p:(np.where(np.floor(np.arctan2(*((p-g)@RR).T[[2,0]])*2.4)%3==0,MI['m_corail'],MI['m_or']),np.zeros(len(p))),.04)
def python_mw(X): # le python posé sur ses épaules se dresse au-dessus d'elle
    b,h,pn=X.b,X.h,X.P['pan'];y=X.resp;e=lambda *q:h(*q)
    K=[b(4.4,1.+.5*pn,3.4),b(5.4,5.,4.4),b(4.4,10.+y,5.6),b(.4,14.4+y,5.8),b(-3.6,14.4+y,3.),e(-5.6,-1.4,-2.6),e(-7.4,4.+.3*pn,-2.4),e(-6.4,9.8,-1.),e(-2.4,12.6+.4*pn,0),e(2.,12.2+.6*pn,.6)]
    Q,_=courbe(K,50);r=[float(np.interp(i/49,[0,.25,.75,.94,1],[.5,1.6,1.7,1.35,1.2])) for i in range(50)];W=[X.w(q) for q in Q]
    def ma(p,j,_w):
        o=(j//2)%3==0;l=p[:,1]-np.array(W)[j][:,1];M=np.where(o,MI['v_nuit'],MI['m_or']);dv=np.where(o,.06,.0);c=(j%6==3)&(np.abs(l)<.6);M[c]=MI['cacao'];return M,dv
    _tube(X,Q,r,ma,.02);d=norme(Q[-1]-Q[-3]);a,c=X.w(Q[-1]),X.w(Q[-1]+d*3.4);X.add(lambda p:cone(p,a,c,2.1,1.1)[0],lambda p:(np.where(p[:,1]<a[1]-.5,MI['m_ventre'],MI['m_or']),np.full(len(p),.04)),.03);o=X.w(Q[-1]+d*1.6+A(0,.7,1.6));X.add(lambda p:cone(p,o,o+.01,.6,.6)[0],'noir',-.2)
def miroir_mw(X): # miroir d'eau et d'or qui flotte au-dessus de sa paume
    o=X.ma+A(1.2,7.4+.5*X.P['pan'],0);c=X.w(o);n=norme(A(-.34,.06,1));e1=norme(np.cross(A(0,1,0),n));R=np.stack([e1,np.cross(n,e1),n],1);r=4.6*(1+.12*X.P['ouvre'])
    def fo(p):x,y,z=((p-c)@R).T;d=np.hypot(x,y);a=np.arctan2(y,x);k=np.abs(((a*12/(2*np.pi))%1)-.5)*2;return np.maximum(d-(r+1.9*np.clip(k-.35,0,1)/.65),np.abs(z)-.8)*.62
    def ma(p):
        x,y,z=((p-c)@R).T;d=np.hypot(x,y);M=uni(p,'m_or');i=d<r*.76;M[i]=MI['m_lagon'];dv=np.where(d>r,-.02,.12);dv=np.where(i,.16+.3*(y/r),dv);o_=i&(np.abs(x-y*.7+.6)<.62);M[o_]=MI['lin'];dv[o_]=.3;return M,dv
    X.add(fo,ma);X.pointe=o;X.mid=X.ma
def dos_mw(X):queue_mw(X);cheveux_mw(X);parure_mw(X);python_mw(X)
VODUN['mamiwata']=_f(fem=1,sirene=1,peau='p_mami',tenue='courte',tissu='v_ecaille',haut=None,bijou='m_or',fin=1,pan=None,ampleur=1.12,bras=1.12,objet=miroir_mw,dos=dos_mw,collier=None)
RV['mamiwata']=base(yaw=17.,lean=-3.,hip=A(-1.6,27.,0),onde=0.,ouvre=0.,main_l=A(10.6,33.5,-6.6),main_p=A(2.6,25.4,10.4),pied_p=A(-1.7,8,2.4),pied_l=A(2.,8,-2.3),nod=0.)

# ================ parures communes
def rang(X,P_,mats,r=.75,n=22,dv=.05): # rang de perles ou de cauris, posé sur le buste
    Q,_=courbe([X.b(x,y+X.resp,z) for x,y,z in P_],n);W=[X.w(q) for q in Q];D=lambda p:np.stack([np.linalg.norm(p-q,axis=1) for q in W]);X.add(lambda p:D(p).min(0)-r,lambda p:(np.array([MI[mats[j%len(mats)]] for j in D(p).argmin(0)]),np.full(len(p),dv)),.02)
def manteau(X,mat,bord,l=1.,a=5.4,n=9,epaule=1): # grand manteau qui tombe des épaules et traîne derrière lui
    pn,s=abs(X.P['pan']),X.P['queue'];S=[];y0=max(2.4,X.hip[1]-16.5)
    for i in range(n):
        u=2*i/(n-1)-1;o=X.b(-2.2-.8*(1-u*u),12.6+X.resp,u*a);m=X.b(-4.6-1.2*(1-u*u)-.4*pn,3.4,u*a*1.12);e=A(X.hip[0]-7.4-2.6*(1-u*u)-1.7*pn*l-.8*np.sin(i*2.1),y0+.9*np.sin(i*2.1)+.6*pn,u*a*1.3+s*.5);S.append((X.w(o),X.w(m),X.w(e)))
    D=lambda p:np.stack([np.minimum(cone(p,o,m,1.2,1.5)[0],cone(p,m,e,1.5,1.75)[0]) for o,m,e in S])
    def ma(p):
        j=D(p).argmin(0);E=np.array([q[2] for q in S])[j];M=uni(p,mat);o=p[:,1]<E[:,1]+1.9;M[o]=MI[bord];return M,np.where(o,.05,np.where(j%2==0,.07,-.12))
    X.add(lambda p:D(p).min(0),ma,-.03)
    if epaule:
        B=[X.w(X.b(*q)) for q in((-1.8,12.9+X.resp,a),(1.8,13.1+X.resp,a*.8),(-1.8,12.9+X.resp,-a),(1.8,13.1+X.resp,-a*.8))];X.add(lambda p:np.minimum(cone(p,B[0],B[1],1.35,1.15)[0],cone(p,B[2],B[3],1.35,1.15)[0]),mat,.06)
def franges(X,mat,ray=6.6,h=8.,n=26,y=13.4): # collerette de raphia, brin à brin
    F=[]
    for i in range(n):
        a=2*np.pi*i/n;d=A(np.cos(a)*.78,0,np.sin(a));o=X.b(.2,y+X.resp,0)+X.T@(d*A(1.8,0,2.8));e=X.b(.2,y-h+1.3*(i%2)+X.resp,0)+X.T@(d*A(ray,0,ray*1.3))+A(-.4*X.P['pan'],0,0);F.append((X.w(o),X.w(e)))
    D=lambda p:np.stack([cone(p,a,b_,1.15,.95)[0] for a,b_ in F]);X.add(lambda p:D(p).min(0),lambda p:(uni(p,mat),np.where(D(p).argmin(0)%2==0,.12,-.2)),.02)
# ================ Heviosso : corps d'homme, tête de bélier (statue de la forêt de Kpassè, Ouidah), hache à double lame
def hache2(X):
    u=X.axl;_baton(X,-13.,13.,'ebene',.78,(.05,.93));c,R=_plat(X,13.);l=lambda p:((p-c)@R).T
    for a in(7.2,8.6,17.2):
        q=X.w(X.ma+u*a);X.add(lambda p,q=q:cone(p,q,q+R@A(0,.7,0),1.15,1.15)[0],'m_or',.05)
    def f(p):g,a,n=l(p);g=np.abs(g);h=1.1+.5*np.clip(g-1.6,0,9)**1.22;return np.maximum(np.maximum(np.abs(a)-h,np.hypot(g+1.2,a)-10.),np.abs(n)-(1.-.07*g))*.72
    def ma(p):
        g,a,n=l(p);r=np.hypot(np.abs(g)+1.2,a);M=uni(p,'fer');dv=np.full(len(p),.02);o=r>8.7;M[o]=MI['argent'];dv[o]=.22;o=(np.abs(r-6.7)<.4);M[o]=MI['m_or'];return M,dv
    X.add(f,ma);X.add(lambda p:cone(p,c,c+R@A(0,.01,0),1.9,1.9)[0],'m_or',.12);X.pointe=X.ma+u*13+_axes(X)[1]*9;X.mid=X.ma+u*8
def belier(X):
    h,Rh=X.h,X.Rh;K='m_belier'
    def f(p):
        d=smin(ell(p,h(.2,.6,0),Rh,A(4.1,4.,3.4)),cone(p,h(2.,.6,0),h(6.6,-2.2,0),2.7,1.75)[0],1.4);d=smin(d,cone(p,h(3.6,1.2,0),h(6.,-.6,0),1.6,1.3)[0],.8);return smin(d,cone(p,h(-.6,-1.2,0),X.cou,3.2,4.)[0],1.6)
    def ma(p):
        x,y,z=q_(X,p).T;M=uni(p,K);dv=np.full(len(p),.04);o=(x>6.);M[o]=MI['cacao'];dv[o]=0;o=(x>5.4)&(np.abs(y+3.2-.1*x)<.35);dv[o]=-.3;o=(x>7.4)&(np.abs(z)>.5)&(np.abs(y+1.8)<.45);dv[o]=-.4;return M,dv
    X.add(f,ma);ba=[h(5.2,-3.9,0),h(4.2,-7.4,0)];X.add(lambda p:cone(p,*ba,1.2,.35)[0],K,-.05)
    cr=[h(-1.4,4.,0),h(-3.8,1.,0),X.w(X.b(-3.4,13.,0))];X.add(lambda p:np.minimum(cone(p,cr[0],cr[1],1.8,2.4)[0],cone(p,cr[1],cr[2],2.4,2.6)[0]),lambda p:(uni(p,'noir'),.12*np.sin((p[:,0]+p[:,1]*.7)*2.4)),0)
    for s in(1,-1): # cornes : elles partent du front, passent derrière l'oreille et reviennent devant la joue
        Q,_=courbe([h(1.4,3.6,s*1.6),h(-1.4,6.8,s*3.),h(-6.,6.4,s*4.6),h(-8.4,2.4,s*5.6),h(-6.8,-2.4,s*6.2),h(-2.8,-4.2,s*6.6),h(.6,-2.6,s*7.),h(1.6,.2,s*7.4)],27);r=[2.3-1.75*(i/26)**1.3 for i in range(27)]
        D=lambda p,Q=Q,r=r:np.stack([cone(p,Q[i],Q[i+1],r[i],r[i+1])[0] for i in range(26)])
        def mc(p,D=D):j=D(p).argmin(0);return np.where((j<3)|(j>22),MI['m_or'],MI['m_corne']),np.where(j%2==0,.08,-.2)
        X.add(lambda p,D=D:D(p).min(0),mc,.02 if s>0 else -.16)
    d=h(4.1,3.2,0);X.add(lambda p:cone(p,d,d+.01,1.05,1.05)[0],'m_or',.14)
    X.oeil=h(3.2,1.5,3.);X.bouche=h(8,-3,0)
def dos_h(X):
    manteau(X,'m_indigo','m_or');rang(X,((1.4,13.6,5.),(4.6,10.,3.2),(5.2,6.8,0),(4.6,10.,-3.2),(1.4,13.6,-5.)),('m_rouge','m_rouge','m_or'),.85,20);rang(X,((.6,13.6,-5.4),(4.9,9.,-2.2),(4.8,4.4,1.6),(2.4,1.6,5.)),('m_nacre','m_nacre','cuir'),.8,18)
    g=X.w(X.hip+A(3.8,1.6,0));X.add(lambda p:cone(p,g,g+.01,1.7,1.7)[0],'m_or',.1)
VODUN['heviosso']=dict(ech=1.12,cou_h=.6,cou_x=-.3,tete=belier,oeil=(255,176,60),peau='p_heviosso',tissu='m_blanc',motif='bandes',plis=.12,long=13.4,haut=None,muscles=1,bijou='m_or',ceinture='m_rouge',pan=('m_indigo','m_or'),torse=1.24,bras=1.3,jambes=1.12,evase=.12,objet=hache2,dos=dos_h,collier=None)
RV['heviosso']=base(yaw=17.,lean=0.,main_l=A(12.4,22.6,-6.6),lance=A(.34,1,0),main_p=A(-1.6,18.4,11.),pied_p=A(-4.,0,3.8),pied_l=A(4.2,0,-3.4),nod=1.)
# ================ Sakpata : roi de la terre. Peau peinte de points blancs, plumes (tenture d'Abomey), raphia, cauris, balai
def balai(X):
    c=X.P['lc'];u,f=_axes(X);_baton(X,-(21.5-c),10+c,'bois',.7,(.04,1.1));w=lambda a,g,z=0:X.w(X.ma+u*(a+c)+f*g+A(0,0,z));B=[]
    for i in range(15):
        t=i/14*2-1;z=1.5*np.cos(i*2.4);B.append((w(9.,t*.7,z*.5),w(22.5-3.2*t*t+.8*(i%2),t*5.2,z)))
    D=lambda p:np.stack([cone(p,a,b_,.85,.62)[0] for a,b_ in B]);X.add(lambda p:D(p).min(0),lambda p:(uni(p,'m_paille'),np.where(D(p).argmin(0)%2==0,.12,-.16)))
    for a,m in((8.2,'m_nacre'),(9.6,'m_rouge'),(11.,'m_nacre')):
        q=[w(a,-1.),w(a,1.)];X.add(lambda p,q=q:cone(p,*q,1.15,1.15)[0],lambda p,m=m:(uni(p,m),np.where(np.sin(p[:,0]*3.4)>0,.08,-.12)),.05)
    X.pointe=X.ma+u*(20+c)+f*2;X.mid=X.ma+u*(10+c)
def dos_s(X):
    franges(X,'m_raphia',9.4,9.6,32);rang(X,((.4,14.4,4.4),(5.4,10.4,4.),(7.,6.2,.6),(5.4,10.4,-4.),(.4,14.4,-4.4)),('m_nacre','m_nacre','noir'),.95,20);rang(X,((.4,14.2,3.4),(5.,12.2,2.6),(5.9,10.4,0),(5.,12.2,-2.6),(.4,14.2,-3.4)),('m_rouge','noir'),.8,16)
VODUN['sakpata']=_f(ech=1.1,pois=1,peau='p_sakpata',tenue='robe',tissu='m_raphia',motif='etages',plis=0,haut='m_raphia',haut_max=20,bijou='m_nacre',ceinture='m_nacre',fin=1,pan=None,torse=1.1,bras=1.12,jambes=1.,ampleur=1.3,evase=.42,objet=balai,dos=dos_s,collier=None)
RV['sakpata']=base(yaw=17.,lean=1.,main_l=A(12.4,25.,-6.6),lance=A(.3,1,0),lc=0.,main_p=A(-2.6,19.4,11.4),pied_p=A(-2.2,0,2.8),pied_l=A(2.6,0,-2.6),nod=1.)
# ================ Legba : statue de terre vivante, yeux de cauris, grand chapeau (Porto-Novo, 1930), récade
def chapeau(X,mat,r=10.4,y=3.9,hc=2.6,bande='m_pourpre'):
    h,Rh=X.h,X.Rh;c=h(-.6,y,0);k=h(-.8,y+hc*.5,0)
    def ma(p):
        x,z=q_(X,p).T[[0,2]];r_=np.hypot(x+.6,z);yy=q_(X,p)[:,1];M=uni(p,mat);dv=np.where(np.floor(r_*.85+np.arctan2(z,x)*.6)%2==0,.08,-.1);o=(r_<5.4)&(yy>y+.6)&(yy<y+2.);M[o]=MI[bande];dv[o]=0;return M,dv
    X.add(lambda p:smin(ell(p,c,Rh,A(r,.95,r)),np.maximum(cone(p,h(-.6,y+.2,0),h(-1.,y+hc,0),4.5,3.9)[0],-(q_(X,p)[:,1]-y+.4)),.7),ma,.06)
def grande_recade(X):
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);Q=[(q(-13,0),.72),(q(3,.25),.8),(q(11.,0),.95),(q(15.4,.8),1.35),(q(17.4,4.),1.4),(q(15.,7.2),1.15),(q(11.8,7.2),.5)]
    X.add(lambda p:np.min([cone(p,Q[i][0],Q[i+1][0],Q[i][1],Q[i+1][1])[0] for i in range(6)],0),'bois',.18)
    for a,b_ in((-12.6,-11.),(8.4,9.6),(11.6,12.8)):
        z=[q(a,0),q(b_,0)];X.add(lambda p,z=z:cone(p,*z,1.25,1.25)[0],'m_or',.08)
    k=q(16.4,2.4);X.add(lambda p:cone(p,k,k+A(0,0,.8),1.5,1.4)[0],'m_nacre',.1);X.pointe=X.ma+u*15+f*7;X.mid=X.ma+u*6
def dos_l(X):
    chapeau(X,'m_paille');franges(X,'m_pourpre',7.6,8.6,28);rang(X,((.6,14.2,4.),(5.4,10.2,3.),(6.4,6.8,0),(5.4,10.2,-3.),(.6,14.2,-4.)),('m_nacre','m_nacre','cuir'),1.05,17);manteau(X,'m_pourpre','m_or',.7,4.6,7,0)
VODUN['legba']=_f(ech=1.1,peau='p_legba',tenue='courte',tissu='m_pourpre',plis=.34,frange=1,ampleur=1.34,evase=.3,long=13.6,haut=None,muscles=1,bijou='m_nacre',ceinture='m_nacre',pan=None,torse=1.12,bras=1.14,jambes=1.1,objet=grande_recade,dos=dos_l,collier=None)
RV['legba']=base(yaw=17.,lean=2.,hip=A(-.4,20.,0),main_l=A(11.2,22.6,-7),lance=A(.06,1,0),main_p=A(-1.4,18.4,11.),pied_p=A(-3.6,0,3.4),pied_l=A(3.8,0,-3.),nod=0.)
# ================ Gu : d'après la statue d'Akati Ekplékendo (Louvre) : chapeau couronné d'outils, chaîne, tunique de fer, grand sabre
def coiffe_gu(X):
    h,Rh=X.h,X.Rh;y=4.2;c=h(-.6,y,0);X.add(lambda p:smin(ell(p,c,Rh,A(9.8,.95,9.8)),np.maximum(ell(p,h(-.6,y,0),Rh,A(4.8,2.6,4.8)),-(q_(X,p)[:,1]-y+.4)),.6),lambda p:(np.where(np.abs(np.hypot(*(q_(X,p)+A(.6,0,0)).T[[0,2]])-9.2)<.5,MI['v_rouille'],MI['fer']),np.full(len(p),.04)))
    for i,(x,z,ha,g) in enumerate(((8.,1.,7.4,0),(3.6,3.4,9.,1),(-1.,1.,11.,2),(-5.4,3.4,9.4,0),(-9.,1.,7.4,3))): # lame, houe, flèche, crochet
        a,b_=h(x-.6,y+.4,z),h((x-.6)*1.3,y+ha,z);t=norme(b_-a);sd=Rh@A(1,0,0);S=[(a,b_,.42,.4)]
        if g==0:S=[(a,a*.5+b_*.5,.5,.5),(a*.5+b_*.5,a*.3+b_*.7,.45,1.05),(a*.3+b_*.7,b_+t*.8,1.05,.1)]
        if g==1:S+=[(b_,b_+sd*2.4-t*1.,.6,.8)]
        if g==2:S+=[(b_-t*1.4-sd*1.5,b_+t*.9,.5,.4),(b_-t*1.4+sd*1.5,b_+t*.9,.5,.4)]
        if g==3:S+=[(b_,b_-sd*1.6+t*.9,.5,.5),(b_-sd*1.6+t*.9,b_-sd*3.-t*.8,.5,.4)]
        X.add(lambda p,S=S:np.min([cone(p,*q)[0] for q in S],0),'argent' if g in(0,2) else 'fer',.12 if z>0 else -.08)
    a,b_=h(-9.2,y-.6,3.2),X.w(X.b(-3.4,6.6+.4*X.P['pan'],6.4));n=9;W=[a*(1-i/n)+b_*i/n for i in range(n+1)];X.add(lambda p:np.min([cone(p,q,q+A(0,.5 if i%2 else 0,0),.85 if i%2 else .55,.85 if i%2 else .55)[0] for i,q in enumerate(W)],0),'fer',.16)
def armure(X):
    for s in(1,-1):
        for j,(y,dx,rr) in enumerate(((12.6,0,A(4.,2.6,3.6)),(10.4,.2,A(3.5,2.3,3.2)))):
            c=X.w(X.b(dx,y+X.resp,s*(7.2+.5*j)));X.add(lambda p,c=c,rr=rr:np.maximum(ell(p,c,X.Rb,rr),-((p-c)@X.Rb)[:,1]-.7),lambda p,c=c:(np.where(((p-c)@X.Rb)[:,1]<.1,MI['v_rouille'],MI['fer']),np.full(len(p),.08)),.03 if s>0 else -.1)
    for dx in(-1.6,1.4): # double cloche de fer
        a,b_=X.w(X.hip+A(dx-1.2,1.,6.2)),X.w(X.hip+A(dx-1.4+.4*X.P['pan'],-4.,7.));X.add(lambda p,a=a,b_=b_:cone(p,a,b_,.6,1.6)[0],'v_rouille',.12)
def grand_sabre(X):X.pointe,X.mid=_gubasa(X,X.ma,X.axl,23.);X.bout2=X.mains[0];X.mil2=X.mains[0]
def dos_g(X):coiffe_gu(X);armure(X);rang(X,((1.2,13.8,4.8),(5.,10.8,2.8),(5.8,8.8,0),(5.,10.8,-2.8),(1.2,13.8,-4.8)),('fer','argent'),.85,16)
VODUN['gu']=_f(ech=1.12,peau='p_gu',tenue='courte',tissu='m_fer',motif='plaques',plis=0,long=13.8,haut='m_fer',haut_max=20,bijou='v_rouille',ceinture='v_rouille',pan=None,torse=1.26,bras=1.3,jambes=1.16,evase=.22,objet=grand_sabre,dos=dos_g,collier=None)
RV['gu']=base(yaw=17.,lean=0.,main_l=A(11.6,20.4,-7.4),lance=A(.2,1,0),main_p=A(-1.4,18.2,11.4),fl=A(.62,-.78,0),pied_p=A(-4.2,0,3.8),pied_l=A(4.2,0,-3.4))
# ================ Mawu-Lisa : la lune et le soleil derrière un seul visage, drapé blanc
def grand_halo(X):
    h=X.h;k=1+.1*(X.P['ouvre']);c=h(0,3.2,0)+A(0,0,-7.);so,lu=c+A(5.6,0,0),c+A(-4.6,.4,-.6)
    def fs(p):x,y,z=(p-so).T;r=np.hypot(x,y);a=np.arctan2(y,x);t=np.abs(((a*20/(2*np.pi))%1)-.5)*2;n=np.floor(a*20/(2*np.pi))%2;return np.maximum(r-(10.*k+np.clip(1-t*1.5,0,1)*(4.8-1.8*n)),np.abs(z)-.6)*.5
    def ms(p):x,y,z=(p-so).T;r=np.hypot(x,y);return np.where(r>10.*k,MI['m_or'],MI['v_soleil']),np.where(r>10.*k,.1,np.where(np.abs(r-8.)<.45,-.2,np.where(r>8.,.12,.0)))
    X.add(fs,ms,.02)
    def fl(p):x,y,z=(p-lu).T;return np.maximum(np.maximum(np.hypot(x,y)-12.4*k,9.8*k-np.hypot(x-4.8,y-.6)),np.abs(z)-1.)*.7
    X.add(fl,lambda p:(uni(p,'argent'),np.where(np.hypot(*(p-lu).T[:2])>11.2*k,.24,np.where(np.sin(p[:,0]*1.3)*np.sin(p[:,1]*1.1)>.55,-.05,.12))),.04)
def drape(X): # pan de drap blanc sur l'épaule, qui descend jusqu'au sol
    pn=X.P['pan'];S=[]
    for i in range(6):
        u=i/5;a=X.b(1.4-3.2*u,13.6+X.resp,3.6+1.4*u);m=X.b(3.6-6.6*u,5.,5.6+1.4*u);e=A(X.hip[0]+3.4-9.6*u-.6*abs(pn),3.6+1.4*np.sin(i*2.),8.2-.6*u+.5*X.P['queue']*.4);S.append((X.w(a),X.w(m),X.w(e)))
    D=lambda p:np.stack([np.minimum(cone(p,a,m,1.1,1.3)[0],cone(p,m,e,1.3,1.5)[0]) for a,m,e in S])
    X.add(lambda p:D(p).min(0),lambda p:(np.where(p[:,1]<np.array([q[2] for q in S])[D(p).argmin(0)][:,1]+1.,MI['m_or'],MI['m_blanc']),np.where(D(p).argmin(0)%2==0,.1,-.14)),.02)
def dos_m(X):grand_halo(X);drape(X);rang(X,((.6,14.,3.),(4.4,9.6,2.2),(5.,6.2,0),(4.4,9.6,-2.2),(.6,14.,-3.)),('m_nacre','argent'),.75,22);rang(X,((.6,13.8,2.6),(3.9,11.4,1.6),(4.2,10.4,0),(3.9,11.4,-1.6),(.6,13.8,-2.6)),('m_nacre','m_or'),.7,16)
VODUN['mawulisa']=_f(ech=1.1,fem=1,peau='p_mawu',tenue='robe',tissu='m_blanc',plis=.2,haut='m_blanc',toge='m_or',bijou='m_or',ceinture='m_or',fin=1,pan=None,ampleur=1.24,evase=.55,bras=1.12,objet=astres,dos=dos_m,collier=None)
RV['mawulisa']=base(yaw=17.,ouvre=0.,lean=0.,hip=A(0,21.4,0),main_l=A(10.6,24.8,-6.8),main_p=A(-8.6,24.,8.4),pied_p=A(-1.7,0,2.4),pied_l=A(1.9,0,-2.3))
# ================ Dan Ayidohwêdo : serpent géant à cornes (bas-reliefs d'Abomey), l'arc-en-ciel court le long de son corps
KD=1.5
def dan_corps(P,C):
    parts=[];V=ry(rad(P['yaw']));w=lambda v:V@v;add=lambda f,m,dv=0.:parts.append(Part(f,m if callable(m) else fixe(m),dv));n=60;Q,L=courbe([q*KD for q in P['pts']],n);W=np.array([w(q) for q in Q])
    r=np.array([.8+4.4*np.sin(np.pi*min(1,(i/n)*1.6)/2)**.8-1.2*max(0,(i/n-.66)/.34) for i in range(n)]);Q=[q+A(0,max(0,r[i]-q[1]),0) for i,q in enumerate(Q)];W=np.array([w(q) for q in Q])
    S=lambda p:np.stack([cone(p,W[i],W[i+1],r[i],r[i+1])[0] for i in range(n-1)]);T=np.array([norme(W[min(n-1,i+1)]-W[max(0,i-1)]) for i in range(n)])
    H=[] # le ventre regarde le sol, puis l'avant quand le corps se dresse
    for i in range(n):
        t=T[i];b_=A(0,-1,0)*(1-min(1,abs(t[1])*1.25))+w(A(1,0,0))*min(1,abs(t[1])*1.25)*(1 if i>n*.55 else .2);H.append(norme(b_-t*(b_@t)))
    H=np.array(H);pas=L/(n-1);AR=np.array([MI[q] for q in('d_rouge','d_orange','d_or','d_vert','d_bleu','d_violet')])
    def ma(p):
        j=S(p).argmin(0);a=p-W[j];l=(a*T[j]).sum(1);a=a-T[j]*l[:,None];c=(a*H[j]).sum(1)/(np.linalg.norm(a,axis=1)+1e-9);th=np.degrees(np.arccos(np.clip(c,-1,1))) # 0 : ventre, 180 : dos
        x=(180-th)/24.;M=AR[np.clip(x,0,5).astype(int)];s=(j*pas+l)/2.;dv=np.where((np.floor(s)+np.floor(x*2))%2==0,-.02,-.2);o=th<44;M[o]=MI['m_ventre'];dv[o]=np.where((s[o]*.9)%1<.3,-.2,.08);return M,dv
    add(lambda p:S(p).min(0),ma)
    h=Q[-1];d=norme(Q[-1]-Q[-3]);d=norme(d*A(1,.35,1)+A(.35,0,0));up=norme(A(0,1,0)-d*d[1]);sd=np.cross(d,up);R=np.stack([w(d),w(up),w(sd)],1);g=P['gueule']*.62;k=1.75;at=lambda x,y,z=0:w(h)+R@A(x*k,y*k,z*k);l_=lambda p:((p-w(h))@R).T/k
    U=[at(-.8,.4),at(2.2,.8+.9*g),at(6.4,.0+3.2*g)];B=[at(1.4,.4+.5*g,z) for z in(1.5,-1.5)]
    def mt(p):
        x,y,z=l_(p);M=uni(p,'d_violet');M[y<1.5]=MI['d_bleu'];M[y<.5]=MI['d_vert'];dv=np.where((np.floor(x*1.5)+np.floor(y*1.6))%2==0,.1,-.03);o=(y<-.35+.45*g*x)&(x>.6);M[o]=MI['m_ventre'];dv[o]=.04;o=(np.abs(z)>.45)&(np.abs(x-6.7)<.4)&(np.abs(y-.5-3.*g)<.35);dv[o]=-.5;return M,dv
    add(lambda p:smin(smin(cone(p,U[0],U[1],2.6*k,2.5*k)[0],cone(p,U[1],U[2],2.3*k,1.25*k)[0],1.2),np.min([cone(p,q,q+.01,1.75*k,1.75*k)[0] for q in B],0),1.),mt,.05)
    D=[at(.2,-1.1),at(5.6,-1.2-3.*g)];add(lambda p:cone(p,D[0],D[1],1.8*k,.8*k)[0],'m_ventre',-.05)
    if g>.15:
        G=[at(1.6,-.2),at(4.6,0)];add(lambda p:cone(p,*G,1.3*k,.9*k)[0],'m_rouge',-.1);K_=[at(5.2,.1+2.6*g,z) for z in(-.9,.9)];add(lambda p:np.min([cone(p,q,q-R@A(.4,2.9,0),.75,.15)[0] for q in K_],0),'lin',.2)
    if P['langue']>.5:
        l=[at(6.4,-.8),at(9.,-1.)];b1,b2=at(10.4,-.2),at(10.4,-1.8);add(lambda p:np.minimum(cone(p,*l,.5,.45)[0],np.minimum(cone(p,l[1],b1,.45,.35)[0],cone(p,l[1],b2,.45,.35)[0])),'m_rouge',.12)
    for s in(1,-1): # deux grandes cornes
        O=[at(1.4,2.,s*1.3),at(-.8+.9*s,4.,s*2.4),at(-2.6+1.5*s,5.6,s*3.),at(-3.+1.7*s,7.6,s*3.1),at(-1.8+1.5*s,9.2,s*2.8)];add(lambda p,O=O:np.min([cone(p,O[i],O[i+1],[2.3,2.1,1.7,1.2,.3][i],[2.3,2.1,1.7,1.2,.3][i+1])[0] for i in range(4)],0),lambda p,O=O:(uni(p,'m_corne'),np.where(np.sin((p@R[:,1])*3.2)>0,.1,-.1)),.03 if s>0 else -.16)
    X=Ctx();X.P,X.C,X.V,X.w=P,C,V,w;X.C0=w(h);X.Rh=R;X.oeil=at(2.7,1.7,2.4);X.bouche=at(6.5,0);X.pointe=at(6,0);X.mid=at(-4,0);X.main=X.mainp=X.pointe;X.centre=w(Q[int(n*.7)]);X.sol=w(A(0,0,0));return parts,X
VODUN['dan']=dict(serpent=dan_corps,peau='d_vert',oeil=(255,206,60))
VODUN['mamiwata']['ech']=1.

# ================ reprise : têtes dessinées d'un seul tenant (profils.py), corps au plus près des illustrations
def hache3(X): # hache à deux lames, tenue loin du museau
    u=X.axl;_baton(X,-11.,20.,'bois',.75,(.04,.95));c,R=_plat(X,17.6);l=lambda p:((p-c)@R).T
    for a in(12.8,14.,21.):
        q=X.w(X.ma+u*a);X.add(lambda p,q=q:cone(p,q,q+R@A(0,.6,0),1.1,1.1)[0],'m_or',.05)
    def f(p):g,a,n=l(p);g=np.abs(g);h=.9+.62*np.clip(g-1.2,0,9)**1.12;return np.maximum(np.maximum(np.abs(a)-h,np.hypot(g+1.6,a)-8.8),np.abs(n)-(.95-.07*g))*.72
    def ma(p):g,a,n=l(p);r=np.hypot(np.abs(g)+1.6,a);M=uni(p,'fer');dv=np.full(len(p),.02);o=r>7.5;M[o]=MI['argent'];dv[o]=.22;return M,dv
    X.add(f,ma);X.add(lambda p:cone(p,c,c+R@A(0,.01,0),1.7,1.7)[0],'m_or',.12);X.pointe=X.ma+u*17.6+_axes(X)[1]*7;X.mid=X.ma+u*10
def dos_h2(X):
    manteau(X,'m_indigo','m_indigo');rang(X,((1.4,13.6,5.),(4.6,10.4,3.2),(5.2,7.6,0),(4.6,10.4,-3.2),(1.4,13.6,-5.)),('m_rouge','m_rouge','m_or'),.85,20);rang(X,((1.6,13.2,5.2),(5.,9.,3.),(5.6,5.8,0),(5.,9.,-3.),(1.6,13.2,-5.2)),('m_nacre','m_nacre','cuir'),.8,18)
    g=X.w(X.hip+A(3.8,1.6,0));X.add(lambda p:cone(p,g,g+.01,1.6,1.6)[0],'m_or',.1)
VODUN['heviosso'].update(tete=cou,objet=hache3,dos=dos_h2,ceinture='m_rouge')
def balai2(X): # balai de fibres : brins serrés, liés de cauris
    c=X.P['lc'];u,f=_axes(X);_baton(X,-(21.5-c),9+c,'bois',.7,(.04,1.1));w=lambda a,g,z=0:X.w(X.ma+u*(a+c)+f*g+A(0,0,z));B=[]
    for i in range(11):
        t=i/10*2-1;z=1.*np.cos(i*2.4);B.append((w(9.,t*.9,z*.5),w(20.-1.4*t*t+1.1*(i%2),t*3.1,z)))
    D=lambda p:np.stack([cone(p,a,b_,.7,.5)[0] for a,b_ in B]);X.add(lambda p:D(p).min(0),lambda p:(uni(p,'m_paille'),np.where(D(p).argmin(0)%2==0,.12,-.2)))
    for a,m in((8.4,'m_nacre'),(9.8,'m_rouge'),(11.2,'m_nacre')):
        q=[w(a,-.8),w(a,.8)];X.add(lambda p,q=q:cone(p,*q,1.05,1.05)[0],lambda p,m=m:(uni(p,m),np.where(np.sin(p[:,0]*3.4)>0,.08,-.12)),.05)
    X.pointe=X.ma+u*(18+c)+f*1.5;X.mid=X.ma+u*(10+c)
VODUN['sakpata']['objet']=balai2
def crosse(X): # bâton de bois à boucle, un seul bois du pied à la tête
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);_baton(X,-13.5,12.,'bois',.8,(.04,1.1))
    Q=[q(12+4.*(1-np.cos(t)),2.9*np.sin(t)*1.) for t in np.linspace(0,1.72*np.pi,12)];X.add(lambda p:np.min([cone(p,Q[i],Q[i+1],1.,1.)[0] for i in range(11)],0),'bois',.12)
    for a in(9.6,11.4):
        z=[q(a,-.2),q(a,.2)];X.add(lambda p,z=z:cone(p,*z,1.25,1.25)[0],'cacao',.12)
    X.pointe=X.ma+u*18;X.mid=X.ma+u*8
def dos_l2(X):
    franges(X,'m_pourpre',7.2,7.4,28);rang(X,((.6,14.2,4.),(5.4,10.2,3.),(6.4,6.8,0),(5.4,10.2,-3.),(.6,14.2,-4.)),('m_nacre','m_nacre','cuir'),1.05,17)
VODUN['legba'].update(objet=crosse,dos=dos_l2,haut='m_pourpre',haut_max=20,ceinture='m_or',ampleur=1.04,evase=.16)
def deux_astres(X): # deux boules flottent à ses côtés : le soleil devant elle, la lune derrière
    k=1+.14*X.P['ouvre'];h_=X.hip[1];y=np.sin(X.resp*2.)*.4
    so,lu=A(X.hip[0]+16.2+1.2*X.P['ouvre'],h_+15.+y,-2.),A(X.hip[0]-15.4-1.2*X.P['ouvre'],h_+15.-y,-2.)
    def fs(p): # disque bombé et rayons
        x,z_,n=(p-so)[:,0],(p-so)[:,1],(p-so)[:,2];r=np.hypot(x,z_);a=np.arctan2(z_,x);t=np.abs(((a*12/(2*np.pi))%1)-.5)*2;return np.maximum(r-(5.2*k+np.clip(1-t*1.35,0,1)*3.2*k),np.abs(n)-.7)*.5
    X.add(fs,'m_or',-.05);X.add(lambda p:np.linalg.norm(p-so,axis=1)-5.*k,'v_soleil',.16)
    C=[(A(-1.6,1.8,4.),1.5),(A(1.9,-.6,4.2),1.1),(A(-.8,-2.4,4.),1.2),(A(2.,2.8,3.4),.8)]
    X.add(lambda p:np.linalg.norm(p-lu,axis=1)-5.6*k,lambda p:(uni(p,'argent'),np.where(np.min([np.linalg.norm(p-lu-c*k,axis=1)-r*k-.4 for c,r in C],0)<0,-.14,.16)),.02)
    X.pointe=X.V.T@so;X.mid=X.ma;X.lune=lu
VODUN['mawulisa'].update(motif='galon',plis=.26,objet=deux_astres,dos=lambda X:(rang(X,((.6,14.,3.),(4.4,9.6,2.2),(5.,6.2,0),(4.4,9.6,-2.2),(.6,14.,-3.)),('m_nacre','argent'),.75,22),rang(X,((.6,13.8,2.6),(3.9,11.4,1.6),(4.2,10.4,0),(3.9,11.4,-1.6),(.6,13.8,-2.6)),('m_nacre',),.7,16)))
RV['heviosso'].update(main_l=A(13.2,22.4,-6.6),lance=A(.36,1,0))
RV['legba'].update(main_l=A(13.,21.6,-6.6),lance=A(.2,1,0))
RV['mawulisa'].update(main_l=A(10.6,22.6,-6.4),main_p=A(-7.4,21.,9.))
