"""Èṣù, orisha des carrefours et messager : découpage et gestes. Le dessin pliait son coude à l'envers : l'avant-bras est retourné,
son bâton est planté devant lui et reste droit quand il marche. Écrit esu_planche.png."""
from marionnette import *
from scipy.interpolate import CubicSpline
CX=226;MPx=317
m=Marionnette('atelier/esu_dieu.png',(0,0),654,42,(280,680),dict(EP=(242,212),CP=(CX,300),MP=(MPx,300),EL=(300,212),CL=(326,320),ML=(352,400),cou=(276,168),taille=(280,342),pP=(262,440),pL=(290,440)),(362,85),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,BOIS,ROUGE,SANG,NOIRE=(96,50,32),(52,28,24),(92,54,34),(196,18,22),(112,10,20),(26,26,30)
def eclaire(a):
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>38)&(r>v*1.35)&(r<v*2.9)&(v>=b)&(r<150);o=a.copy()
    for c in range(3):o[...,c]=np.where(z,a[...,c]*(1.14,1.12,1.08)[c],a[...,c])
    return o
m.src=eclaire(m.src);S0=m.src
def bouge(o,M):return cv2.warpAffine(o,np.float32(M),(m.W,m.H),flags=cv2.INTER_NEAREST)
MIR=[[-1,0,2*CX],[0,1,0]]
tete=P((200,20),(330,20),(342,124),(328,164),(302,162),(298,182),(262,182),(246,166),(220,162),(200,96));p['tete']=m.morceau(tete)
p['tete'][((X_-310.5)/7)**2+((Y_-107)/5.)**2<1]=(240,232,222,1);p['tete'][((X_-314.5)/3.)**2+((Y_-107)/5.)**2<1]=(18,12,14,1)
bras=P((206,286),(208,205),(222,188),(244,184),(262,192),(273,214),(273,230),(258,248),(252,272),(243,300),(236,318),(212,318),(206,300))
p['brasP']=m.sous(m.morceau(bras&(Y_<296)),m.os((240,214),(CX,300),36,PEAU,OMBRE))
aa=P((156,290),(182,288),(200,278),(224,282),(242,300),(238,316),(222,326),(156,326));poing=P((108,276),(134,276),(142,270),(154,276),(160,292),(160,326),(108,326))
p['avP']=bouge(m.sous(m.morceau(aa|poing),m.os((226,300),(190,302),32,PEAU,OMBRE)),MIR);p['mainP']=bouge(m.morceau(poing),MIR)
baton=P((90,76),(142,76),(142,140),(146,270),(160,330),(150,600),(147,600),(147,690),(120,690),(108,270),(100,130))&~poing;baton&=~((X_>140)&(Y_>272)&(Y_<322))
p['armeP']=bouge(m.sous(m.morceau(baton),m.os((131,262),(134,334),13,BOIS)),[[1.6,0,MPx-132.5*1.6],[0,1,0]]) # un peu plus épais, sinon il se casse une fois réduit
aL=P((318,310),(330,316),(350,372),(374,404),(376,440),(340,446),(334,424),(334,392),(318,368));p['avL']=m.sous(m.morceau(aL),m.os((322,316),(334,372),26,PEAU,OMBRE));p['brasL']=m.os((300,214),(323,318),30,PEAU,OMBRE)
buste=P((236,176),(252,168),(300,168),(304,186),(322,204),(330,250),(328,345),(232,345),(230,322),(240,300),(250,272),(258,248),(273,230),(273,214),(262,190),(240,186))
p['buste']=m.morceau(buste&~bras&~aL);B=p['buste'];m.peint(B,P((246,170),(262,164),(300,164),(298,196),(262,190)),OMBRE);m.peint(B,P((226,190),(262,184),(280,240),(262,262),(236,262),(222,220)),SANG);m.peint(B,P((228,250),(262,250),(262,345),(236,345)),NOIRE)
robe=P((232,334),(324,336),(326,372),(340,446),(208,446),(214,410),(230,366))&~aL;p['robe']=m.morceau(robe)
# les jambes en trois morceaux : cuisse, mollet, pied
def jambe(cu,mo,pi,H,G,A,l1,l2,c1,c2):
    return m.sous(m.morceau(cu),m.os(H,G,l1,c1)),m.sous(m.morceau(mo),m.os(G,A,l2,c2)),m.morceau(pi),H,G,A
JP=jambe(P((226,436),(266,436),(283,522),(252,556),(200,520),(212,498),(226,480)),P((198,514),(254,552),(212,612),(196,626),(192,648),(152,648),(150,632),(172,600),(168,582)),P((150,634),(190,634),(206,652),(236,664),(236,690),(147,690),(147,638)),(258,446),(226,536),(172,642),50,24,NOIRE,OMBRE)
JL=jambe(P((262,436),(338,436),(356,498),(354,542),(284,554),(281,522)),P((280,546),(352,536),(354,608),(350,648),(318,648),(318,622),(306,618)),P((318,634),(352,634),(376,646),(420,652),(420,690),(316,690)),(300,446),(320,540),(336,642),50,24,NOIRE,OMBRE)
def plie(J,H,A,an):
    """la jambe va de la hanche H à la cheville A, le genou vers l'avant"""
    cu,mo,pi,H0,G0,A0=J;l1=math.dist(H0,G0);l2=math.dist(G0,A0);dx,dy=A[0]-H[0],A[1]-H[1];d=min(math.hypot(dx,dy),l1+l2-.5);t=math.atan2(dy,dx);k=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))
    G=(H[0]+l1*math.cos(t-k),H[1]+l1*math.sin(t-k));A=(H[0]+d*math.cos(t),H[1]+d*math.sin(t));o=np.zeros((m.H,m.W,4),np.float32)
    ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    for q,M in((pi,R(an,A0,A[0]-A0[0],A[1]-A0[1])),(mo,R(ang(G,A)-ang(G0,A0),G0,G[0]-G0[0],G[1]-G0[1])),(cu,R(ang(H,G)-ang(H0,G0),H0,H[0]-H0[0],H[1]-H0[1]))):
        w=cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR);o=w+o*(1-w[...,3:])
    return o
p['piedP']=plie(JP,JP[3],JP[5],0);p['piedL']=plie(JL,JL[3],JL[5],0)
def debout(e,x=0,y=0):
    """jambes de repos (e=0 : pieds rapprochés, à plat) qui s'écartent jusqu'au pas du dessin (e=1)"""
    def j(J,cx,ax):h,a0=J[3],J[5];return plie(J,(cx+(h[0]-cx)*e,h[1]-13+17*e),(ax+(a0[0]-ax)*e,642),0)
    return dict(piedP=j(JP,266,238),piedL=j(JL,290,282))
PAS=np.array([(0,72,-3,-14),(1,50,0,-3),(3,8,0,0),(5,-34,-3,5),(6,-56,-15,18),(7,-66,-34,30),(9,-20,-44,22),(11,54,-16,-8),(12,72,-3,-14)],float);SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def marche(i,amp=1.12):
    """vrai pas humain ; rend les jambes et la descente du bassin"""
    l=[(math.dist(J[3],J[4]),math.dist(J[4],J[5])) for J in(JP,JL)];d,*Q=foulee(i,sum(q[0] for q in l)/2,sum(q[1] for q in l)/2,amp);o=[]
    for J,cx,(g,a,an),(l1,l2) in zip((JP,JL),(272,280),Q,l):y=642-(l1+l2)+d;o.append(plie(J,(cx,y),(cx+a[0],y+a[1]),an))
    return dict(piedP=o[0],piedL=o[1]),d
VX,VY,VN=190,15,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
def propre(a):l,_=nd.label((a.min(2)>135)&(np.ptp(a,2)<40));b=set(np.unique(np.concatenate([l[0],l[:,-1],l[:,0]])))-{0};o=a.copy();o[np.isin(l,list(b))]=(18,12,20);return o
def sans_halo(a):
    n=a.shape[0];y,x=np.mgrid[0:n,0:n]/n;q=(x>.58)&(x<.92)&(y>.42)&(y<.70);z=q&(a[...,0]>125);c=nd.binary_dilation(q&(a.min(2)>150)&(y<.64),iterations=1);o=a.copy();o[z]=np.array(PEAU)*1.1;o[c]=(255,214,196);return o
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/esu_{v_}.png'
    if os.path.exists(f_):b_=S0.copy();n=propre(eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32)));b_[VY:VY+VN,VX:VX+VN]=sans_halo(n) if v_=='pouvoir' else n;m.VIS[v_]=m.morceau(tete,b_)
for V_ in m.VIS.values():V_[(((X_-267)/5)**2+((Y_-127)/5.)**2<1)&(V_[...,1]>95),:3]=OMBRE # pas de boucle d'oreille, il n'en a pas au repos
if os.path.exists(f'{D}/atelier/esu_pouvoir.png'): # on retire le bijou de front inventé (front repris du visage de l'effort) et le halo ; œil rouge lumineux
    V_=m.VIS['pouvoir'];F_=m.VIS['effort'];z=(X_>298)&(X_<324)&(Y_>66)&(Y_<91)&(F_[...,3]>.5);V_[z]=F_[z]*np.array((.86,.86,.86,1));z=((X_-301)/14)**2+((Y_-105)/9.5)**2<1;z&=(V_[...,:3].max(2)>45);V_[z,:3]=np.array(PEAU)*.92
    z=(X_>318)&(Y_>96)&(Y_<112)&(V_[...,0]>120);V_[z,:3]=np.array(PEAU)*.8
    e_=((X_-302)/15)**2+((Y_-100)/13.)**2;V_[(e_<1)&(e_>.56)&(Y_<94)]=(20,12,14,1) # sourcil levé
    for a_,b_,c_ in((9,6,(70,10,14)),(7.5,4.6,(255,96,80)),(4.2,2.8,(255,244,226))):V_[((X_-302)/a_)**2+((Y_-105)/b_)**2<1]=(*c_,1)
if os.path.exists(f'{D}/atelier/esu_douleur.png'):V_=m.VIS['douleur'];F_=m.VIS['effort'];z=(X_>300)&(X_<324)&(Y_>66)&(Y_<90)&(F_[...,3]>.5);V_[z]=F_[z] # même bijou inventé, même front repris
def droit(q,W):q['wP']=W-q.get('pen',0)-q['bP']-q['aP'];return q # W : angle du bâton par rapport au sol
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return droit(dict(ty=3*s,bP=-45-1.2*s,aP=36+1.5*s,bL=-2*s,aL=-2*s,ond=2.5*s,ph=w,tete=1.6*math.sin(w+.7),pieces=debout(0)),0)
    if M=='marche':
        J_,d_=marche(i);return droit(dict(y=d_,pen=3,ond=-4+7*co,ph=w*2,bP=-50+10*co,aP=36-8*co,bL=-22*co,aL=-14-9*co,pieces=J_,tete=-1.5+1.5*s),7*co)
    g=lambda *L:cl(list(zip((0,3,4,5,6,8,11),L)),i)
    if M=='attaque': # le bâton part en arrière puis s'abat
        return droit(dict(pieces=debout(g(0,.7,1,1,1,.8,0)),pen=g(0,-9,-9,7,14,12,0),x=g(0,-14,-13,22,34,28,0),bP=g(-45,-112,-114,-84,-66,-62,-45),aP=g(36,42,42,46,44,44,36),bL=g(0,26,28,30,36,28,0),aL=g(0,-26,-26,-30,-34,-24,0),tete=g(0,5,5,-4,-8,-6,0),ond=g(0,11,12,-14,-18,-12,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,-2,-2,12,16,12,0),0,0),pP=(g(0,2,2,-8,-12,-8,0),0,0)),g(0,-36,-40,30,80,74,0))
    if M=='pouvoir': # il lève son bâton au milieu du carrefour, l'autre main ouverte ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return droit(dict(pieces=debout(.8*L),y=-9*L-3*s*L,bP=-45-52*L-3*s,aP=36+8*L+3*s,bL=-88*L+4*s,aL=-30*L-4*s,tete=-6*L+2*s,ond=9*s*L,ph=z,v='pouvoir' if i>=2 else 'calme',L=L,pP=(-8*L,0,0),pL=(8*L,0,0)),5*s*L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return droit(dict(pieces=debout(g(0,.6,.5,.2,0)),pen=g(0,-13,-7,-1,0),x=g(0,-23,-18,-7,0),ty=g(0,8,8,3,0),tete=g(0,-9,8,4,0),bP=g(-45,-66,-58,-48,-45),aP=g(36,24,28,34,36),bL=g(0,-48,-34,-10,0),aL=g(0,-54,-40,-12,0),ond=g(0,15,7,-5,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0)),g(0,-16,-9,-2,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and not devant and i in(5,6): # trace du bâton, moitié rouge moitié noire
        cx,cy=PX+14,PY-46;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-128,-52),(-78,-8))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<58)&(d>58-12*f);im[z]=(216,40,40,220) if i==5 else (150,20,28,150);z&=d<58-6*f;im[z]=(30,24,30,210) if i==5 else (30,24,30,140)
if __name__=='__main__':m.planche(pose,effets,'esu_planche.png',64)
