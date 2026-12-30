"""Asase Yaa, la Terre-Mère akan : foulard à feuillage, tresses, robe couleur de terre ourlée de racines, main ouverte qui donne. Découpage et gestes. Écrit asase_planche.png."""
from marionnette import *
CX=262
class Asase(Marionnette):
    def ondule(s,o,k,ph):
        """k = (balancement, serrage) : debout, l'ourlet de racines retombe autour des jambes jointes"""
        k,e=k if isinstance(k,tuple) else (k,.3);y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-330)/270,0,1);d=k*q**1.4+3*np.sin(ph+q*4)*q
        return cv2.remap(o,((x-d-CX)/(1-e*q**1.1)+CX+14*e*q).astype(np.float32),y,cv2.INTER_LINEAR)
m=Asase('atelier/asase_dieu_b.png',(0,0),655,42.5,(CX,681),dict(EP=(208,206),CP=(192,302),MP=(195,400),EL=(294,212),CL=(326,296),ML=(395,284),cou=(252,166),taille=(264,300),pP=(250,640),pL=(274,640)),(330,270),640)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE=(116,50,44),(66,24,34);S0=m.src;m.f|=(np.ptp(S0,2)<24)&(S0.max(2)>118)&(Y_>200);g=lambda q,n:nd.binary_dilation(q,iterations=n)
haut=P((186,232),(188,206),(196,190),(210,182),(224,186),(234,202),(232,220),(227,236),(226,248),(219,276),(210,304),(206,312),(172,312),(174,290),(180,252))
avant=P((172,300),(212,296),(208,320),(206,364),(210,374),(213,392),(219,408),(218,436),(209,437),(207,447),(195,445),(184,438),(170,427),(169,406),(177,392),(174,370),(176,340))
cache=g(haut|avant,4)
# --- la robe et le dos d'un seul tenant : ce que le bras cache est repris de la même ligne du tissu
dos=P((200,184),(226,164),(246,152),(276,152),(280,172),(300,190),(308,206),(320,222),(334,240),(334,252),(326,268),(317,280),(314,302),(222,302),(222,284),(216,262),(204,236),(196,206))
robe=P((222,290),(314,290),(318,350),(330,400),(350,470),(356,528),(374,532),(376,582),(364,610),(346,606),(320,602),(306,622),(286,628),(240,625),(200,616),(186,606),(172,596),(150,592),(138,590),(130,545),(150,512),(174,496),(184,470),(186,440),(188,410),(194,372),(202,338),(212,312))
t=S0.copy();tissu_=robe|(dos&(Y_>212+np.clip(262-X_,0,60)*.75))
for y in range(150,520):
    L=np.where(tissu_[y]&~cache[y]&~m.f[y])[0]
    if not len(L):continue
    a=L.min();O=np.where(tissu_[y]&cache[y]&(X_[y]<a+4))[0]
    for x in O:t[y,x]=S0[y,min(a+6+(a-x)%26,m.W-1)]*(.86-.004*(a-x))
z=dos&~tissu_&cache;t[z]=PEAU;z&=X_<214;t[z]=OMBRE
corps=dos|robe;plein=corps&(~m.f|cache);bord=plein&~nd.binary_erosion(corps,iterations=3)&cache;t[bord]=NOIR
def tissu(z):q=np.zeros((m.H,m.W,4),np.float32);z=z&plein;q[z,:3]=t[z];q[z,3]=1;return q
p['buste']=tissu(dos);p['robe']=tissu(robe)
p['buste']=m.sous(p['buste'],m.os((246,120),(258,180),42,PEAU,OMBRE))
p['brasP']=m.sous(m.morceau(haut),m.os((208,206),(192,302),34,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((192,302),(192,380),29,PEAU,OMBRE))
aL=P((312,262),(326,264),(332,276),(384,272),(386,264),(400,264),(410,252),(428,244),(444,242),(446,250),(434,258),(452,256),(468,252),(474,258),(460,272),(436,288),(405,290),(400,298),(388,296),(360,308),(330,314),(312,312))
p['avL']=m.sous(m.morceau(aL&~(corps&(X_<319))),m.os((326,296),(352,290),30,PEAU));p['brasL']=m.os((294,212),(326,296),33,PEAU,OMBRE)
# --- tête : foulard, feuilles et tresses d'un bloc
tete=P((160,102),(170,84),(186,82),(184,60),(204,40),(230,26),(264,26),(266,10),(276,16),(290,2),(300,24),(322,30),(312,52),(332,60),(322,78),(306,80),(310,100),(320,114),(318,134),(310,154),(290,156),(276,150),(262,146),(260,164),(250,164),(244,148),(236,160),(222,170),(206,180),(200,190),(180,184),(180,168),(190,140),(196,128),(178,128),(180,112))
p['tete']=m.morceau(tete);q_=p['tete'];q_[((X_-295)/6.5)**2+((Y_-103)/4.6)**2<1]=(236,230,224,1);q_[((X_-298)/3.2)**2+((Y_-103)/4.6)**2<1]=(18,12,16,1) # l'œil survit à la réduction
# --- jambes : la jambe avant du dessin ; l'autre est la même dans l'ombre
j=m.morceau(P((314,604),(352,604),(354,622),(366,638),(394,652),(420,660),(418,672),(396,684),(360,680),(322,676),(314,668),(320,640))|P((318,585),(350,585),(352,606),(316,606)))
j=m.sous(j,m.os((330,510),(337,626),36,PEAU,OMBRE));p['piedP']=j;f_=j.copy();f_[...,:3]*=.72;p['piedL']=f_
def articule(o,G0,A0):
    n=o*(Y_<A0[1]+4)[...,None];b=o*(Y_>=A0[1]-14)[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u);E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,R(an,G0,G[0]-G0[0],G[1]-G0[1])@E),(b,R(ang+2,A0,A[0]-A0[0],A[1]-A0[1]))));return c+a*(1-c[...,3:])
    return f
G_,A_=(330,518),(338,638);JAMBE=dict(piedP=articule(p['piedP'],G_,A_),piedL=articule(p['piedL'],G_,A_));l1,l2,HY=124,124,394
def debout(o,x,a=0,y=0,hx=0): # cheville en x, genou légèrement plié vers l'avant
    h=np.array((CX+hx,HY),float);c=np.array((x,638-y),float);v=c-h;d=min(math.hypot(*v),l1+l2-1);u=v/math.hypot(*v);k=math.sqrt(max(0,l1**2-(d/2)**2));n=np.array((u[1],-u[0]));G=h+u*d/2+n*k*(1 if n[0]>0 else -1);return JAMBE[o](G,c,a)
VX,VY,VN=150,0,188;m.VIS={v:p['tete'] for v in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    n_=f'{D}/atelier/asase_{v_}.png'
    if os.path.exists(n_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(n_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);m.VIS[v_]=m.morceau(tete,b_)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w);PJ=lambda xp,xl,ap=0,al=0,yp=0,yl=0,hx=0:dict(piedP=debout('piedP',xp,ap,yp,hx),piedL=debout('piedL',xl,al,yl,hx))
    if M=='repos':return dict(ty=3*s,bP=-1.2*s,aP=1.2*s,bL=6-1.5*s,aL=2+2.5*s,ond=(3*s,.3),ph=w,tete=.8*math.sin(w+.7),pieces=PJ(246,268))
    if M=='marche':
        d_,*Q=foulee(i,l1,l2,.8,44,18,70);pj={}
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(256,268),Q):y_=638-l1-l2+d_;pj[o_]=JAMBE[o_]((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=1.5,ond=(-5+6*co,.02+.08*abs(s)),ph=w*2,bP=13*co,aP=-9-6*co,bL=8-9*co,aL=8+4*co,pieces=pj,tete=-1+math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # elle ramène les mains puis pousse le souffle de la forêt, paume en avant
        return dict(pen=G(0,-7,-7,9,7,0),x=G(0,-10,-10,12,9,0),bP=G(0,26,24,-74,-62,0),aP=G(0,-86,-88,-8,-14,0),bL=G(6,44,42,-30,-22,6),aL=G(2,-78,-78,20,14,2),tete=G(0,4,4,-5,-4,0),ond=(G(0,8,8,-14,-10,0),G(.3,.12,.1,-.02,.06,.3)),ph=w,v='effort' if 2<=i<=8 else 'calme',pieces=PJ(G(246,234,232,216,222,246),G(268,278,280,312,302,268),0,0,0,G(0,6,5,0,0,0)))
    if M=='pouvoir': # ses deux mains descendent vers la terre, puis montent : la forêt les suit ; 4-11 en boucle
        z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0;K_=lambda a,b,c:cl([(0,a),(2,b),(4,c)],min(i,4))
        return dict(y=-1.5*s,pen=K_(0,8,-3)+s,bP=K_(0,-20,-72)-4*s,aP=K_(0,-14,-30)-7*s,bL=K_(6,36,-40)-5*s,aL=K_(2,20,0)-8*s,tete=K_(0,8,-8)+s,ond=(K_(0,-6,-8)+7*s,K_(.3,.2,.16)),ph=z,v='pouvoir' if i>=2 else 'calme',pieces=PJ(K_(246,242,240),K_(268,274,276)))
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=G(0,-13,-8,-1,0),x=G(0,-18,-14,-6,0),ty=G(0,7,6,2,0),tete=G(0,-7,7,3,0),bP=G(0,22,16,6,0),aP=G(0,-40,-28,-8,0),bL=G(6,-26,-18,0,6),aL=G(2,-34,-24,0,2),ond=(G(0,14,6,-4,0),G(.3,.1,.14,.24,.3)),ph=w,v='douleur' if 1<=i<=8 else 'calme',pieces=PJ(G(246,220,226,242,246),G(268,280,278,270,268)))
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(6,7,8): # quelques feuilles quittent sa paume
        for n in range(7):x=108+(i-6)*13+n*3.1;y=92+9*math.sin(n*2.1+i);x,y=int(x),int(y);im[y:y+2,x:x+3]=((126,196,78,255),(76,152,60,255),(240,196,86,255))[n%3]
if __name__=='__main__':m.planche(pose,effets,'asase_planche.png',100)
