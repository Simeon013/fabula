"""Anansi, l'araignée conteuse des Akan : boucles crépues, pendentif araignée, pagne violet et or, quatre pattes d'araignée dans le dos. Découpage et gestes. Écrit anansi_planche.png."""
from marionnette import *
CX,CY=256,640
class Anansi(Marionnette):
    def ondule(s,o,k,ph):
        k,e=k if isinstance(k,tuple) else (k,.2);y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-370)/190,0,1);d=k*q**1.4+3*np.sin(ph+q*4)*q
        return cv2.remap(o,((x-d-CX)/(1-e*q)+CX).astype(np.float32),y,cv2.INTER_LINEAR)
    def corps(s,q):
        """les pattes d'araignée, articulées, passent derrière tout le reste. q['ar'] : pour chacune (angle du haut, angle du bas), 0 = devant lui, 90 = vers le ciel, 180 = derrière"""
        p={**POSE,**q};c=super().corps(q);U=s.B@R(0,(0,0),p['x'],p['y'])@R(p['pen'],s.J['taille'],0,p['ty']);L=np.zeros_like(c)
        def seg(o,A,B,a,b):
            u=np.subtract(B,A);v=np.subtract(b,a);r=lambda t:np.array([[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]]);T=lambda x,y:np.array([[1,0,x],[0,1,y],[0,0,1.]])
            return cv2.warpAffine(o,(U@T(*a)@r(math.atan2(v[1],v[0]))@np.diag([math.hypot(*v)/math.hypot(*u),1.1,1])@r(-math.atan2(u[1],u[0]))@T(-A[0],-A[1]))[:2],(C*K,C*K),flags=cv2.INTER_LINEAR)
        for (b,l1,l2),(h,k) in reversed(list(zip(PATTES,p.get('ar',CALME)))):
            g=(b[0]+l1*math.cos(math.radians(h)),b[1]-l1*math.sin(math.radians(h)));f=(g[0]+l2*math.cos(math.radians(k)),g[1]-l2*math.sin(math.radians(k)))
            for w in(seg(HAUT,(178,241),(124,194),b,g),seg(BAS,(124,194),(40,470),g,f)):L=w+L*(1-w[...,3:])
        return c+L*(1-c[...,3:])
m=Anansi('atelier/anansi_dieu.png',(0,0),655,42.5,(CX,676),dict(EP=(204,212),CP=(174,304),MP=(168,410),EL=(294,212),CL=(313,308),ML=(355,388),cou=(256,152),taille=(256,340),pP=(250,640),pL=(274,640)),(370,190),660)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE=(98,50,34),(52,22,22);S0=m.src;m.f|=(np.ptp(S0,2)<24)&(S0.max(2)>118)&(Y_>170);g=lambda q,n:nd.binary_dilation(q,iterations=n)
# --- pattes d'araignée : celle du dessin qui se voit en entier sert de modèle aux quatre
def trait(e,*L):z=np.zeros((m.H,m.W),np.uint8);cv2.polylines(z,[np.array(L,np.int32)],False,1,e);return z>0
def clair(o):
    a=(o[...,3]>.5).astype(np.float32);f=lambda q:cv2.GaussianBlur(q,(0,0),9);c=np.dstack([f(o[...,k]*a) for k in range(3)])/np.maximum(f(a),.02)[...,None];e=nd.distance_transform_edt(a>0) # reflet continu le long de la patte
    return np.dstack([np.clip(c*1.2+np.array((74,58,92))*np.clip((e-2)/3,0,1.4)[...,None],0,255)*a[...,None],a])
def os_patte(L,E):
    """la patte du dessin, continue de bout en bout, qui s'affine jusqu'à la griffe"""
    z=np.zeros((m.H,m.W),np.uint8)
    for a,b,e in zip(L,L[1:],E):cv2.line(z,a,b,1,e)
    o=m.morceau(z>0);z=z>0;v=o[...,3]>.5;_,(iy,ix)=nd.distance_transform_edt(~v,return_indices=True);o[z]=o[iy[z],ix[z]];return o
HAUT=clair(os_patte([(178,241),(124,194)],(15,14)));BAS=clair(os_patte([(124,194),(105,235),(85,280),(72,311),(60,345),(46,400),(37,440),(38,470)],(15,15,15,14,14,13,13)));rot=((X_-124)**2+(Y_-194)**2)<20;BAS[rot]=(132,96,104,1)
PATTES=[((214,196),88,250),((210,236),100,262),((210,276),108,200),((216,312),92,150)];CALME=((108,214),(136,230),(158,243),(182,258))
# --- buste et pagne
haut=P((186,194),(204,187),(224,190),(231,204),(229,224),(214,238),(206,262),(201,282),(196,300),(190,314),(154,314),(158,290),(164,262),(172,240),(182,222),(183,205))
avant=P((153,302),(197,294),(195,306),(189,330),(183,350),(181,400),(191,410),(195,420),(196,440),(197,456),(194,471),(186,471),(175,470),(164,468),(156,461),(147,455),(145,440),(147,420),(151,400),(152,360),(147,335),(150,312))
cache=g(haut|avant,3)
dos=P((226,178),(234,158),(246,150),(278,150),(276,176),(290,181),(302,193),(309,215),(307,255),(304,290),(301,330),(301,348),(208,346),(206,330),(203,310),(200,290),(200,262),(198,236),(198,206),(206,190))
robe=P((207,326),(301,330),(301,356),(307,380),(317,420),(327,460),(336,490),(340,520),(336,537),(302,543),(281,547),(279,573),(232,573),(210,563),(185,553),(170,542),(161,530),(172,510),(176,490),(188,480),(191,470),(196,430),(194,400),(196,370),(201,340))
t=S0.copy();tissu_=robe|(dos&P((206,280),(240,268),(275,240),(282,176),(312,190),(312,350),(200,350)))
for y in range(270,480):
    L=np.where(tissu_[y]&~cache[y]&~m.f[y])[0]
    if not len(L):continue
    a=L.min()
    for x in np.where(tissu_[y]&cache[y]&(X_[y]<a+4))[0]:t[y,x]=S0[y,min(a+6+(a-x)%20,m.W-1)]*.85
z=dos&~tissu_&(cache|m.f);t[z]=np.where((X_<214)[...,None],OMBRE,PEAU)[z]
corps_=dos|robe;plein=dos|(robe&(~m.f|cache));bord=plein&~nd.binary_erosion(corps_,iterations=3)&(cache|m.f);t[bord]=NOIR
def tissu(z):q=np.zeros((m.H,m.W,4),np.float32);z=z&plein;q[z,:3]=t[z];q[z,3]=1;return q
p['buste']=m.sous(tissu(dos),m.os((256,120),(258,176),36,PEAU,OMBRE));p['robe']=tissu(robe)
or_=(p['buste'][...,0]>170)&(p['buste'][...,1]>130)&(p['buste'][...,2]<90)&P((262,205),(302,205),(302,255),(262,255));q_=p['buste'];q_[g(or_,1)]=(236,186,52,1) # le pendentif survit à la réduction
p['brasP']=m.sous(m.morceau(haut),m.os((204,212),(174,304),33,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((174,304),(168,380),26,PEAU,OMBRE))
aL=P((302,302),(316,297),(330,314),(341,334),(354,354),(368,373),(386,377),(400,389),(411,404),(411,418),(396,425),(371,429),(363,420),(351,402),(349,389),(329,369),(310,351),(302,342))
p['avL']=m.sous(m.morceau(aL),m.os((313,308),(334,346),27,PEAU));p['brasL']=m.os((294,212),(313,308),29,PEAU,OMBRE)
# --- tête
tete=P((204,22),(322,22),(330,158),(284,158),(279,168),(262,174),(244,166),(239,150),(232,130),(204,110))
def oeil(o):o[((X_-296)/6.)**2+((Y_-98)/4.6)**2<1]=(236,230,224,1);o[((X_-300)/3.2)**2+((Y_-98)/4.6)**2<1]=(18,12,16,1);return o
p['tete']=oeil(m.morceau(tete))
# --- jambes : celle de devant ; l'autre est la même dans l'ombre
j=m.morceau(P((286,543),(302,543),(336,536),(340,560),(345,600),(353,630),(380,641),(408,645),(424,646),(426,660),(400,677),(320,679),(316,640),(318,612),(309,586),(298,566)))
j=m.sous(j,m.os((304,470),(314,556),38,PEAU,OMBRE));p['piedP']=j;f_=j.copy();f_[...,:3]*=.7;p['piedL']=f_
def articule(o,G0,A0):
    n=o*(Y_<A0[1]+4)[...,None];b=o*(Y_>=A0[1]-14)[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u);E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,R(an,G0,G[0]-G0[0],G[1]-G0[1])@E),(b,R(ang,A0,A[0]-A0[0],A[1]-A0[1]))));o=c+a*(1-c[...,3:]);o[Y_<532]=0;return o # le genou reste sous le pagne
    return f
G_,A_=(311,520),(332,CY);JAMBE=dict(piedP=articule(p['piedP'],G_,A_),piedL=articule(p['piedL'],G_,A_));l1,l2,HY=124,124,396
def debout(o,x,a=0,y=0):
    h=np.array((CX,HY),float);c=np.array((x,CY-y),float);v=c-h;d=min(math.hypot(*v),l1+l2-1);u=v/math.hypot(*v);k=math.sqrt(max(0,l1**2-(d/2)**2));n=np.array((u[1],-u[0]));G=h+u*d/2+n*k*(1 if n[0]>0 else -1);return JAMBE[o](G,c,a)
VX,VY,VN=186,8,156;m.VIS={v:p['tete'] for v in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    n_=f'{D}/atelier/anansi_{v_}.png'
    if os.path.exists(n_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(n_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);m.VIS[v_]=m.morceau(tete,b_)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w);PJ=lambda xp,xl,ap=0,al=0,yp=0,yl=0:dict(piedP=debout('piedP',xp,ap,yp),piedL=debout('piedL',xl,al,yl))
    vit=lambda A,f=1,h=1:tuple((a+2.5*f*math.sin(h*w+n*1.3),b+4*f*math.sin(h*w+n*1.3+.8)) for n,(a,b) in enumerate(A)) # chaque patte vit à son rythme
    AR=lambda *L:cl([(k,sum(A,())) for k,A in L],i);duo=lambda T:tuple(zip(T[::2],T[1::2]))
    if M=='repos':return dict(ty=3*s,bP=-1.2*s,aP=-6+1.2*s,bL=8-1.5*s,aL=-14+3*s,ond=(3*s,.2),ph=w,tete=.9*math.sin(w+.7),ar=vit(CALME),pieces=PJ(244,264))
    if M=='marche':
        d_,*Q=foulee(i,l1,l2,.95,36,16,78);pj={}
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(250,262),Q):y_=CY-l1-l2+d_;pj[o_]=JAMBE[o_]((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=2,ond=(-4+7*co,-.02+.08*abs(s)),ph=w*2,bP=15*co,aP=-12-6*co,bL=8-13*co,aL=-8+5*co,pieces=pj,tete=-1+math.sin(2*w),ar=vit(CALME,1.6,2))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # ses pattes se cabrent, puis les deux du haut passent par-dessus lui et piquent
        LEVE=((112,122),(136,140),(156,168),(172,205));PIQUE=((62,-28),(78,-16),(140,205),(165,235))
        return dict(pen=G(0,-9,-9,12,9,0),x=G(0,-12,-12,14,10,0),bP=G(0,24,24,34,28,0),aP=G(-6,-50,-52,-30,-28,-6),bL=G(8,-6,-6,-34,-26,8),aL=G(-14,-60,-62,-4,-10,-14),tete=G(0,6,6,-8,-6,0),ond=(G(0,8,8,-14,-10,0),G(.2,.06,.04,-.04,.02,.2)),ph=w,v='effort' if 2<=i<=8 else 'calme',
            ar=duo(AR((0,CALME),(3,LEVE),(4,LEVE),(6,PIQUE),(8,PIQUE),(11,CALME))),pieces=PJ(G(244,232,230,214,220,244),G(264,276,278,308,298,264),0,0,0,G(0,6,5,0,0,0)))
    if M=='pouvoir': # il claque des doigts en souriant, ses pattes s'ouvrent en éventail et tirent les fils ; 4-11 en boucle
        z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0;K_=lambda a,b,c:cl([(0,a),(2,b),(4,c)],min(i,4));EV=((84,38),(112,78),(142,118),(168,158));T=duo(cl([(0,sum(CALME,())),(2,sum(((110,170),(132,190),(150,205),(170,225)),())),(4,sum(EV,()))],min(i,4)))
        T=tuple((a+3*math.sin(z+n*.9)*(i>=4),b+8*math.sin(z+n*.9+.6)*(i>=4)) for n,(a,b) in enumerate(T))
        return dict(y=-1.5*s,pen=K_(0,6,-3)+s,bP=K_(0,16,-6)-2*s,aP=K_(-6,-40,-62)-6*s,bL=K_(8,20,-44)+3*s,aL=K_(-14,-6,-44)+7*s,tete=K_(0,6,-5)+s,ond=(K_(0,-5,-8)+7*s,K_(.2,.12,.08)),ph=z,v='pouvoir' if i>=2 else 'calme',ar=T,pieces=PJ(K_(244,242,240),K_(264,268,272)))
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i);PEUR=((150,215),(160,228),(170,240),(186,255))
    return dict(pen=G(0,-13,-8,-1,0),x=G(0,-18,-14,-6,0),ty=G(0,7,6,2,0),tete=G(0,-7,7,3,0),bP=G(0,24,17,6,0),aP=G(-6,-44,-30,-10,-6),bL=G(8,-22,-14,2,8),aL=G(-14,-44,-32,-16,-14),ond=(G(0,12,5,-4,0),G(.2,.05,.08,.16,.2)),ph=w,v='douleur' if 1<=i<=8 else 'calme',ar=duo(AR((0,CALME),(2,PEUR),(5,PEUR),(8,CALME),(11,CALME))),pieces=PJ(G(244,218,224,240,244),G(264,276,274,266,264)))
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(6,7): # l'éclat du coup au bout des pattes
        for n in range(8):b=n*math.pi/4+.3;d=4+(i-6)*5;eclat(im,118+d*math.cos(b),92+d*math.sin(b),((250,246,255),(206,170,240))[n%2],2)
if __name__=='__main__':m.planche(pose,effets,'anansi_planche.png',90)
