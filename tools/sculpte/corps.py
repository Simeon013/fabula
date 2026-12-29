"""Corps humanoïde commun, réglé par une fiche C (voir egypte.py). Repère du corps : x avant, y haut, z vers le spectateur."""
from moteur import *
rad=np.radians
def ik(a,t,l1,l2,pole):
    v=t-a;d=min(np.linalg.norm(v),(l1+l2)*.995);u=norme(v);x=(l1*l1-l2*l2+d*d)/(2*d);h=np.sqrt(max(l1*l1-x*x,0))
    w=norme(pole-u*(pole@u));return a+u*x+w*h,a+u*d
def base(**k):
    P=dict(yaw=32.,hip=A(0,20.3,0),lean=3.,twist=0.,pied_p=A(-3.0,0,3.0),pied_l=A(3.0,0,-2.9),tp=0.,tl=0.,
    main_p=A(-1.2,18.4,9.4),main_l=A(8.6,26,-6.8),lance=A(0.03,1,0),lc=2.,nod=0.,ty=0.,aile=0.,batt=0.,pan=0.,respire=0.,queue=0.,gueule=0.,prise=0.,ecart=13.,fl=A(-.35,1,0),fm=A(-.55,-.8,0),pu=A(-13,9,11),pd=A(-11,-4,9),chaud=0.,forge=0.,danse=0.,ouvre=1.,onde=0.,corde=0.,fleche=0.)
    P.update(k);return P
class Ctx:pass
def motif(nom,M,dv,th,y): # étoffes : th angle autour du corps, y hauteur
    f=lambda a,b:(a%1)<b
    if nom=='grille':o=f(y/4.6,.26)|f(th*1.45,.24);M[o]=MI['lin'];dv[o]=-.04
    elif nom=='kente':
        o=f(y/5.6+.15,.27);M[o]=MI['or'];o2=o&f(th*1.3,.4);M[o2]=MI['vert'];o3=(~o)&f(th*1.3+.5,.16);M[o3]=MI['noir'];dv[o3]=.2
    elif nom=='galon':o=f(th*.75+.1,.17);M[o]=MI['or']
    elif nom=='perles':o=f(th*.95+.2,.2);M[o]=MI['lin'];dv[o]=np.where(np.floor(y[o]*.8)%2==0,.06,-.14)
    elif nom=='moitie':o=th<0;M[o]=MI['e_noir'] # rouge d'un côté, noir de l'autre
    elif nom=='vagues':
        o=np.abs(((y+.9*np.sin(th*6))/3.6)%1-.5)<.13;M[o]=MI['lin'];dv[o]=-.02;o2=(~o)&f(th*1.6,.2)&f(y/3.6+.12,.3);M[o2]=MI['argent']
    elif nom=='eclairs': # pagne clair, un zigzag d'orage qui court autour
        z=np.abs(((th*1.6)%1)-.5)*2;o=np.abs(y-(4.+2.4*z))<.6;M[o]=MI['v_orage'];o=np.abs(y-(6.6+2.4*z))<.4;M[o]=MI['v_rouille']
    elif nom=='points':g=np.floor(y/2.5);o=(np.abs((y/2.5)%1-.5)<.25)&(np.abs(((th*1.5+.5*(g%2))%1)-.5)<.24);M[o]=MI['lin'];dv[o]=-.05
    elif nom=='ecailles':g=np.floor(y/1.9);u=((th*2.3+.5*(g%2))%1-.5)*2;k=(y/1.9)%1;dv[:]=np.where(k>1-.5*u*u-.12,-.26,.1-.12*k)
    elif nom=='mailles':g=np.floor(y/1.6);o=((th*3.+.5*(g%2))%1)<.3;dv[o]=-.16;o=(y%5.6)<.9;M[o]=MI['v_rouille'];dv[o]=0
    elif nom=='astres': # jour devant, nuit derrière
        o=np.abs(th)>1.35;M[o]=MI['v_nuit'];g=np.floor(y/3.1);e=o&(np.abs((y/3.1)%1-.5)<.17)&(np.abs(((th*1.9+.37*g)%1)-.5)<.13);M[e]=MI['argent'];dv[e]=.15;o=(~o)&((((th*1.5+.5*(np.floor(y/3.4)%2))%1)<.22)&((y/3.4)%1<.5));M[o]=MI['v_rouille'];dv[o]=.1
    elif nom=='plaques': # tunique de fer : grandes tôles rivetées, la braise luit aux jointures
        g=np.floor(y/5.2);u=(th*.95+.5*(g%2))%1;o=(u<.075)|(((y/5.2)%1)<.1);dv[o]=-.3;o=(u<.05)&(((y/5.2)%1)>.45);M[o]=MI['m_braise'];dv[o]=.1;o=(((y/5.2)%1)>.16)&(((y/5.2)%1)<.36)&(np.abs(((u*3)%1)-.5)<.16);M[o]=MI['argent'];dv[o]=.12
    elif nom=='etages': # raphia en étages, bandes de couleur qui s'ouvrent quand il tourne
        g=np.floor(y/4.4);k=(y/4.4)%1;dv[:]=.14-.3*k+.09*np.sign(np.sin(th*15+g));o=(g%3==1);M[o]=MI['m_rouge'];o=(g%3==2)&(k<.8);M[o]=MI['v_terre'];o=(k>.8)&(g%3!=0)&(np.sin(th*11+g*2)>0);M[o]=MI['m_nacre'];dv[o]=.1
    elif nom=='galon': # drap clair bordé d'or
        o=y>17.2;M[o]=MI['m_or']
    elif nom=='bandes': # drap clair, bas brodé : indigo, or, rouge
        o=np.abs(y-8.8)<.5;M[o]=MI['m_or'];o=(y>9.3)&(y<11.6);M[o]=MI['m_indigo'];dv[o]=0;o=(y>9.8)&(y<11.)&(np.abs(((th*1.7)%1)-.5)<.17);M[o]=MI['m_blanc'];dv[o]=.1;o=np.abs(y-12.)<.5;M[o]=MI['m_rouge']
    elif nom=='feuilles':o=np.sin(th*3.1+y*.85)>.3;M[o]=MI['feuille'];dv[o]=.05
def fondu(M,dv,x,t,nom,L): # étoffes d'Oya et de Yemoja : dépendent de l'avant et de l'arrière
    if nom=='oya': # prune dans le dos, rose devant, galon de cuivre au bord et en biais
        g=x*1.05+t*L*.62;M[:]=MI['o_rose'];o=(g%5.6)>3.4;M[o]=MI['o_prune'];o=(g%5.6)>4.7;M[o]=MI['o_cuivre'];dv[o]=-.06
        o=x<-1.2;M[o]=MI['o_prune'];dv[o]=.12;o=(x<-1.2)&((g%6.6)<.9);M[o]=MI['o_rose']
    elif nom=='yemoja': # la mer descend vers l'écume : semis blanc de plus en plus serré
        h=np.sin(x*4.1+np.floor(t*L*.95)*2.3)*.5+.5;d=np.clip((t+.05*x-.42)*1.25,0,.62);o=(h<d);M[o]=MI['y_ecume'];dv[o]=0.
        g=x*.55-t*L*.5;o=((g%4.4)<1.1)&(t<.72);dv[o]=-.2;o=(x>1.6)&(x*.085+t>1.08);M[o]=MI['y_ecume'];dv[o]=np.where(np.floor(x[o]*1.1)%2==0,-.2,.04);o=t>.95;M[o]=MI['y_ecume'];dv+=.1
def pois(p,a,b_,M,dv): # points blancs peints sur la peau
    L=np.linalg.norm(b_-a);ax=(b_-a)/L;q=p-a;s=q@ax;u=(q-np.outer(s,ax))@norme(np.cross(ax,A(0,0,1)));g=np.floor(s/2.3);o=(np.abs((s/2.3)%1-.5)<.24)&(np.abs(u-np.where(g%2==0,.75,-.75))<.5);M[o]=MI['m_nacre'];dv[o]=.12
def uni(p,m):return np.full(len(p),MI[m])
def modele(P,C):
    if C.get('serpent'):return C['serpent'](P,C)
    V=rx(rad(9))@ry(rad(P['yaw']));w=lambda v:V@v;T=ry(rad(P['twist']))@rz(-rad(P['lean']));hip=P['hip'];b=lambda *v:hip+T@A(*v)
    resp=P['respire'];parts=[];fem=C.get('fem',0);peau=C['peau'];gb,gj,gt=C.get('bras',1.),C.get('jambes',1.),C.get('torse',1.);am=C.get('ampleur',1.)
    def add(f,m,dv=0.):parts.append(Part(f,m if callable(m) else fixe(m),dv))
    if fem:gb*=.84;gj*=.88
    if C.get('tenue') in('robe','linceul'):gj*=.84
    bijou=C.get('bijou','or');fin=C.get('fin')
    # jambes
    gen=[];X0=Ctx();X0.pieds=[]
    for s,pied,inc,dv in((1,P['pied_p'],P['tp'],0),(-1,P['pied_l'],P['tl'],-.2)):
        h=hip+A(0,-.5,s*2.3);ch=pied+A(-.6,2.2,0);g,ch=ik(h,ch,9.3,9.0,A(1,0,.12*s));gen.append(g)
        Rp=rz(-rad(inc));ta=ch+Rp@A(-.9,-1.2,0);or_=ch+Rp@A(3.6,-1.5,.25*s);W=[w(x) for x in(h,g,ch,ta,or_)];mol=w(g*.62+ch*.38+A(-.75,0,0))
        def f(p,W=W,mol=mol):
            d=smin(cone(p,W[0],W[1],2.6*gj,1.75*gj)[0],cone(p,W[1],W[2],1.65*gj,1.05*gj)[0],.8);d=smin(d,cone(p,mol,W[2],1.55*gj,.9*gj)[0],1.)
            return smin(d,cone(p,W[3],W[4],1.05,.75)[0],.8)
        def m(p,W=W):
            d,h=cone(p,W[1],W[2],1.7*gj,1.1*gj);M=uni(p,C.get('peau_j',peau))
            if C.get('peau_j'):return M,np.zeros(len(p))
            M[(h>(.84 if fin else .72))&(h<(.97 if fin else .98))&(cone(p,W[3],W[4],1.05,.75)[0]>d-.1)]=MI[bijou];return M,np.zeros(len(p))
        if not C.get('sirene'):add(f,m,dv)
        X0.pieds.append((or_,Rp))
    # tenue du bas
    te=C.get('tenue','pagne');c0=hip+A(0,2.2,0)
    if te in('robe','linceul'):
        f1,f2=P['pied_p'],P['pied_l'];ec=abs(f1[0]-f2[0]);cx=(f1[0]+f2[0])/2;c1=A(hip[0]+(cx-hip[0])*.85-.3,min(f1[1],f2[1])+3.4,0);ev=.36
    else:
        ec=abs(gen[0][0]-gen[1][0]);cx=(gen[0][0]+gen[1][0])/2;c1=A(hip[0]+(cx-hip[0])*.75,hip[1]-C.get('long',3.6 if C.get('court') else 7.6 if te=='pagne' else 6.6),0);ev=.42
    axe=c1-c0;L=np.linalg.norm(axe);C0=w(c0);nt=C.get('tissu','lin');pl=C.get('plis',.13)
    def loc(p):q=(p-C0)@V;t=-q[:,1]/L;return q[:,0]-axe[0]*np.clip(t,0,1),t,q[:,2]
    def jupe(p):
        x,t,z=loc(p);tt=np.clip(t,0,1)
        if te in('robe','linceul'):a=np.interp(tt,[0,.2,1],[2.9,3.6,2.9+ec*ev]);bb=np.interp(tt,[0,.2,1],[3.4 if fem else 4.8,5.0 if fem else 5.5,4.6 if fem else 5.0])
        else:a=3.3+(1.6+ec*ev)*tt;bb=(4.2 if fem else 4.95)*(1+.18*tt)*(1.08 if gj>1.1 else 1)
        ev_=am*(1+C.get('evase',0)*tt*tt);a=a*ev_;bb=bb*ev_;k=1+.035*np.sin(np.arctan2(z,x)*13)*tt*(pl>0);bout=.13*np.abs(np.sin(np.arctan2(z,x)*5.5)) if C.get('frange') else 0;bout=bout+C.get('fuite',0)*np.clip((x+1.5)/5.5,0,1);return np.maximum((np.sqrt((x/(a*k))**2+(z/(bb*k))**2)-1)*np.minimum(a,bb),np.maximum(-t,t-1+bout)*L)*(.65 if C.get('frange') else .8)
    def jm(p):
        x,t,z=loc(p);M=uni(p,nt);th=np.arctan2(z,x);dv=pl*np.sin(th*13)*np.clip(t*1.6,0,1);hh=2.0/L
        if te=='linceul':dv=np.where(np.floor(t*L*.55+th*.5)%2==0,-.13,.04)
        if C.get('motif'):motif(C['motif'],M,dv,th,t*L)
        if C.get('fondu'):fondu(M,dv,x,t,C['fondu'],L)
        o=(t<hh*.85)|((t>1-hh*.5-C.get('fuite',0)*np.clip((x+1.5)/5.5,0,1))&(not C.get('frange'))&(C.get('fondu')!='yemoja'));M[o]=MI[C.get('ceinture',bijou)];dv[o]=0;
        if C.get('fondu')=='oya':o2=o&(t>.4);M[o2]=MI['o_cuivre'];dv[o2]=-.06
        return M,dv
    if not C.get('sirene'):add(jupe,jm)
    pc=C.get('pan',('turq','or'))
    if pc:
        zz=-1. if te!='pagne' else 0
        lg=min(10.6,L+.6);pa=[w(c0+A(3.6 if fem else 3.9,-1,0)),w(c0+A(4.4+axe[0]*.5+ec*.2+P['pan'],-lg*.57,0)),w(c0+A(4.4+axe[0]*lg/max(L,lg)+ec*.33+P['pan']*1.7,-lg,0))]
        def pm(p):
            h1=cone(p,pa[0],pa[2],1,1)[1];M=uni(p,pc[0]);M[(h1>.86)|((h1>.42)&(h1<.55))]=MI[pc[1]];return M,np.zeros(len(p))
        add(lambda p:np.minimum(cone(p,pa[0],pa[1],1.0,1.2)[0],cone(p,pa[1],pa[2],1.2,1.35)[0]),pm)
    # buste
    Rb=V@T;tail,chest=w(b(0,2.2,0)),w(b(.2,9.4+resp,0));ab=w(b(1.2,4.5,0))
    pe=[w(b(2.4 if fem else 2.0,8.9+resp if fem else 9.9+resp,s*2.0)) for s in(1,-1)];rp=A(1.9,1.75,1.75)*am if fem else A(1.6,1.6,2.1)*gt
    rc=A(2.9,4.0,4.3)*A(am,1,am) if fem else A(3.4,4.3,5.5)*gt;rt=A(2.3,3.6,2.9)*A(am,1,am) if fem else A(2.7,3.6,3.5)*gt
    def torse(p):
        d=smin(ell(p,chest,Rb,rc),ell(p,tail,Rb,rt),2.4)
        if not fem:d=smin(d,ell(p,ab,Rb,A(1.9,3.4,2.4)*gt),1.)
        for q in pe:d=smin(d,ell(p,q,Rb,rp),.5)
        return d
    hb=C.get('haut')
    def tm(p):
        q=(p-tail)@Rb;M=uni(p,peau);dv=np.zeros(len(p))
        if hb:
            s_=q[:,1]<(C.get('haut_max',8.6) if te!='linceul' else 20)
            if C.get('bandeau'):s_=(q[:,1]>C['bandeau'][0]+.25*q[:,0])&(q[:,1]<C['bandeau'][1]);dv=np.where((np.abs(q[:,2])<.42)&(q[:,0]>0)&(q[:,1]<C['bandeau'][0]),-.14,0.)
            if C.get('toge'):s_=(q[:,1]<5.7-.95*q[:,2])|((q[:,1]<8.4) if fem else False)
            M[s_]=MI[hb]
            if C.get('sous'):o=s_&(q[:,1]<C['sous'][1]);M[o]=MI[C['sous'][0]]
            if C.get('motif'):M2,d2=M.copy(),dv.copy();motif(C['motif'],M2,d2,np.arctan2(q[:,2],q[:,0]),q[:,1]+1);M[s_]=M2[s_];dv[s_]=d2[s_]
            if te=='linceul':dv[s_]=np.where(np.floor(q[s_,1]*.55+q[s_,2]*.12)%2==0,-.13,.04)
        elif C.get('muscles'): # pectoraux, abdominaux, flancs : creux d'ombre, bosses de lumière
            x_,y_,z_=q[:,0],q[:,1],np.abs(q[:,2]);g_=C.get('torse',1.);av=x_>-.6;dv=np.zeros(len(p))
            dv[av&(np.abs(y_-(5.9-.12*z_))<.5)&(z_<4.4*g_)]=-.3          # sous les pectoraux
            dv[av&(z_<.45)&(y_>-1)&(y_<9.6)]=-.2                         # sillon central
            dv[av&(z_<2.5)&(z_>.45)&(y_<5.4)&(np.abs(((y_+.7)%2.05)-1.02)>.72)]=-.17 # abdominaux
            dv[av&(np.abs(z_-2.8)<.4)&(y_<5.4)]=-.2                      # flanc
            dv[av&(y_>6.6)&(y_<8.6)&(z_>1.)&(z_<3.6)]=.1
        else:dv=np.where((np.abs(q[:,2])<.42)&(q[:,0]>0)&(q[:,1]<7.5),-.14,0.)
        if C.get('ventre'):
            v=(q[:,0]>.6)&(np.abs(q[:,2])<3.0);M[v]=MI[C['ventre']];dv[v]=np.where(np.floor(q[v,1]*.7)%2==0,-.12,.04)
        return M,dv
    add(torse,tm)
    if C.get('toge'): # drap jeté sur l'épaule du fond
        zf=.82 if fem else 1.;S=[(b(3.2,3.2,4.2*zf),b(2.5,12.2+resp,-4.6*zf),.95,1.25),(b(-2.8,3.6,4.*zf),b(-2.4,12.4+resp,-4.6*zf),.9,1.25),(b(0,12.3+resp,-5.3*zf),b(0,12.31+resp,-5.3*zf),2.3*zf,2.3*zf),(b(-2.6,12+resp,-4.8*zf),b(-5.2-abs(P['pan']),0,-5.*zf),1.3,1.7)];S=[(w(a_),w(b_),r1,r2) for a_,b_,r1,r2 in S]
        tb=C['toge'];add(lambda p:np.min([cone(p,*q)[0] for q in S],0),lambda p:(np.where((np.minimum(cone(p,*S[0])[0],cone(p,*S[1])[0])<.3),MI[tb],MI[nt]),np.full(len(p),.05)))
    ep_z=(5.0 if fem else 6.1)*(1+(gt-1)*.8);cc=w(b(.55,12.7+resp,0));Rc=Rb@rz(-rad(22));kc=(.84 if fem else 1)*(1+(gt-1)*.7);kc*=C.get('col',1.);co_=C.get('collier',('or','turq','or','lapis'))
    def cm(p):
        q=(p-cc)@Rc;r=np.sqrt((q[:,0]/4.5)**2+(q[:,2]/5.5)**2)/kc;M=uni(p,co_[0]);M[r<.9]=MI[co_[1]];M[r<.72]=MI[co_[2]];M[r<.6]=MI[co_[3]];return M,np.full(len(p),.04)
    if co_:add(lambda p:np.maximum(ell(p,cc-Rc@A(0,1.3,0),Rc,A(4.5,2.7,5.5)*A(kc,1,kc)),-(((p-cc)@Rc)[:,1]+1.6)),cm)
    # bras
    axl=norme(P['lance']);epl=b(.1,11.0+resp,-ep_z);mal=ik(epl,P['main_l'],6.3,6.0,A(-.4,-1,-.5))[1];mains=[]
    mpp=P['main_p']*(1-P['prise'])+(mal-axl*P['ecart'])*P['prise']
    for s,mn,dv in((1,mpp,.0),(-1,P['main_l'],-.06)):
        ep=b(.1,11.0+resp,s*ep_z);co,ma=ik(ep,mn,6.3,6.0,A(-.8,-.55,.55*s) if s>0 else A(-.4,-1,.5*s));mains.append(ma);W=[w(x) for x in(ep,co,ma)];mi=w(ep*.55+co*.45)
        def f(p,W=W,mi=mi):
            d=smin(cone(p,W[0],W[1],2.15*gb,1.35*gb)[0],cone(p,W[1],W[2],1.45*gb,.95*gb)[0],.6);d=smin(d,cone(p,mi,mi+.01,1.75*gb,1.75*gb)[0],.6);return smin(d,cone(p,W[2],W[2]+.01,1.35*gb,1.35*gb)[0],.35)
        def m(p,W=W):
            d1,h1=cone(p,W[0],W[1],2.15*gb,1.35*gb);d2,h2=cone(p,W[1],W[2],1.45*gb,.95*gb);M=uni(p,peau);a=d1<d2;M[a&(h1>.52)&(h1<(.68 if fin else .74))]=MI[bijou];o_=~a&(h2>(.66 if fin else .52))&(h2<.86);dv_=np.zeros(len(p))
            if C.get('pois'):M1,M2=M.copy(),M.copy();pois(p,W[0],W[1],M1,dv_);pois(p,W[1],W[2],M2,dv_);M=np.where(a,M1,M2)
            M[o_]=MI[bijou];return M,dv_
        add(f,m,dv)
    X=X0;X.P,X.C,X.V,X.w,X.b,X.T,X.add=P,C,V,w,b,T,add;X.mains=mains;X.ma=mains[1];X.axl=axl;X.pointe=X.ma;X.mid=X.ma;X.mpp=mpp;X.hip=hip;X.resp=resp;X.Rb=Rb
    Rh=V@ry(rad(P['twist']*.4+P['ty']))@rz(-rad(P['nod']));tc=b(1.0+C.get('cou_x',0),18.6+resp+C.get('cou_h',0),0);X.C0=w(tc);X.Rh=Rh;X.h=lambda *v:X.C0+Rh@A(*v);X.cou=w(b(.3,12.8+resp,0));X.oeil=X.h(2.35,.75,3.25)
    if C.get('objet'):C['objet'](X)
    if C.get('objet2'):C['objet2'](X)
    if C.get('ailes') and (P['aile']>.12 or not C.get('ailes_magie')):ailes(X,C['ailes'])
    if C.get('dos'):C['dos'](X)
    # tête
    C['tete'](X)
    X.pointe,X.mid,X.main,X.mainp,X.centre,X.sol=w(X.pointe),w(X.mid),w(mains[1]),w(mains[0]),w(b(0,9,0)),w(A(hip[0],0,0));X.bouche=getattr(X,'bouche',X.h(5,-1,0));return parts,X
# ---------------- objets (main avant)
def _axes(X):
    u=X.axl;f=A(u[1],-u[0],0);return u,norme(f)
def _baton(X,a,b_,bois='bois',r=.5,bouts=(.05,.93)):
    A_,B_=X.w(X.ma+X.axl*a),X.w(X.ma+X.axl*b_)
    def m(p):h=cone(p,A_,B_,1,1)[1];return np.where((h<bouts[0])|(h>bouts[1]),MI['or'],MI[bois]),np.full(len(p),.14)
    X.add(lambda p:cone(p,A_,B_,r,r)[0],m)
def lance(X):
    c=X.P['lc'];u=X.axl;_baton(X,-(21.5-c),19+c);fb,fm,fp,bo=[X.w(X.ma+u*(q+c)) for q in(19.5,22,28.5,19)];R=np.stack([norme(np.cross(X.w(u),A(0,0,1))),X.w(u),norme(np.cross(np.cross(X.w(u),A(0,0,1)),X.w(u)))],1)
    X.add(lambda p:np.minimum(np.minimum(cone(p,fb,fm,.75,1.75)[0],cone(p,fm,fp,1.75,.15)[0]),ell(p,bo,R,A(1.7,.7,1.))),lambda p:(uni(p,'or'),np.where(((p-fm)@R)[:,0]>0,.2,-.02)));X.pointe=X.ma+u*(28+c);X.mid=X.ma+u*(19+c)
def was(X): # sceptre à tête de bête
    c=X.P['lc'];u,f=_axes(X);_baton(X,-(21.5-c),17+c,'ebene');q=lambda a,g:X.w(X.ma+u*(a+c)+f*g)
    S=[(q(17,0),q(19.4,.2),1.0,1.35),(q(19.4,.2),q(18.2,3.6),1.2,.55),(q(19.6,-.3),q(22.8,-1.2),.7,.35)]
    X.add(lambda p:np.min([cone(p,*s)[0] for s in S],0),'or',.08);X.pointe=X.ma+u*(23+c);X.mid=X.ma+u*(9+c)
def heka(X): # crosse
    c=X.P['lc'];u,f=_axes(X);A_,B_=X.w(X.ma-u*(21.5-c)),X.w(X.ma+u*(17+c));q=lambda a,g:X.w(X.ma+u*(a+c)+f*g)
    Q=[q(17,0),q(20.2,.3),q(22,2.2),q(21.2,4.6),q(18.8,5.2)]
    def m(p):h=cone(p,A_,B_,1,1)[1];return np.where((np.floor(h*11)%2==0)&(h<.99),MI['lapis'],MI['or']),np.full(len(p),.1)
    X.add(lambda p:np.minimum(cone(p,A_,B_,.6,.6)[0],np.min([cone(p,Q[i],Q[i+1],.78,.78)[0] for i in range(4)],0)),m);X.pointe=X.ma+u*(22+c);X.mid=X.ma+u*(8+c)
def khopesh(X):
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);h0,h1=q(-2.4,0),q(5.2,0);Q=[q(5.2,0),q(8,1.9),q(12,2.9),q(16,1.8),q(19,-.6)]
    X.add(lambda p:cone(p,h0,h1,.7,.6)[0],lambda p:(np.where(cone(p,h0,h1,1,1)[1]>.72,MI['or'],MI['noir']),np.full(len(p),.1)))
    X.add(lambda p:np.min([cone(p,Q[i],Q[i+1],[.75,1.25,1.4,1.1,.2][i],[.75,1.25,1.4,1.1,.2][i+1])[0] for i in range(4)],0),'acier',.1);X.pointe=X.ma+u*19;X.mid=X.ma+u*3
def ankh(X):
    u,f=_axes(X);q=lambda a,g:X.w(X.ma+u*a+f*g);Q=[q(2.6,0),q(4.4,1.4),q(6.4,1.2),q(7.2,0),q(6.4,-1.2),q(4.4,-1.4),q(2.6,0)]
    S=[(q(-2.4,0),q(2.6,0),.55,.55),(q(1.9,-2),q(1.9,2),.6,.6)]+[(Q[i],Q[i+1],.55,.55) for i in range(6)]
    X.add(lambda p:np.min([cone(p,*s)[0] for s in S],0),'or',.12);X.pointe=X.ma+u*5;X.mid=X.ma
def fleau(X): # fléau royal, main du spectateur : manche et trois cordes de perles
    m=X.mains[0];u,v=norme(X.P['fl']),norme(X.P['fm']);a,b_=X.w(m-u*2.),X.w(m+u*6.5);e=m+u*6.5
    X.add(lambda p:cone(p,a,b_,.6,.6)[0],lambda p:(np.where(np.floor(cone(p,a,b_,1,1)[1]*5)%2==0,MI['or'],MI['lapis']),np.full(len(p),.12)))
    S=[(X.w(e),X.w(e+v*7.5+A(-v[1],v[0],0)*k*2.+A(0,0,k*1.6))) for k in(-1,0,1)]
    X.add(lambda p:np.min([cone(p,*s,.45,.75)[0] for s in S],0),lambda p:(np.where(np.floor(cone(p,*S[1],1,1)[1]*5)%2==0,MI['or'],MI['rouge']),np.full(len(p),.1)));X.bout2=e+v*7.5;X.mil2=m+u*3
# ---------------- ailes
def ailes(X,cl):
    P,T,b,w,V=X.P,X.T,X.b,X.w,X.V;k=P['aile'];g=1.;plat=X.C.get('ailes_plat')
    for s in(1,-1):
        E0=b(-2.9,11.5+X.resp,s*2.6);poi=E0+T@((1-k)*A(-2.4,1.4,s*2.6)+k*(A(-1.2,2.6+P['batt']*1.6,s*13.5) if plat else A(-1.5,8.5+P['batt']*3,s*11.5)));F=[]
        for i in range(12):
            u=i/11;dep=E0*u+poi*(1-u);ferm=A(-.22-.12*u,-1,s*(.10-.1*u));a=rad((14-112*u if plat else 62-158*u)+P['batt']*16*(1-u));ouv=A(-.12,np.sin(a),s*np.cos(a))
            F.append((w(dep),V@norme(T@norme((1-k)*norme(ferm)+k*ouv)),((1-k)*(23-7*u)+k*((17-5*u) if plat else 20.5-8.5*u**1.3))*g))
        pw,pe_=w(poi),w(E0)
        def f(p,F=F,pw=pw,pe_=pe_):
            d=cone(p,pe_,pw,1.5,1.7)[0]
            for a,di,l in F:d=np.minimum(d,cone(p,a,a+di*l,1.45,1.05)[0])
            return d
        def m(p,F=F,pw=pw,pe_=pe_):
            D=np.stack([cone(p,a,a+di*l,1.45,1.05)[0] for a,di,l in F]);j=D.argmin(0);t=np.stack([((p-a)@di) for a,di,l in F])[j,np.arange(len(p))];u=t/np.array([x[2] for x in F])[j]
            M=uni(p,cl[0]);M[u<.6]=MI[cl[1]];M[u<.4]=MI[cl[2]];M[u>.88]=MI[cl[3]];M[u<.31]=MI[cl[0]];M[cone(p,pe_,pw,1.5,1.7)[0]<.1]=MI[cl[0]];return M,np.where(j%2==0,.07,-.07)
        X.add(f,m,-.04 if s>0 else -.1)
# ---------------- têtes
def q_(X,p):return (p-X.C0)@X.Rh
def faucon(X):
    h,Rh=X.h,X.Rh
    def hm(p):
        x,y,z=q_(X,p).T;az=np.abs(z);M=uni(p,'lapis');dv=np.zeros(len(p));fa=(x>-.9)&(y<1.9)&(y>-3.0);M[fa]=MI['lin'];dv[fa]=.12
        M[(x>.1)&(x<1.85)&(y<-.2)&(y>-3.4)&(az>1.2)]=MI['nuit'];return M,dv
    X.add(lambda p:smin(ell(p,h(0,0,0),Rh,A(4.5,4.1,3.9)),cone(p,h(-.9,-1.5,0),X.cou,3.3,3.5)[0],1.6),hm);B=[h(3.3,-.1,0),h(5.6,-.9,0),h(5.9,-3.3,0)]
    X.add(lambda p:smin(cone(p,B[0],B[1],1.7,1.2)[0],cone(p,B[1],B[2],1.1,.3)[0],.5),lambda p:(np.where(q_(X,p)[:,1]<-2.5,MI['noir'],MI['bec']),np.full(len(p),-.1)))
    ca,cb=h(-.7,2.5,0),h(-1.2,5.9,0);ax=norme(cb-ca);X.add(lambda p:np.maximum(cone(p,ca,cb+ax*2,3.8,4.8)[0],(p-cb)@ax),lambda p:(np.where((p-ca)@ax<.95,MI['or'],MI['rouge']),np.zeros(len(p))))
    pk=[h(-4.6,4.5,0),h(-5.7,10.6,0)];X.add(lambda p:cone(p,*pk,1.25,.75)[0],'rouge');bl=[h(-1.0,5,0),h(-1.6,9.2,0),h(-1.8,11.2,0)]
    X.add(lambda p:smin(cone(p,bl[0],bl[1],3.0,1.7)[0],cone(p,bl[2],bl[2]+.01,1.55,1.5)[0],.7),'lin',.03);ur=[h(3.4,3,0),h(4.3,5.6,0)];X.add(lambda p:cone(p,*ur,.75,.85)[0],'or',.12)
def nemes(X,a,b_,lg=8.,av=3.7):
    h,Rh=X.h,X.Rh;S=[(h(-.6,-1.5,s*av),X.w(X.b(1.6,18.6-lg,s*(av+.1))),1.5,1.35) for s in(1,-1)]
    def m(p):y=q_(X,p)[:,1];return np.where(np.floor(y*.62+.3)%2==0,MI[a],MI[b_]),np.zeros(len(p))
    X.add(lambda p:np.minimum(np.maximum(ell(p,h(-1.5,.2,0),Rh,A(4.3,4.6,4.5)),(q_(X,p)[:,0]-.4)),np.min([cone(p,*s)[0] for s in S],0)),m)
def chacal(X):
    h,Rh=X.h,X.Rh;K=X.C['peau'];X.add(lambda p:smin(smin(ell(p,h(.2,0,0),Rh,A(4.0,3.7,3.3)),cone(p,h(2.4,-.5,0),h(8.4,-1.9,0),2.2,1.05)[0],1.),cone(p,h(-.6,-1.5,0),X.cou,3.0,3.3)[0],1.4),K,.03)
    n=h(9.2,-1.5,0);X.add(lambda p:cone(p,n,n+.01,.85,.85)[0],'noir')
    for s in(1,-1):
        o=[h(-.8,2.6,s*2.),h(-1.7,10.6,s*2.8)];oi=[h(-.1,4,s*2.4),h(-1.1,8.2,s*3.1)];X.add(lambda p,o=o:cone(p,*o,1.75,.3)[0],K,.05 if s>0 else -.12)
        if s>0:X.add(lambda p,o=oi:cone(p,*o,1.15,.35)[0],'or',-.05)
    nemes(X,'lapis','or');X.oeil=h(2.5,.9,2.9);X.bouche=h(8,-2,0)
def seth(X):
    h,Rh=X.h,X.Rh;K=X.C['peau'];S=[h(2.4,.1,0),h(6.2,-.7,0),h(8.9,-2.5,0)]
    X.add(lambda p:smin(smin(ell(p,h(.2,0,0),Rh,A(4.0,3.8,3.3)),smin(cone(p,S[0],S[1],2.2,1.5)[0],cone(p,S[1],S[2],1.5,1.2)[0],.5),1.),cone(p,h(-.6,-1.5,0),X.cou,3.0,3.3)[0],1.4),lambda p:(np.where(q_(X,p)[:,0]>9.2,MI['noir'],MI[K]),np.zeros(len(p))))
    for s in(1,-1):
        o=[h(-1.0,2.8,s*1.9),h(-2.2,11.2,s*2.7)];ax=norme(o[1]-o[0]);X.add(lambda p,o=o,ax=ax:np.maximum(cone(p,o[0],o[1]+ax,.85,1.6)[0],(p-o[1])@ax),lambda p,o=o:(np.where(cone(p,*o,1,1)[1]>.78,MI['noir'],MI[K]),np.zeros(len(p))),.05 if s>0 else -.14)
    nemes(X,'noir','or');X.oeil=h(2.5,.9,2.9);X.bouche=h(8.5,-3,0)
def lionne(X):
    h,Rh=X.h,X.Rh
    def m(p):x,y,z=q_(X,p).T;M=uni(p,'fauve');M[(x>2.9)&(y<-1.5)]=MI['lin'];return M,np.full(len(p),.03)
    X.add(lambda p:smin(smin(ell(p,h(.2,0,0),Rh,A(4.2,3.9,3.7)),cone(p,h(2.6,-1.2,0),h(5.2,-1.6,0),2.2,1.6)[0],.8),cone(p,h(-.6,-1.5,0),X.cou,3.0,3.2)[0],1.4),m)
    n=h(6.5,-.8,0);X.add(lambda p:cone(p,n,n+.01,.8,.8)[0],'noir')
    for s in(1,-1):o=h(-.2,3.7,s*2.9);X.add(lambda p,o=o:cone(p,o,o+.01,1.5,1.5)[0],'fauve',.04 if s>0 else -.1)
    nemes(X,'lapis','or',9.);d=h(-1.2,8.6,0);X.add(lambda p:ell(p,d,Rh,A(4.0,4.0,1.5)),lambda p:(np.where(np.hypot(*(q_(X,p)-A(-1.2,8.6,0)).T[:2])>3.1,MI['or'],MI['rouge']),np.full(len(p),.12)))
    ur=[h(2.9,3.6,0),h(3.8,6.2,0)];X.add(lambda p:cone(p,*ur,.7,.8)[0],'or',.12);X.oeil=h(2.7,.7,3.0);X.bouche=h(6.5,-2.2,0)
def croco(X):
    h,Rh=X.h,X.Rh;g=rad(X.P['gueule']);mo=lambda x,y,z=0:h(1+(x-1)*np.cos(g*.45)-(y+1)*np.sin(g*.45),-1+(x-1)*np.sin(g*.45)+(y+1)*np.cos(g*.45),z);mi=lambda x,y,z=0:h(1+(x-1)*np.cos(g*.55)+(y+1)*np.sin(g*.55),-1-(x-1)*np.sin(g*.55)+(y+1)*np.cos(g*.55),z)
    U=[mo(1.8,0),mo(11.2,-.3),mo(11.0,.6)];D=[mi(.8,-2.2),mi(10.2,-2.4)]
    X.add(lambda p:smin(cone(p,h(-.4,-1.8,0),X.cou,3.3,4.0)[0],cone(p,D[0],D[1],1.75,.8)[0],.6),lambda p:(np.where(q_(X,p)[:,0]>-.4,MI['ventre'],MI['croco']),np.zeros(len(p))),-.04)
    X.add(lambda p:smin(smin(ell(p,h(-.4,.1,0),Rh,A(4.0,3.2,3.5)),cone(p,U[0],U[1],2.3,1.25)[0],.8),cone(p,U[2],U[2]+.01,1.0,1.0)[0],.5),'croco',.04)
    de=[mo(x,-1.9+.05*x,s*1.0) for x in(4.6,7.0,9.4) for s in(1,)];X.add(lambda p:np.min([cone(p,o,o-X.Rh@A(0,1.0,0),.62,.2)[0] for o in de],0),'lin',.25)
    if g>.2:
        go=[mo(2.5,-1.2),mi(3.5,-1.6)];X.add(lambda p:cone(p,*go,1.2,1.1)[0],'rouge',-.1)
    for s in(1,-1):e=h(1.3,2.5,s*1.9);X.add(lambda p,e=e:cone(p,e,e+.01,1.35,1.35)[0],'croco',.08 if s>0 else -.1)
    c=[h(-1.6,3.0,0),h(-1.7,4.4,0)];X.add(lambda p:cone(p,*c,2.5,2.6)[0],'or')
    for s,x in((1,-.6),(-1,-2.8)):
        P_=[h(x,4.5,0),h(x+.3*s,11.8,0)];X.add(lambda p,P_=P_:cone(p,*P_,1.15,1.35)[0],lambda p,P_=P_:(np.where(cone(p,*P_,1,1)[1]>.8,MI['turq'],MI['lapis']),np.zeros(len(p))),.05)
    d=h(-1.7,6.0,1.2);X.add(lambda p:cone(p,d,d+.01,1.7,1.7)[0],'rouge',.1);X.oeil=h(1.7,2.6,3.0);X.bouche=h(9,-2,0)
def cou(X): # seul le cou est sculpté : la tête est dessinée à la main (profils.py)
    # le cou part sous l'oreille et s'élargit jusqu'aux épaules (trapèzes), d'un seul tenant avec le buste
    K=X.C['peau'];fem=X.C.get('fem');r=1.25 if fem else 1.75;a=X.h(.5,-1.6,0);y=11.4+X.resp;c=X.w(X.b(.2,y+.4,0))
    E=[X.w(X.b(-.1,y-(.6 if fem else .2),s*(2.6 if fem else 4.4)*min(1.,X.C.get('torse',1.)))) for s in(1,-1)];m=a*.45+c*.55
    X.add(lambda p:smin(cone(p,a,c,r,r*1.3)[0],np.min([cone(p,m,e,r*.8,1.2)[0] for e in E],0),1.6),K,0.)
def humain(X,perruque=True):
    h,Rh=X.h,X.Rh;K=X.C['peau'];X.add(lambda p:smin(smin(ell(p,h(0,.3,0),Rh,A(3.7,4.0,3.4)),ell(p,h(1.0,-1.9,0),Rh,A(2.7,2.3,2.5)),.8),smin(cone(p,h(-.4,-2.5,0),X.cou,1.7,1.9)[0],cone(p,h(3.3,-.2,0),h(4.25,-.9,0),.6,.55)[0],.3),.4),lambda p:(uni(p,K),np.full(len(p),.08)))
    X.oeil=h(2.3,.1,2.6);X.bouche=h(4,-2,0)
def isis_t(X):
    humain(X);h,Rh=X.h,X.Rh;S=[(h(-2.4,0,s*2.2),X.w(X.b(-2.2,8.4,s*3.2)),2.2,1.6) for s in(1,-1)]+[(h(-.6,-1,s*3.5),X.w(X.b(1.4,9.6,s*3.5)),1.35,1.2) for s in(1,-1)]
    def m(p):x,y,z=q_(X,p).T;M=uni(p,'nuit');M[(y>1.9)&(y<3.1)]=MI['or'];M[((p@np.ones(3))*0+y<-8.2)]=MI['or'];return M,np.where(np.floor(z*1.1+x*.5)%2==0,-.06,.05)
    X.add(lambda p:np.minimum(np.maximum(ell(p,h(-.6,.8,0),Rh,A(4.5,4.4,4.2)),np.minimum(q_(X,p)[:,0]-.9,4)*1. -np.clip((q_(X,p)[:,1]-2.0)*4,0,5)),np.min([cone(p,*s)[0] for s in S],0)),m)
    B=[((-.6,5.9,0),(2.7,.9,1.9)),((-2.4,8.8,0),(.95,3.4,1.9)),((1.0,7.4,0),(1.0,.9,1.9))];X.add(lambda p:np.min([boite(p,h(*c),Rh,d) for c,d in B],0),'or',.06)
def osiris_t(X):
    humain(X);h,Rh=X.h,X.Rh;ca,cb=h(-.6,2.3,0),h(-.8,3.6,0);X.add(lambda p:cone(p,ca,cb,3.75,3.6)[0],lambda p:(np.where(q_(X,p)[:,1]<3.1,MI['or'],MI['lin']),np.zeros(len(p))))
    bl=[h(-.8,4.4,0),h(-1.5,9.6,0),h(-1.7,11.8,0)];X.add(lambda p:smin(cone(p,bl[0],bl[1],3.3,1.8)[0],cone(p,bl[2],bl[2]+.01,1.4,1.4)[0],.7),'lin',.03)
    for x0,x1,dv in((3.0,2.5,.05),(-4.8,-5.0,-.08)):
        F=[h(x0,3.6,0),h(x1,9.4,0),h(x1+(.8 if x1>0 else -.8),10.8,0)];X.add(lambda p,F=F:np.minimum(cone(p,F[0],F[1],1.0,1.45)[0],cone(p,F[1],F[2],1.45,.8)[0]),lambda p,F=F:(np.where(cone(p,F[0],F[1],1,1)[1]<.18,MI['or'],MI['turq']),np.zeros(len(p))),dv)
    be=[h(2.6,-3.9,0),h(3.6,-7.6,0)];X.add(lambda p:cone(p,*be,.75,.7)[0],'lapis')
# ---------------- dos
def queue_croco(X):
    s=X.P['queue'];Q=[X.w(X.hip+A(*v)) for v in((-1.8,.5,0),(-6.5,-6,-.6+s*.4),(-11.5,-12.5,-.6+s),(-17,-15.6+abs(s)*.4,s*2),(-21,-14.6+abs(s),s*3.2))];r=[3.4,2.9,2.1,1.2,.35]
    X.add(lambda p:np.min([cone(p,Q[i],Q[i+1],r[i],r[i+1])[0] for i in range(4)],0),lambda p:(uni(p,'croco'),np.where(np.floor((p[:,0]+p[:,1]*.4)*.55)%2==0,-.12,.05)),-.05)
def queue_lionne(X):
    s=X.P['queue'];Q=[X.w(X.hip+A(*v)) for v in((-2.6,.5,0),(-6,-4.5,0),(-9.5,-5.5,s),(-12.2,-2,s*1.4),(-12.6,1.8,s*1.6))]
    X.add(lambda p:np.min([cone(p,Q[i],Q[i+1],.85,.75)[0] for i in range(4)],0),'fauve');t=Q[4];X.add(lambda p:cone(p,Q[3]*.2+t*.8,t+(t-Q[3])*.35,1.35,.6)[0],'nuit',.05)
def cape(X):
    s=X.P['queue'];Q=[X.w(X.b(-3.2,12,z)) for z in(-4,-1.3,1.3,4)];E=[X.w(X.hip+A(-6.2-abs(X.P['pan'])-l,-9.5+l,z*1.15+s)) for z,l in((-4,.8),(-1.3,0),(1.3,1.6),(4,.3))]
    X.add(lambda p:np.min([cone(p,Q[i],E[i],1.35,1.6)[0] for i in range(4)],0),'rouge',-.1)
