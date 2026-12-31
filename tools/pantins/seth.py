"""Seth, dieu du chaos : crinière rousse, armure d'écailles, cape déchirée, lourde épée courbe dans la main proche. Écrit seth_planche.png."""
from marionnette import *
from jambes import Jambes
class Seth(Marionnette):
    """la grande cape flotte derrière tout le reste"""
    def corps(s,q):
        c=super().corps(q);p={**POSE,**q};G=s.B@R(0,(0,0),p['x'],p['y'])@R(p['pen']*.7,s.J['taille'],0,p['ty']);k,e=p.get('dos',(0,0));y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);v=np.clip((y-190)/440,0,1);d=k*v**1.3+(4+abs(k)*.12)*np.sin(p['ph']+v*5)*v
        o=cv2.remap(s.p['dos'],290-(290-(x+d))/(1+e*v),(y+abs(k)*.35*v*v).astype(np.float32),cv2.INTER_LINEAR);w=cv2.warpAffine(o,G[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);return c+w*(1-c[...,3:])
J=dict(EP=(206,212),CP=(192,314),MP=(212,405),EL=(292,214),CL=(306,316),ML=(332,396),cou=(262,168),taille=(262,336),pP=(224,640),pL=(262,640))
m=Seth('atelier/seth_dieu_d.png',(0,0),668,50,(250,684),J,(350,130),900)
def eclaire(a):
    """peau et armure très sombres : un peu relevées pour rester lisibles en petit"""
    l=a.max(2,keepdims=True);return np.where(l<150,a*(1+.42*np.clip(1-l/150,0,1))+np.clip(l-14,0,12)*.9,a)
E0=np.array(Image.open(f'{D}/atelier/seth_dieu_e.png').convert('RGB')).astype(np.float32);m.src=eclaire(m.src);S0=m.src
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,LOIN=(104,64,42),(62,36,28),(74,44,36);g=lambda q,n:nd.binary_dilation(q,iterations=n);fond=(np.ptp(S0,2)<16)&(S0.min(2)>150)
def peau(z):return m.morceau(z&~g(fond,2))
haut=P((168,216),(178,194),(204,180),(232,184),(243,204),(240,232),(228,248),(222,266),(216,296),(212,324),(168,324),(168,262))
avant=P((166,312),(213,312),(215,345),(217,380),(228,386),(240,402),(238,420),(228,433),(206,435),(190,421),(187,386),(178,350))
p['brasP']=m.sous(peau(haut),m.os((206,214),(192,312),38,PEAU,OMBRE));p['avP']=m.sous(peau(avant),m.os((192,314),(196,344),34,PEAU,OMBRE))
avL=P((298,312),(318,308),(328,345),(335,366),(351,384),(353,412),(342,421),(322,417),(313,395),(311,370),(303,345));p['avL']=m.sous(peau(avL),m.os((306,316),(314,346),24,LOIN,OMBRE));p['brasL']=m.os((292,214),(306,316),32,LOIN,OMBRE)
# l'épée, prise dans le dessin où il la tient : pommeau, poignée de cuir, lame
LAME=[(230,432),(243,407),(254,406),(262,414),(300,437),(320,456),(338,480),(350,508),(359,558),(330,534),(306,508),(280,483),(258,458),(238,433)];lame=P(*LAME);pom=P((160,364),(172,354),(186,362),(204,394),(192,396),(166,378))
e_=eclaire(E0);clair=e_.copy();z=lame&(e_.max(2)<190);clair[z]=np.clip(e_[z]*1.5+(26,20,8),0,235);f0=m.f;m.f=nd.binary_opening((np.ptp(E0,2)<14)&(E0.min(2)>178)&(E0.min(2)<225),iterations=2);fil=np.zeros((m.H,m.W),np.uint8);cv2.polylines(fil,[np.array(LAME,np.int32)],True,1,5);A_=(m.sous(m.morceau(lame|pom,clair),m.os((176,372),(238,418),12,(96,58,36),(50,30,22))));A_[fil>0]=(*NOIR,1);p['armeP']=A_;m.f=f0
torse=P((206,184),(240,170),(292,180),(308,200),(319,224),(315,246),(307,264),(307,322),(302,332),(220,332),(222,300),(214,250))
bras=g(haut|avant,3);B=m.morceau(torse&~bras);t=S0.copy()
for y in range(170,340):
    xs=np.where(torse[y]&bras[y])[0]
    if len(xs):x1=xs.max()+1;t[y,xs]=S0[y,np.clip(2*x1-xs+2,0,300)]*np.clip(.55+(xs-200)/90,.45,.95)[:,None]
q_=torse&bras;B[q_,:3]=t[q_];B[q_,3]=1;b_=torse&~nd.binary_erosion(torse,iterations=4)&bras;B[b_]=(*NOIR,1);p['buste']=m.sous(B,m.os((262,160),(262,200),40,PEAU,OMBRE))
pag=P((214,322),(303,322),(307,352),(317,440),(319,475),(250,483),(181,473),(180,450),(194,402),(210,350));main=g(avant|haut,3);R_=m.morceau(pag&~main);z=pag&main;xs=np.clip(X_,200,300);R_[z,:3]=S0[446,xs][z];R_[z,3]=1;b_=z&~nd.binary_erosion(pag,iterations=4);R_[b_]=(*NOIR,1)
z=(R_[...,3]>.5)&(R_[...,:3].max(2)<60)&(R_[...,:3].max(2)>24);R_[z,:3]=R_[z,:3]*1.15+(6,4,10);p['robe']=R_
p['cape']=m.morceau(P((206,176),(240,164),(290,166),(308,200),(302,217),(296,236),(286,236),(278,220),(258,214),(238,203),(222,188)))
tete=P((158,188),(156,120),(178,46),(228,20),(312,20),(362,98),(356,160),(332,164),(302,152),(292,166),(292,184),(262,180),(252,190),(238,194),(214,187),(200,181))
p['tete']=m.morceau(tete)
# la cape : rouge, déchirée en bas, son revers sombre continue derrière le corps
ext=P((172,186),(200,184),(206,300),(196,420),(190,480),(200,560),(186,580),(176,592),(176,622),(170,632),(162,612),(158,634),(150,612),(138,636),(126,636),(134,560),(146,440),(156,320),(164,220))&~fond
rev=P((190,190),(290,190),(300,320),(302,470),(300,520),(298,578),(286,560),(270,590),(256,566),(240,600),(222,572),(204,596),(190,574),(180,480));V=np.zeros((m.H,m.W,4),np.float32);pl=(np.sin(X_/9.)*.5+.5)[...,None];V[rev,:3]=(np.array((64,10,18))+pl*np.array((22,4,6)))[rev];V[rev,3]=1;V[rev&~nd.binary_erosion(rev,iterations=4)]=(*NOIR,1)
W_=m.morceau(ext&~g(haut|avant,2));z=ext&g(haut|avant,2);W_[z,:3]=(60,10,18);W_[z,3]=1;p['dos']=m.sous(W_,V)
def oeil(o,c,r=1.):
    for k,e in((1.6,(16,8,12)),(1.,c)):o[(((X_-306)/(6.4*k*r))**2+((Y_-97)/(4.2*k*r))**2<1)&(o[...,3]>.5)]=(*e,1)
    return o
oeil(p['tete'],(255,52,30),1.1)
def jambe(cu,mo,pi,H,G0,A0,l,c):return m.sous(peau(cu),m.os(H,G0,l,c,OMBRE)),m.sous(peau(mo),m.os(G0,(A0[0],A0[1]-12),l-20,c)),m.sous(peau(pi),m.os(A0,(A0[0],A0[1]+6),l-24,c)),H,G0,A0
JP=jambe(P((204,476),(262,476),(258,515),(250,538),(202,538),(204,510)),P((198,512),(254,512),(244,546),(232,580),(227,642),(197,650),(195,600),(189,550)),P((188,632),(230,626),(250,648),(276,660),(290,676),(285,694),(186,682)),(238,415),(226,520),(212,646),48,PEAU)
JL=jambe(P((258,476),(303,476),(301,520),(297,547),(243,547),(246,512)),P((243,524),(299,524),(291,580),(289,636),(255,642),(251,580)),P((250,628),(289,620),(312,640),(360,656),(360,673),(250,674)),(276,415),(272,520),(272,640),44,LOIN)
j=Jambes(m,JP,JL,(238,256),415,645);p['piedP']=j.plie(JP,JP[3],JP[5],0);p['piedL']=j.plie(JL,JL[3],JL[5],0)
VX,VY,VN=212,40,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir'): # au repos : la tête validée, crocs visibles (seth_calme.png, gueule fermée, n'est pas retenue)
    f_=f'{D}/atelier/seth_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32));n_=P((268,84),(330,76),(371,96),(371,196),(322,196),(290,176),(280,150));b_[~n_]=S0[~n_];m.VIS[v_]=m.morceau(tete|(n_&(X_<370)&(Y_<194)&~((Y_>166)&(X_<300))),b_)
        if v_!='douleur':oeil(m.VIS[v_],(255,150,60) if v_=='pouvoir' else (255,52,30),1.5 if v_=='pouvoir' else 1.1)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-2-1.2*s,aP=-4+1.4*s,wP=4-1*s,bL=-1.5*s,aL=-2+2*s,ond=1.5*s,ph=w,dos=(10+6*s,.02),tete=1.1*math.sin(w+.7),pieces=j.debout(0))
    if M=='marche':J_,d_=j.marche(i);return dict(y=d_,pen=3,ond=-2+5*co,ph=w*2,dos=(34+8*co,.05),bP=16*co,aP=-14+6*co,wP=6-6*co,bL=-20*co,aL=-14-8*co,pieces=J_,tete=-2+math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # il arme au-dessus de l'épaule, puis abat la lame de tout son poids
        return dict(pieces=j.debout(G(0,.5,.6,1.3,1.1,0),G(0,2,2,14,10,0)),pen=G(0,-10,-11,14,11,0),x=G(0,-14,-16,22,15,0),bP=G(-2,-128,-138,-48,-34,-2),aP=G(-4,-46,-50,-8,-8,-4),wP=G(4,-6,-10,30,26,4),bL=G(0,-34,-38,26,20,0),aL=G(-2,-30,-32,-14,-12,-2),tete=G(0,6,7,-9,-7,0),ond=G(0,8,8,-14,-10,0),ph=w,dos=(G(10,-14,-18,64,48,10),.08),v='pouvoir' if 4<=i<=7 else 'effort')
    if M=='pouvoir': # épée dressée vers le ciel, il rugit, la cape claque ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0
        return dict(pieces=j.debout(.35*L),y=0,pen=-6*L,bP=-2-80*L-1.5*s,aP=-4-44*L-2*s,wP=4+24*L,bL=14*L+3*s,aL=-2-46*L-4*s,tete=-9*L+1.5*s,ond=(6*s*L),ph=z,dos=((105+22*s)*L+10*(1-L),.3*L),v='pouvoir' if i>=2 else 'effort')
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pieces=j.debout(G(0,.6,.5,.2,0)),pen=G(0,-12,-7,-1,0),x=G(0,-20,-16,-6,0),ty=G(0,7,6,2,0),tete=G(0,-8,7,3,0),bP=G(-2,22,16,6,-2),aP=G(-4,-34,-26,-10,-4),wP=G(4,14,10,6,4),bL=G(0,-24,-16,-5,0),aL=G(-2,-22,-16,-6,-2),ond=G(0,12,6,-4,0),ph=w,dos=(G(10,-30,-16,14,10),.05),v='douleur' if 1<=i<=8 else 'effort')
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(5,6,7): # traînée rouge de la lame
        k=i-5
        for r,c in((36,(150,24,28,255)),(33,(236,84,44,255)),(30,(255,214,150,255))):
            for a in range(-70+k*22,38+k*6,2):
                b=math.radians(a);x,y=int(PX+8+r*math.cos(b)*1.12),int(PY-58+r*math.sin(b)*1.25)
                if 0<=x<C-1 and 0<=y<C-1 and(k<2 or a%6==0):im[y:y+2,x:x+2]=c
if __name__=='__main__':m.planche(pose,effets,'seth_planche.png',72)
