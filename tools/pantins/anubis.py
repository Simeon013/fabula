"""Anubis, dieu chacal d'Égypte, d'après une statuette peinte du Metropolitan Museum : découpage et gestes. Le sceptre ouas est dans la main lointaine. Écrit anubis_planche.png."""
from marionnette import *
J=dict(EP=(184,200),CP=(176,300),MP=(196,410),EL=(236,206),CL=(262,298),ML=(358,304),cou=(238,176),taille=(236,330),pP=(210,640),pL=(240,640))
m=Marionnette('atelier/anubis_dieu_b.png',(0,0),652,46,(228,680),J,(340,150),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE=(48,42,56),(30,25,34)
def eclaire(a):
    """le noir de l'ébène garde ses reliefs une fois réduit : les tons sombres sont un peu relevés, le cerne reste noir"""
    l=a.max(2);z=(l>24)&(l<96)&(np.ptp(a,2)<20);k=np.clip((l-24)/42,0,1)[...,None];o=a.copy();o[z]=(a*(1+k*(.62,.52,.86))+k*(4,3,9))[z];return o
def releve(a,x0=0,y0=0,k=1.):
    # la tête et le torse, presque noirs dans le dessin, rejoignent la teinte des bras
    Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]];Y=Y/k+y0;X=X/k+x0;l=a.max(2);z=(l>13)&(l<60)&(np.ptp(a,2)<16)&(((Y<176)&(X>196))|((X>200)&(X<288)&(Y<312)));f=np.clip((l-13)/16,0,1)[...,None]
    o=a.copy();o[z]=(a+f*np.array((17,13,21)))[z];return o
m.src=releve(eclaire(m.src));S0=m.src;VIDE=(S0.min(2)>78)&(np.ptp(S0,2)<26) # petits trous de fond entre bras, buste et jambes
def peau(z):return m.morceau(z&~nd.binary_dilation(VIDE,iterations=2))
g=lambda q,n:nd.binary_dilation(q,iterations=n)
# --- bras proche, vu de l'extérieur
haut=P((163,190),(172,180),(196,172),(206,186),(214,206),(212,232),(202,246),(199,262),(193,288),(195,312),(154,312),(150,290),(156,262),(156,214))
avant=P((151,284),(193,284),(193,312),(188,344),(190,364),(200,386),(214,404),(220,424),(214,436),(214,452),(196,452),(180,440),(172,426),(172,396),(176,384),(168,362),(158,330))
p['brasP']=m.sous(peau(haut),m.os((184,206),(175,298),38,PEAU,OMBRE));p['avP']=m.sous(peau(avant),m.os((175,300),(178,340),32,PEAU,OMBRE))
# --- bras lointain, vu de l'intérieur, le poing sur le sceptre
avL=P((262,270),(284,272),(322,288),(334,286),(338,276),(380,274),(382,322),(338,324),(296,322),(262,312));p['avL']=m.sous(m.morceau(avL),m.os((262,296),(296,302),30,PEAU,OMBRE));p['brasL']=m.os((236,206),(262,298),34,OMBRE)
sce=P((330,30),(392,30),(392,130),(372,130),(372,672),(338,672),(338,640),(344,600),(344,130),(330,124))&~g(avL,2);T_=m.morceau(sce&(Y_<128));T_=cv2.warpAffine(T_,np.float32([[1.3,0,358-1.3*358],[0,1.3,124-1.3*124]]),(m.W,m.H));M_=m.sous(m.os((358,120),(357,622),9,(206,154,52),(244,206,104)),m.morceau(sce&(Y_>=600)));p['armeL']=m.sous(T_,M_)
# --- buste : le flanc caché par le bras est de la peau dans l'ombre
torse=P((168,176),(240,172),(276,200),(288,250),(284,330),(192,330),(172,250))&~g(P((262,270),(300,272),(300,324),(278,324)),1)
B=peau(torse&~haut&~avant);m.peint(B,P((176,196),(212,180),(262,190),(272,250),(272,326),(196,326),(180,250)),OMBRE);m.peint(B,P((218,120),(254,150),(256,200),(222,200)),OMBRE);p['buste']=B
# --- pagne : les plis continuent sous la main
pag=P((192,308),(284,308),(284,346),(292,400),(302,478),(200,480),(158,474),(162,430),(172,390),(186,350));main=avant|haut
q0=pag&~g(main,3);R_=m.morceau(q0);gauche=np.interp(Y_,(335,475),(194,160));droite=np.interp(Y_,(335,475),(282,303));u=(X_-gauche)/(droite-gauche)
x466=np.clip(160+u*141,164,300).astype(int);z=pag&g(main,3)&(Y_>334);T_=S0[np.full_like(x466,468),x466];R_[z,:3]=(T_*np.clip(.86+(Y_-334)/900.,.8,1)[...,None])[z];R_[z,3]=1
z=pag&g(main,3)&(Y_<=334);xs=np.clip(X_+30,212,280);R_[z,:3]=S0[Y_,xs][z];R_[z,3]=1
b_=pag&~nd.binary_erosion(pag,iterations=4)&(X_<200);R_[b_]=(*NOIR,1);p['robe']=R_
# --- collier et tête
p['cape']=m.morceau(P((190,158),(204,158),(232,190),(246,172),(262,178),(286,214),(290,246),(244,248),(234,226),(214,206),(196,176)))
tete=P((196,22),(262,22),(262,84),(330,124),(326,160),(258,166),(248,176),(244,196),(246,230),(232,230),(222,196),(204,166),(188,172),(166,200),(160,214),(160,262),(136,262),(144,190),(168,104),(202,74));p['tete']=m.morceau(tete)
def oeil(o,c,r=1.):
    for k,e in((1.55,(10,8,12)),(1.,c)):o[(((X_-263)/(8.4*k*r))**2+((Y_-116-(X_-263)*.18)/(4.4*k*r))**2<1)&(o[...,3]>.5)]=(*e,1)
    return o
oeil(p['tete'],(255,196,40));N=P((306,126),(324,126),(326,142),(312,146));t_=p['tete'];t_[N&(t_[...,3]>.5)]*=(.55,.55,.55,1)
# --- jambes nues : cuisse, mollet et pied
def jambe(cu,mo,pi,H,G0,A0,l):return m.sous(peau(cu),m.os(H,G0,l,PEAU,OMBRE)),m.sous(peau(mo),m.os(G0,(A0[0],A0[1]-10),l-22,PEAU)),m.sous(m.morceau(pi),m.os(A0,(A0[0],A0[1]+6),l-26,PEAU)),H,G0,A0
JP=jambe(P((174,478),(230,478),(222,512),(212,536),(170,536)),P((172,512),(222,512),(214,540),(206,580),(204,646),(172,646),(162,570),(162,540)),P((166,634),(206,634),(236,652),(270,666),(268,684),(166,684)),(214,400),(196,522),(190,642),46)
JL=jambe(P((226,478),(274,478),(272,506),(264,532),(222,532)),P((222,508),(270,508),(264,540),(258,590),(260,630),(224,634),(216,560)),P((222,622),(260,620),(290,638),(328,650),(326,672),(222,670)),(254,400),(246,520),(240,628),44)
JL=tuple(o*np.array((.74,.74,.76,1),np.float32) for o in JL[:3])+JL[3:]
def plie(J_,H,A,an):
    cu,mo,pi,H0,G0,A0=J_;l1=math.dist(H0,G0);l2=math.dist(G0,A0);dx,dy=A[0]-H[0],A[1]-H[1];d=min(math.hypot(dx,dy),l1+l2-.5);t=math.atan2(dy,dx);k=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))
    G=(H[0]+l1*math.cos(t-k),H[1]+l1*math.sin(t-k));A=(H[0]+d*math.cos(t),H[1]+d*math.sin(t));o=np.zeros((m.H,m.W,4),np.float32);ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    for q,M in((cu,R(ang(H,G)-ang(H0,G0),H0,H[0]-H0[0],H[1]-H0[1])),(pi,R(an,A0,A[0]-A0[0],A[1]-A0[1])),(mo,R(ang(G,A)-ang(G0,A0),G0,G[0]-G0[0],G[1]-G0[1]))):
        w=cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR);o=w+o*(1-w[...,3:])
    return o
p['piedP']=plie(JP,JP[3],JP[5],0);p['piedL']=plie(JL,JL[3],JL[5],0)
def debout(e=0,dy=0):
    """e=0 : au repos, pieds presque joints ; e=1 : bien campé, un pied devant"""
    return dict(piedP=plie(JP,(218,400+dy),(206-34*e,642),0),piedL=plie(JL,(246,400+dy),(232+26*e,640),0))
def marche(i,amp=1.05,h=42,talon=22,bout=70):
    """vrai pas humain ; quand les deux pieds portent, le bassin descend et tous deux touchent le sol"""
    l=[(math.dist(q[3],q[4]),math.dist(q[4],q[5])) for q in(JP,JL)];L=sum(map(sum,l))/2;d,*Q=foulee(i,sum(q[0] for q in l)/2,sum(q[1] for q in l)/2,amp,h=h,talon=talon,bout=bout)
    bas=[a[1]+h*math.cos(math.radians(an))+max(talon*math.sin(math.radians(-an)),-bout*math.sin(math.radians(-an))) for _,a,an in Q];ec=[L+h-b-d for b in bas];pose_=[(i*100/12+k)%100<62 for k in(0,50)]
    if all(pose_):d+=max(ec)*.55
    o=[]
    for q,cx,(g_,a,an),(l1,l2),b,po in zip((JP,JL),(222,238),Q,l,bas,pose_):y=642-L+d;o.append(plie(q,(cx,y),(cx+a[0],y+a[1]+(L+h-b-d if po else 0)),an))
    return dict(piedP=o[0],piedL=o[1]),d
VX,VY,VN=140,14,190;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/anubis_{v_}.png'
    if os.path.exists(f_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=releve(eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32)),VX,VY);m.VIS[v_]=m.morceau(tete,b_)
    elif v_=='pouvoir':m.VIS[v_]=oeil(p['tete'].copy(),(255,236,150),1.35)
droit=lambda q,W=0:(q.__setitem__('wL',W-q.get('pen',0)-q['bL']-q['aL']),q)[1] # W : angle du sceptre par rapport au sol
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return droit(dict(ty=3*s,bP=-1.2*s,aP=-3+1.2*s,bL=-1.5*s,aL=1.5*s,ond=2*s,ph=w,tete=1.2*math.sin(w+.7),pieces=debout(0)))
    if M=='marche':J_,d_=marche(i);return droit(dict(y=d_,pen=2,ond=-3+6*co,ph=w*2,bP=20*co,aP=-13+8*co,bL=-7*co,aL=-4+4*co,pieces=J_,tete=-1+math.sin(2*w)),3+4*co)
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # le sceptre se lève derrière lui puis s'abat devant
        e=G(0,.5,.6,1.1,1,0);return droit(dict(pieces=debout(e,G(0,2,2,12,9,0)),y=0,pen=G(0,-8,-7,12,10,0),x=G(0,-12,-10,20,15,0),bL=G(0,-92,-94,-34,-28,0),aL=G(0,-44,-42,10,6,0),bP=G(0,24,22,-30,-24,0),aP=G(-3,-40,-40,-30,-26,-3),tete=G(0,4,3,-7,-5,0),ond=G(0,8,6,-14,-10,0),ph=w,v='effort' if 2<=i<=8 else 'calme',L=0),G(0,-40,-36,80,72,0))
    if M=='pouvoir': # il plante le sceptre, le dresse au-dessus de sa tête : le jugement ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0
        return droit(dict(pieces=debout(.25*L),ty=-3*L+2*s*L,pen=-2*L,bL=-66*L-2*s*L,aL=8*L+s*L,bP=10*L-2*s,aP=-3-12*L+3*s,tete=-3*L+s,ond=(4+5*s)*L,ph=z,v='pouvoir' if i>=2 else 'calme'))
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return droit(dict(pieces=debout(G(0,.6,.5,.2,0)),pen=G(0,-12,-7,-1,0),x=G(0,-20,-16,-6,0),ty=G(0,7,6,2,0),tete=G(0,-8,7,3,0),bP=G(0,24,17,6,0),aP=G(-3,-44,-30,-10,-3),bL=G(0,-22,-16,-5,0),aL=G(0,-16,-12,-4,0),ond=G(0,12,6,-4,0),ph=w,v='douleur' if 1<=i<=8 else 'calme'),G(0,-14,-8,2,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(6,7): # l'éclat d'or de la tête du sceptre
        c=(PX+64,PY-62);r=np.hypot(xx-c[0],yy-c[1])
        for a in range(8):
            b=a*math.pi/4+.3;d=(5,10)[i-6];eclat(im,c[0]+d*math.cos(b),c[1]+d*math.sin(b),((255,240,190),(240,186,70))[a%2],2)
if __name__=='__main__':m.planche(pose,effets,'anubis_planche.png',64)
