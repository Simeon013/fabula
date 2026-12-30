"""Horus, dieu faucon d'Égypte, double couronne et lance de bronze : découpage et gestes, sur le modèle d'Anubis. La lance est dans la main lointaine. Écrit horus_planche.png."""
from marionnette import *
J=dict(EP=(208,286),CP=(203,380),MP=(214,480),EL=(292,300),CL=(328,352),ML=(394,360),cou=(256,250),taille=(262,390),pP=(224,640),pL=(262,640))
m=Marionnette('atelier/horus_dieu_c.png',(0,0),668,50,(254,678),J,(410,130),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE=(116,60,40),(74,34,28);g=lambda q,n:nd.binary_dilation(q,iterations=n)
def eclaire(a):
    """peau brun profond, un peu relevée pour rester lisible en petit"""
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>40)&(r>v*1.4)&(r<165)&(v<96)&(b<76)&(v>b*.95);o=a.copy();o[z]=(a*(1.08,1.1,1.16)+(4,3,4))[z];return o
m.src=eclaire(m.src);S0=m.src;VIDE=(S0.min(2)>120)&(np.ptp(S0,2)<16)&~P((190,404),(300,404),(326,512),(180,512))
def peau(z):return m.morceau(z&~g(VIDE,2))
haut=P((190,282),(204,262),(222,262),(236,280),(240,300),(236,322),(226,340),(224,384),(184,384),(182,360),(190,336),(186,310))
avant=P((180,366),(224,366),(222,400),(218,432),(220,456),(232,472),(232,490),(224,490),(222,512),(206,512),(192,494),(188,470),(190,434),(182,400))
p['brasP']=m.sous(peau(haut),m.os((208,290),(203,378),34,PEAU,OMBRE));p['avP']=m.sous(peau(avant),m.os((203,380),(204,410),30,PEAU,OMBRE))
avL=P((312,330),(334,336),(362,346),(376,338),(410,334),(414,378),(380,380),(350,380),(326,374),(306,352));p['avL']=m.sous(peau(avL),m.os((328,352),(352,361),24,PEAU,OMBRE))
p['brasL']=m.sous(peau(P((294,284),(312,294),(330,324),(336,340),(322,358),(300,344),(290,310))),m.os((292,300),(328,352),30,PEAU,OMBRE))
lance=P((378,64),(412,64),(412,140),(404,140),(404,674),(386,674),(386,140),(378,140));p['armeL']=m.sous(m.epaissit(m.morceau(lance&(Y_<136)),Y_<136,3),m.os((395,132),(395,668),11,(164,108,60),(108,66,42)))
torse=P((214,256),(300,256),(308,300),(306,340),(302,392),(222,392),(228,350),(226,320))
B=peau(torse&~haut&~avant);m.peint(B,P((210,272),(236,260),(292,262),(304,300),(298,388),(226,388),(228,330)),OMBRE);p['buste']=B
# pagne : les plis continuent sous la main
pag=P((222,374),(306,374),(308,400),(316,436),(322,508),(262,514),(222,510),(192,490),(190,462),(206,430),(218,400));main=avant|haut;R_=m.morceau(pag&~g(main,3))
gauche=np.interp(Y_,(400,505),(222,192));z=pag&g(main,3)&(Y_>=396);u=np.clip((X_-gauche)/44,0,1);xs=np.clip(236+u*26,236,262).astype(int);R_[z,:3]=(S0[np.full_like(xs,470),xs]*(.74+.24*u)[...,None])[z];R_[z,3]=1
z=pag&g(main,3)&(Y_<396);xs=np.clip(X_+26,230,300);R_[z,:3]=S0[Y_,xs][z];R_[z,3]=1;b_=pag&~nd.binary_erosion(pag,iterations=4)&(X_<222);R_[b_]=(*NOIR,1);p['robe']=R_
tete=P((190,6),(270,4),(296,60),(344,66),(344,96),(304,104),(310,164),(344,186),(346,220),(318,222),(306,246),(312,256),(318,300),(306,306),(298,290),(290,258),(284,262),(287,328),(258,328),(256,290),(238,250),(220,262),(200,276),(190,300),(190,330),(180,330),(180,290),(206,214),(218,166),(202,164))
p['cape']=m.morceau(P((218,236),(240,238),(262,262),(300,250),(308,312),(292,320),(262,304),(240,288),(222,268)));p['tete']=m.morceau(tete)
def oeil(o,c,r=1.):
    for k,e in((1.5,(16,10,14)),(1.,c)):o[(((X_-287)/(6.6*k*r))**2+((Y_-187)/(5.4*k*r))**2<1)&(o[...,3]>.5)]=(*e,1)
    return o
def retouche(o):
    # la gorge blanche devient crème et ombrée : en petit, elle ressemblait à une barbe ; la boucle d'or de la couronne est épaissie
    z=(X_>276)&(X_<330)&(Y_>206)&(Y_<262)&(o[...,:3].min(2)>120);o[z,:3]=o[z,:3]*np.clip(np.interp(Y_,(206,250),(.82,.5)),0,1)[z][:,None]*np.array((1,.9,.78))
    for e,c in((15,NOIR),(9,(226,172,62))):
        t=np.zeros((m.H,m.W),np.uint8);cv2.polylines(t,[np.array([(290,112),(297,97),(307,84),(320,76),(331,75),(336,82),(332,91),(324,90)],np.int32)],False,1,e,cv2.LINE_AA);o[t>0]=(*c,1)
    return o
oeil(retouche(p['tete']),(255,170,40),1.3)
def jambe(cu,mo,pi,H,G0,A0,l):return m.sous(peau(cu),m.os(H,G0,l,PEAU,OMBRE)),m.sous(peau(mo),m.os(G0,(A0[0],A0[1]-10),l-22,PEAU)),m.sous(peau(pi),m.os(A0,(A0[0],A0[1]+6),l-26,PEAU)),H,G0,A0
JP=jambe(P((214,506),(262,506),(256,534),(246,556),(206,556)),P((210,536),(258,536),(246,570),(234,600),(234,650),(202,650),(196,590),(196,556)),P((194,634),(236,634),(256,652),(278,664),(280,682),(194,682)),(244,430),(228,546),(218,640),46)
JL=jambe(P((262,506),(308,506),(306,530),(300,548),(256,548)),P((252,530),(308,530),(298,580),(296,640),(262,644),(250,580)),P((256,636),(294,628),(322,646),(348,654),(346,676),(256,676)),(282,430),(278,540),(276,634),44)
JL=tuple(o*np.array((.86,.84,.86,1),np.float32) for o in JL[:3])+JL[3:]
def plie(J_,H,A,an):
    cu,mo,pi,H0,G0,A0=J_;l1=math.dist(H0,G0);l2=math.dist(G0,A0);dx,dy=A[0]-H[0],A[1]-H[1];d=min(math.hypot(dx,dy),l1+l2-.5);t=math.atan2(dy,dx);k=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))
    G=(H[0]+l1*math.cos(t-k),H[1]+l1*math.sin(t-k));A=(H[0]+d*math.cos(t),H[1]+d*math.sin(t));o=np.zeros((m.H,m.W,4),np.float32);ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    for q,M in((cu,R(ang(H,G)-ang(H0,G0),H0,H[0]-H0[0],H[1]-H0[1])),(pi,R(an,A0,A[0]-A0[0],A[1]-A0[1])),(mo,R(ang(G,A)-ang(G0,A0),G0,G[0]-G0[0],G[1]-G0[1]))):
        w=cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR);o=w+o*(1-w[...,3:])
    return o
p['piedP']=plie(JP,JP[3],JP[5],0);p['piedL']=plie(JL,JL[3],JL[5],0)
def debout(e=0,dy=0):return dict(piedP=plie(JP,(246,430+dy),(234-34*e,640),0),piedL=plie(JL,(272,430+dy),(262+26*e,637),0))
def marche(i,amp=1.05,h=40,talon=22,bout=62):
    l=[(math.dist(q[3],q[4]),math.dist(q[4],q[5])) for q in(JP,JL)];L=sum(map(sum,l))/2;d,*Q=foulee(i,sum(q[0] for q in l)/2,sum(q[1] for q in l)/2,amp,h=h,talon=talon,bout=bout)
    bas=[a[1]+h*math.cos(math.radians(an))+max(talon*math.sin(math.radians(-an)),-bout*math.sin(math.radians(-an))) for _,a,an in Q];ec=[L+h-b-d for b in bas];po=[(i*100/12+k)%100<62 for k in(0,50)]
    if all(po):d+=max(ec)*.55
    o=[plie(q,(cx,640-L+d),(cx+a[0],640-L+d+a[1]+(L+h-b-d if s else 0)),an) for q,cx,(_,a,an),b,s in zip((JP,JL),(250,266),Q,bas,po)];return dict(piedP=o[0],piedL=o[1]),d
VX,VY,VN=205,140,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/horus_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);n_=P((284,150),(344,150),(343,215),(337,250),(335,262),(284,262));b_[~n_]=S0[~n_];m.VIS[v_]=retouche(m.morceau(tete|(n_&(X_<356)&(Y_>165)&(Y_<240)),b_))
        if v_!='douleur':oeil(m.VIS[v_],(255,236,130) if v_=='pouvoir' else (255,170,40),1.6 if v_=='pouvoir' else 1.2)
droit=lambda q,W=0:(q.__setitem__('wL',W-q.get('pen',0)-q['bL']-q['aL']),q)[1]
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return droit(dict(ty=3*s,bP=-1.2*s,aP=-3+1.2*s,bL=-1.5*s,aL=1.5*s,ond=2*s,ph=w,tete=1.2*math.sin(w+.7),pieces=debout(0)))
    if M=='marche':J_,d_=marche(i);return droit(dict(y=d_,pen=2,ond=-2+5*co,ph=w*2,bP=20*co,aP=-13+8*co,bL=-7*co,aL=-4+4*co,pieces=J_,tete=-1+math.sin(2*w)),3+4*co)
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # la lance passe à l'horizontale, recule, puis pique droit devant
        return droit(dict(pieces=debout(G(0,.6,.7,1.2,1.1,0),G(0,3,3,12,9,0)),pen=G(0,-8,-8,10,8,0),x=G(0,-16,-16,20,14,0),bL=G(0,10,12,-34,-28,0),aL=G(0,34,34,14,12,0),bP=G(0,30,30,-26,-20,0),aP=G(-3,-40,-40,-26,-22,-3),tete=G(0,5,5,-6,-4,0),ond=G(0,10,8,-16,-12,0),ph=w,v='effort' if 2<=i<=8 else 'calme'),G(0,74,82,88,84,0))
    if M=='pouvoir': # en plein vol : penché en avant, lance pointée, jambes tendues vers l'arrière ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0
        return droit(dict(pieces=dict(piedP=plie(JP,(246,430),(234-58*L,640-20*L),34*L),piedL=plie(JL,(272,430),(262-30*L,637-34*L),30*L)),ty=-3*L+2*s*L,pen=12*L,bL=-30*L-2*s*L,aL=12*L+s*L,bP=38*L-2*s,aP=-3-14*L+3*s,tete=-9*L+s,ond=(20+6*s)*L,ph=z,v='pouvoir' if i>=2 else 'calme'),70*L)
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return droit(dict(pieces=debout(G(0,.6,.5,.2,0)),pen=G(0,-12,-7,-1,0),x=G(0,-20,-16,-6,0),ty=G(0,7,6,2,0),tete=G(0,-8,7,3,0),bP=G(0,24,17,6,0),aP=G(-3,-44,-30,-10,-3),bL=G(0,-22,-16,-5,0),aL=G(0,-16,-12,-4,0),ond=G(0,12,6,-4,0),ph=w,v='douleur' if 1<=i<=8 else 'calme'),G(0,-14,-8,2,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(6,7):
        for a in range(8):b=a*math.pi/4+.3;d=(4,8)[i-6];eclat(im,min(C-3,PX+82+d*math.cos(b)),PY-44+d*math.sin(b),((255,240,190),(240,186,70))[a%2],2)
if __name__=='__main__':m.planche(pose,effets,'horus_planche.png',64)
