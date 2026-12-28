import sys,numpy as np;from moteur import *
rad=np.radians
def ik(a,t,l1,l2,pole):
    v=t-a;d=min(np.linalg.norm(v),(l1+l2)*.995);u=norme(v);x=(l1*l1-l2*l2+d*d)/(2*d);h=np.sqrt(max(l1*l1-x*x,0))
    w=norme(pole-u*(pole@u));return a+u*x+w*h,a+u*d
def base():return dict(yaw=32,hip=A(0,20.3,0),lean=3,twist=0,pied_p=A(-3.0,0,3.0),pied_l=A(3.0,0,-2.9),tp=0,tl=0,
    main_p=A(-1.2,18.4,9.4),main_l=A(8.6,26,-6.8),lance=A(0.03,1,0),lc=2.,nod=0,ty=0,aile=0.,batt=0.,pan=0.,oeil=0,respire=0.)
def modele(P):
    V=rx(rad(9))@ry(rad(P['yaw']))            # monde -> écran
    w=lambda v:V@v
    T=ry(rad(P['twist']))@rz(-rad(P['lean'])) # buste
    hip=P['hip'];b=lambda *v:hip+T@A(*v)
    resp=P['respire'];parts=[];add=lambda f,m,dv=0.:parts.append(Part(f,m if callable(m) else fixe(m),dv))
    # ---- jambes
    H=rz(0)
    for s,pied,inc,dv in((1,P['pied_p'],P['tp'],0),(-1,P['pied_l'],P['tl'],-.2)):
        h=hip+A(0,-.5,s*2.3);ch=pied+A(-.6,2.2,0)+A(-np.sin(rad(inc))*2.2,0,0)*0;g,ch=ik(h,ch,9.3,9.0,A(1,0,.12*s))
        Rp=rz(-rad(inc));ta=ch+Rp@A(-.9,-1.2,0);or_=ch+Rp@A(3.6,-1.5,.25*s)
        W=[w(x) for x in(h,g,ch,ta,or_)];mol=w(g*.62+ch*.38+A(-.75,0,0))
        def f(p,W=W,mol=mol):
            d=smin(cone(p,W[0],W[1],2.6,1.75)[0],cone(p,W[1],W[2],1.65,1.05)[0],.8);d=smin(d,cone(p,mol,W[2],1.55,.9)[0],1.)
            return smin(d,cone(p,W[3],W[4],1.05,.75)[0],.8)
        def m(p,W=W):
            _,h=cone(p,W[1],W[2],1,1);gd=cone(p,W[1],W[2],1,1)[0]
            M=np.full(len(p),MI['peau']);M[(h>.72)&(h<.98)]=MI['or'];s_=cone(p,W[3],W[4],1.05,.75)[0]<cone(p,W[1],W[2],1.7,1.1)[0]-.1
            M[s_]=MI['peau'];return M,np.zeros(len(p))
        add(f,m,dv)
    # ---- pagne
    kx=[ik(hip+A(0,-.5,s*2.3),pp+A(-.6,2.2,0),9.3,9.0,A(1,0,.12*s))[0] for s,pp in((1,P['pied_p']),(-1,P['pied_l']))]
    c0=hip+A(0,2.2,0);cx=(kx[0][0]+kx[1][0])/2;ec=abs(kx[0][0]-kx[1][0]);c1=A(hip[0]+(cx-hip[0])*.75,hip[1]-7.6,0)
    axe=c1-c0;L=np.linalg.norm(axe);R=V;C0=w(c0)
    def loc(p):q=(p-C0)@R;t=-q[:,1]/L;x=q[:,0]-axe[0]*np.clip(t,0,1);return x,t,q[:,2]
    def kilt(p):
        x,t,z=loc(p);tt=np.clip(t,0,1);a=3.3+(1.6+ec*.42)*tt;b=4.95+.9*tt;th=np.arctan2(z,x);k=1+.035*np.sin(th*13)*tt
        d=(np.sqrt((x/(a*k))**2+(z/(b*k))**2)-1)*np.minimum(a,b);return np.maximum(d,np.maximum(-t,t-1)*L)*.8
    def km(p):
        x,t,z=loc(p);M=np.full(len(p),MI['lin']);th=np.arctan2(z,x);dv=.13*np.sin(th*13)*np.clip(t*1.6,0,1)
        M[t<.2]=MI['or'];M[t>.9]=MI['or'];dv[(t<.2)|(t>.9)]=0;return M,dv
    add(kilt,km)
    pa=[w(c0+A(3.9,-1,0)),w(c0+A(4.6+axe[0]*.6+ec*.22+P['pan'],-6,0)),w(c0+A(4.8+axe[0]+ec*.34+P['pan']*1.7,-10.6,0))]
    def pan(p):return np.minimum(cone(p,pa[0],pa[1],1.0,1.25)[0],cone(p,pa[1],pa[2],1.25,1.4)[0])
    def pm(p):
        h1=cone(p,pa[0],pa[2],1,1)[1];M=np.full(len(p),MI['turq']);M[h1>.86]=MI['or'];M[(h1>.42)&(h1<.55)]=MI['or'];M[h1<.12]=MI['rouge'];return M,np.zeros(len(p))
    add(pan,pm)
    # ---- buste
    Rb=V@T;tail,chest=w(b(0,2.2,0)),w(b(.2,9.4+resp,0));pe=[w(b(2.0,9.9+resp,s*2.1)) for s in(1,-1)];ab=w(b(1.2,4.5,0))
    def torse(p):
        d=smin(ell(p,chest,Rb,A(3.4,4.3,5.5)),ell(p,tail,Rb,A(2.7,3.6,3.5)),2.4);d=smin(d,ell(p,ab,Rb,A(1.9,3.4,2.4)),1.)
        for q in pe:d=smin(d,ell(p,q,Rb,A(1.6,1.6,2.1)),.5)
        return d
    def tm(p):
        q=(p-tail)@Rb;dv=np.where((np.abs(q[:,2])<.42)&(q[:,0]>0)&(q[:,1]<7.5),-.14,0.);return np.full(len(p),MI['peau']),dv
    add(torse,tm)
    # collier large : anneaux
    cc=w(b(.55,12.7+resp,0));Rc=Rb@rz(-rad(22))
    def col(p):q=(p-cc)@Rc;return np.maximum(ell(p,cc-Rc@A(0,1.3,0),Rc,A(4.5,2.7,5.5)),-(q[:,1]+1.6))
    def cm(p):
        q=(p-cc)@Rc;r=np.sqrt((q[:,0]/4.5)**2+(q[:,2]/5.5)**2);M=np.full(len(p),MI['or']);M[r<.9]=MI['turq'];M[r<.72]=MI['or'];M[r<.6]=MI['lapis'];return M,np.full(len(p),.04)
    add(col,cm)
    # ---- bras
    axl=norme(P['lance']);mains=[]
    for s,mn,dv in((1,P['main_p'],.0),(-1,P['main_l'],-.06)):
        ep=b(.1,11.0+resp,s*6.1);co,ma=ik(ep,mn,6.3,6.0,A(-.8,-.55,.55*s) if s>0 else A(-.4,-1,.5*s));mains.append(ma)
        W=[w(x) for x in(ep,co,ma)];mi=w(ep*.55+co*.45)
        def f(p,W=W,mi=mi):
            d=smin(cone(p,W[0],W[1],2.15,1.35)[0],cone(p,W[1],W[2],1.45,.95)[0],.6);d=smin(d,cone(p,mi,mi+.01,1.75,1.75)[0],.6);return smin(d,cone(p,W[2],W[2]+.01,1.4,1.4)[0],.35)
        def m(p,W=W):
            d1,h1=cone(p,W[0],W[1],2.15,1.35);d2,h2=cone(p,W[1],W[2],1.45,.95);M=np.full(len(p),MI['peau']);a=d1<d2
            M[a&(h1>.52)&(h1<.74)]=MI['or'];M[~a&(h2>.52)&(h2<.86)]=MI['or'];return M,np.zeros(len(p))
        add(f,m,dv)
    # ---- lance (main arrière)
    ma=mains[1];ba_,bo=w(ma-axl*(21.5-P['lc'])),w(ma+axl*(19+P['lc']));fl=w(ma+axl*(23+P['lc']));fb,fm,fp=w(ma+axl*(19.5+P['lc'])),w(ma+axl*(22+P['lc'])),w(ma+axl*(28.5+P['lc']));Rl=np.stack([norme(np.cross(w(axl),A(0,0,1))),w(axl),norme(np.cross(np.cross(w(axl),A(0,0,1)),w(axl)))],1)
    add(lambda p:cone(p,ba_,bo,.5,.5)[0],lambda p:(np.where((cone(p,ba_,bo,1,1)[1]<.05)|(cone(p,ba_,bo,1,1)[1]>.93),MI['or'],MI['bois']),np.full(len(p),.14)))
    add(lambda p:np.minimum(np.minimum(cone(p,fb,fm,.75,1.75)[0],cone(p,fm,fp,1.75,.15)[0]),ell(p,bo,Rl,A(1.7,.7,1.))),lambda p:(np.full(len(p),MI['or']),np.where(((p-fl)@Rl)[:,0]>0,.2,-.02)))
    # ---- ailes
    o=P['aile']
    for s in(1,-1):
        E0=b(-2.9,11.5+resp,s*2.6);k=o
        poi=E0+T@((1-k)*A(-2.4,1.4,s*2.6)+k*A(-1.5,8.5+P['batt']*3,s*11.5))
        F=[];n=12
        for i in range(n):
            u=i/(n-1);dep=E0*u+poi*(1-u)
            ferm=A(-.22-.12*u,-1,s*(.10-.1*u));a=rad(62-158*u+P['batt']*16*(1-u));ouv=A(-.12,np.sin(a),s*np.cos(a))
            di=norme(T@norme((1-k)*norme(ferm)+k*ouv));lo=(1-k)*(23-7*u)+k*(20.5-8.5*u**1.3);F.append((dep,di,lo))
        F=[(w(a),V@d,l) for a,d,l in F];pw,pe_=w(poi),w(E0)
        def f(p,F=F,pw=pw,pe_=pe_):
            d=cone(p,pe_,pw,1.5,1.7)[0]
            for a,di,l in F:d=np.minimum(d,cone(p,a,a+di*l,1.45,1.05)[0])
            return d
        def m(p,F=F,pw=pw,pe_=pe_):
            D=np.stack([cone(p,a,a+di*l,1.45,1.05)[0] for a,di,l in F]);j=D.argmin(0);t=np.stack([((p-a)@di) for a,di,l in F])[j,np.arange(len(p))];l=np.array([x[2] for x in F])[j];u=t/l
            M=np.full(len(p),MI['lapis']);M[u<.6]=MI['turq'];M[u<.4]=MI['or'];M[u>.88]=MI['nuit'];M[u<.31]=MI['lapis'];M[cone(p,pe_,pw,1.5,1.7)[0]<.1]=MI['lapis']
            return M,np.where(j%2==0,.07,-.07)
        add(f,m,-.04 if s>0 else -.1)
    # ---- tête de faucon
    Rh=V@ry(rad(P['twist']*.4+P['ty']))@rz(-rad(P['nod']));tc=b(1.0,18.6+resp,0);C=w(tc);h=lambda *v:C+Rh@A(*v);cou=w(b(.3,12.8+resp,0))
    def tete(p):return smin(ell(p,h(0,0,0),Rh,A(4.5,4.1,3.9)),cone(p,h(-.9,-1.5,0),cou,3.3,3.5)[0],1.6)
    def hm(p):
        q=(p-C)@Rh;x,y,z=q.T;az=np.abs(z);M=np.full(len(p),MI['lapis']);dv=np.zeros(len(p))
        fa=(x>-.9)&(y<1.9)&(y>-3.0);M[fa]=MI['lin'];dv[fa]=.12
        M[(x>.1)&(x<1.85)&(y<-.2)&(y>-3.4)&(az>1.2)]=MI['nuit']      # larmier du faucon
        nq=(y<=-2.2)&(x<=-.9);dv[nq&(np.floor(y*.8)%2==0)]=-.12;return M,dv
    add(tete,hm)
    B=[h(3.3,-.1,0),h(5.6,-.9,0),h(5.9,-3.3,0)]
    add(lambda p:smin(cone(p,B[0],B[1],1.7,1.2)[0],cone(p,B[1],B[2],1.1,.3)[0],.5),lambda p:(np.where(((p-C)@Rh)[:,1]<-2.5,MI['noir'],MI['bec']),np.full(len(p),-.1)))
    # couronne double
    ca,cb=h(-.7,2.5,0),h(-1.2,5.9,0);ax=norme(cb-ca)
    add(lambda p:np.maximum(cone(p,ca,cb+ax*2,3.8,4.8)[0],(p-cb)@ax),lambda p:(np.where((p-ca)@ax<.95,MI['or'],MI['rouge']),np.zeros(len(p))))
    pk=[h(-4.6,4.5,0),h(-5.7,10.6,0)];add(lambda p:cone(p,*pk,1.25,.75)[0],'rouge')
    bl=[h(-1.0,5,0),h(-1.6,9.2,0),h(-1.8,11.2,0)]
    add(lambda p:smin(cone(p,bl[0],bl[1],3.0,1.7)[0],cone(p,bl[2],bl[2]+.01,1.55,1.5)[0],.7),'lin',.03)
    ur=[h(3.4,3.0,0),h(4.3,5.6,0)];add(lambda p:cone(p,*ur,.75,.85)[0],'or',.12)
    ey=h(2.35,.75,3.25);return parts,dict(oeil=ey,pointe=w(ma+axl*(28+P['lc'])),main=w(ma),centre=w(b(0,9,0)),tete=C,larme=Rh)
def image(P,sz=64,ech=.92,pied=(28,58)):
    parts,X=modele(P);G=rendu(parts,sz,ech,pied);im=pixels(G,parts)
    pj=lambda v:(int(np.floor(pied[0]+v[0]*ech)),int(np.floor(pied[1]-v[1]*ech)))
    x,y=pj(X['oeil']);vis=lambda a,b,c:im.__setitem__((b,a),(*c,255)) if 0<=a<sz and 0<=b<sz else None
    N=(14,10,26)
    if P['oeil']==2:
        for a in(-1,0,1):vis(x+a,y,N)
    else:
        g=P['oeil']==1;big=ech>1.3
        if big:
            for a in range(-2,3):vis(x+a,y-1,N)
            vis(x-2,y,N);vis(x-3,y,N);vis(x-1,y,(255,214,74));vis(x,y,(255,214,74) if g else N);vis(x+1,y,(255,244,190));vis(x+2,y,N)
            for a in range(-1,2):vis(x+a,y+1,N)
            if g:
                for a in(-1,0,1):vis(x+a,y,(255,255,230))
        else:
            vis(x-1,y-1,N);vis(x,y-1,N);vis(x+1,y-1,N);vis(x-1,y,N);vis(x,y,(255,205,60) if not g else (255,255,220));vis(x+1,y,N)
    return im,X,pj
