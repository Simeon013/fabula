"""Yaa Asantewaa, reine mère d'Ejisu : chemise de guerre batakari couverte d'amulettes, pagne kente, sabre akan. Découpage et gestes. Écrit yaa_planche.png."""
from marionnette import *
class Yaa(Marionnette):
    def ondule(s,o,k,ph):
        """k = (balancement, serrage) : debout, le bas de la jupe retombe autour des jambes jointes"""
        k,e=k if isinstance(k,tuple) else (k,.2);y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-345)/220,0,1);d=k*q**1.4+3*np.sin(ph+q*4)*q
        return cv2.remap(o,((x-d-262)/(1-e*q**.9)+262).astype(np.float32),y,cv2.INTER_LINEAR)
m=Yaa('atelier/yaa_dieu_b.png',(0,0),650,42.5,(262,677),dict(EP=(226,204),CP=(208,322),MP=(236,424),EL=(292,214),CL=(326,326),ML=(372,374),cou=(258,170),taille=(262,330),pP=(250,640),pL=(274,640)),(345,220),668)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,DRAP=(96,46,32),(52,24,22),(74,28,28);S0=m.src;g=lambda q,n:nd.binary_dilation(q,iterations=n);q3=lambda L:P(*[(110+x/3,140+y/3) for x,y in L]) # coordonnées lues sur l'agrandissement x3
manche=q3([(290,160),(340,132),(392,124),(440,158),(472,215),(474,250),(440,372),(424,402),(240,376),(240,330),(262,280),(262,215)])
haut=manche|q3([(246,370),(424,392),(400,418),(372,448),(362,500),(372,570),(360,640),(236,640),(226,560),(228,480),(240,430)])
avant=q3([(228,545),(366,545),(366,600),(366,680),(372,730),(400,772),(424,786),(424,824),(320,826),(300,770),(262,690),(244,640)])
main=q3([(316,818),(424,820),(438,834),(426,880),(402,906),(382,898),(334,884),(318,860)])
garde=q3([(470,734),(494,732),(502,752),(478,820),(448,890),(416,946),(392,944),(386,926),(410,890),(436,820),(456,764)])
lame=q3([(466,818),(560,852),(700,916),(860,994),(960,1056),(1000,1096),(1026,1150),(1032,1184),(980,1172),(800,1096),(660,1022),(520,950),(444,900)])
pommeau=q3([(240,756),(262,748),(320,776),(326,818),(290,808),(246,806)])
cache=g(haut|avant|main,4);arme=g(garde|lame|pommeau,3)
# --- la chemise et le pagne d'un seul tenant : ce que le bras et le sabre cachent est repris du tissu voisin, en suivant ses rayures verticales
corps=q3([(330,96),(372,60),(400,30),(480,80),(560,140),(584,186),(640,250),(652,300),(640,356),(630,420),(630,520),(640,640),(664,760),(692,880),(696,920),(716,1040),(722,1130),(736,1200),(738,1248),(560,1282),(360,1276),(240,1262),(140,1216),(196,1080),(226,950),(206,920),(216,800),(232,640),(246,520),(262,380),(262,240),(280,160)])
libre=corps&~cache&~arme&~m.f;t=S0.copy();trou=corps&~libre
for y in range(150,570):
    o=np.where(trou[y])[0];L=np.where(libre[y])[0]
    if not len(o):continue
    haut_=y<456
    for x in o:
        b=next((z for z in(range(2,120)) if (libre[y-z,x] and (y-z<456)==haut_)),None);c=next((z for z in range(2,120) if y+z<568 and libre[y+z,x] and (y+z<456)==haut_),None)
        k=min([z for z in(b and (b,-1),c and (c,1)) if z],default=None)
        if k:t[y,x]=S0[y+k[1]*k[0],x];continue
        t[y,x]=np.array(DRAP if haut_ else (150,26,24))*(1.25 if (x//7)%3==0 else .92)
z=trou&(np.abs(Y_-(140+530/3))<6);t[z]=(150,92,30);z=trou&(np.abs(np.abs(Y_-(140+530/3))-7)<1.5);t[z]=NOIR # la ceinture continue
ourlet=np.interp(np.arange(m.W),(178,240,297,342),(447,457,462,444))[None];smock=corps&(Y_<ourlet)&~((Y_<206)&P((228,140),(300,140),(304,204),(262,190)))
CUIR,LISERE=(214,158,78),(92,48,24)
def chemise(o,z,amulettes): # coton de guerre rayé, amulettes de cuir et d'or cousues dessus
    k=np.clip((cv2.GaussianBlur(np.where(libre|manche,S0.mean(2),70).astype(np.float32),(0,0),7)-62)/40,-.8,.9);c=np.clip((330-np.abs(X_-270)*1.7)/300,.45,1)
    base=np.where((((X_-(Y_-300)*.04)//13)%2==0)[...,None],(126,36,36),(100,24,31))*(1+.22*k[...,None])*(.62+.38*c[...,None]);o[z]=base[z]
    for x,y,n,or_ in amulettes: # un carré de cuir cousu, sombre en bas ; or_ : fermoir d'or
        dx,dy=X_-x,Y_-y;v=lambda a,b:z&(np.abs(dx)<a)&(np.abs(dy)<b);o[v(n+4,n+4)]=(46,14,18);q=v(n,n);o[q]=(np.array((226,166,66) if or_ else (164,98,54))*(.75+.25*c[...,None]))[q];q=v(n,n)&(dy>n*.25);o[q]*=.72
chemise(t,smock,[(284,232,13,0),(312,274,12,1),(246,268,13,0),(212,288,12,0),(232,362,14,1),(284,366,14,0),(320,392,12,0),(204,408,13,0),(256,418,13,0),(296,420,12,1)])
z=corps&(np.abs(Y_-316)<8);t[z]=NOIR;z=corps&(np.abs(Y_-316)<5);t[z]=(206,146,52);z=smock&(Y_>ourlet-5);t[z]=NOIR
bord=corps&~nd.binary_erosion(corps,iterations=4);t[bord]=NOIR
def tissu(z):q=np.zeros((m.H,m.W,4),np.float32);z=z&corps;q[z,:3]=t[z];q[z,3]=1;return q
p['buste']=tissu(Y_<352);p['robe']=tissu(Y_>=330)
cou=m.morceau(P((232,140),(286,140),(286,160),(304,196),(296,206),(258,186),(228,164)));p['buste']=m.sous(p['buste'],m.sous(cou,m.os((254,140),(258,176),40,PEAU,OMBRE)));cl_=cou[...,3]>.5;p['buste'][cl_]=cou[cl_]
# --- bras, sabre
sb=S0.copy();bm=manche&~nd.binary_erosion(manche,iterations=4);chemise(sb,manche,[(214,216,12,0),(244,224,11,1)]);z=manche&(Y_>250)&(Y_<258);sb[z]=(206,146,52);sb[bm]=NOIR
p['brasP']=m.sous(m.morceau(haut,sb),m.os((226,206),(208,322),44,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((208,322),(232,404),36,PEAU,OMBRE));p['mainP']=m.morceau(main&~garde)
p['armeP']=m.sous(m.morceau(garde|lame|pommeau),m.os((204,403),(256,424),13,(150,104,34)))
b_=p['armeP'][...,3]>.5;b_&=lame&~garde;q_=p['armeP'][b_][:,:3];q_=np.where((q_[:,:1]>q_[:,2:3]*1.12),q_.min(1,keepdims=True)*.9,q_);p['armeP'][b_,:3]=np.clip(q_*1.35+8,0,236) # le fer reste lisible sur le pagne
aL=q3([(632,482),(660,520),(690,566),(740,596),(748,626),(800,636),(846,664),(852,690),(850,736),(800,770),(764,776),(748,740),(716,712),(700,682),(660,664),(622,636),(612,560)]);p['avL']=m.sous(m.morceau(aL&~(corps&(X_<318))),m.os((324,324),(346,344),28,PEAU))
p['brasL']=m.os((292,214),(326,326),34,PEAU,OMBRE);_mL=m.os((292,212),(311,276),44,(122,34,36),(92,24,30));zz=_mL[...,3]>.5;p['brasL'][zz]=_mL[zz]
# --- tête
tete=P((212,60),(222,40),(244,28),(280,26),(306,36),(318,56),(318,84),(326,108),(320,146),(300,148),(284,142),(282,164),(260,172),(236,158),(240,132),(212,110),(206,84));p['tete']=m.morceau(tete)
q_=p['tete'];q_[((X_-303)/7.5)**2+((Y_-97)/4.6)**2<1]=(236,230,224,1);q_[((X_-306)/3.5)**2+((Y_-97)/4.6)**2<1]=(18,12,16,1)
# --- jambes : la jambe avant du dessin, du genou au pied ; l'autre est la même dans l'ombre
j=m.morceau(q3([(552,1284),(702,1258),(712,1340),(740,1440),(770,1484),(860,1494),(944,1480),(954,1504),(930,1550),(860,1582),(770,1612),(676,1612),(666,1580),(664,1480),(630,1400)]))
j=m.sous(j,m.os((300,520),(324,590),42,PEAU,OMBRE));p['piedP']=j;f_=j.copy();f_[...,:3]*=.74;p['piedL']=f_
def articule(o,G0,A0):
    n=o*(Y_<A0[1]+4)[...,None];b=o*(Y_>=A0[1]-14)[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u);E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,R(an,G0,G[0]-G0[0],G[1]-G0[1])@E),(b,R(ang+9,A0,A[0]-A0[0],A[1]-A0[1]))));return c+a*(1-c[...,3:])
    return f
G_,A_=(300,518),(344,634);JAMBE=dict(piedP=articule(p['piedP'],G_,A_),piedL=articule(p['piedL'],G_,A_));l1,l2,HY=124,124,392
def debout(o,x,a=0,y=0,hx=0): # cheville en x, genou légèrement plié vers l'avant
    h=np.array((262+hx,HY),float);c=np.array((x,634-y),float);v=c-h;d=min(math.hypot(*v),l1+l2-1);u=v/math.hypot(*v);k=math.sqrt(max(0,l1**2-(d/2)**2));n=np.array((u[1],-u[0]));G=h+u*d/2+n*k*(1 if n[0]>0 else -1);return JAMBE[o](G,c,a)
VX,VY,VN=165,14,184;m.VIS={v:p['tete'] for v in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    n_=f'{D}/atelier/yaa_{v_}.png'
    if os.path.exists(n_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(n_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);m.VIS[v_]=m.morceau(tete,b_)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w);PJ=lambda xp,xl,ap=0,al=0,yp=0,yl=0,hx=0:dict(piedP=debout('piedP',xp,ap,yp,hx),piedL=debout('piedL',xl,al,yl,hx))
    if M=='repos':return dict(ty=3*s,bP=-1.2*s,aP=1.2*s,wP=16+1.2*s,bL=8-1.5*s,aL=14+1.5*s,ond=(3*s,.2),ph=w,tete=.8*math.sin(w+.7),pieces=PJ(246,268))
    if M=='marche':
        d_,*Q=foulee(i,l1,l2,.95,44,18,70);pj={}
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(256,268),Q):y_=634-l1-l2+d_;pj[o_]=JAMBE[o_]((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=2,ond=(-5+6*co,.02+.08*abs(s)),ph=w*2,bP=12*co,aP=-8-5*co,wP=10-5*co,bL=-16*co,aL=-6+5*co,pieces=pj,tete=-1+math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # le sabre monte au-dessus de la tête puis s'abat
        return dict(pen=G(0,-9,-8,14,11,0),x=G(0,-14,-12,22,16,0),bP=G(0,-168,-164,-58,-44,0),aP=G(0,-34,-36,-6,-10,0),wP=G(16,2,0,24,30,16),bL=G(8,-26,-24,30,24,8),aL=G(14,-40,-38,-24,-18,14),tete=G(0,5,4,-8,-6,0),ond=(G(0,8,6,-14,-10,0),G(.2,.04,.02,-.06,0,.2)),ph=w,v='effort' if 2<=i<=8 else 'calme',pieces=PJ(G(246,226,224,206,214,246),G(268,284,286,334,322,268),G(0,0,0,8,6,0),0,0,G(0,10,8,0,0,0)))
    if M=='pouvoir': # sabre dressé vers le ciel, l'autre poing appelle ses guerriers ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0
        return dict(y=-2*s,pen=-3*L+s,bP=-122*L-4*s,aP=-28*L+2*s,wP=16+38*L+3*s,bL=8-78*L-6*s,aL=14-62*L-9*s,tete=-6*L+s,ond=((-10+8*s)*L,.2-.24*L),ph=z,v='pouvoir' if i>=2 else 'effort' if i else 'calme',pieces=PJ(246-10*L,268+12*L))
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=G(0,-13,-8,-1,0),x=G(0,-20,-16,-6,0),ty=G(0,7,6,2,0),tete=G(0,-7,7,3,0),bP=G(0,22,16,6,0),aP=G(0,-40,-28,-8,0),wP=G(16,34,28,20,16),bL=G(8,-38,-26,0,8),aL=G(14,-46,-32,0,14),ond=(G(0,14,6,-4,0),G(.2,.02,.06,.16,.2)),ph=w,v='douleur' if 1<=i<=8 else 'calme',pieces=PJ(G(246,220,226,242,246),G(268,280,278,270,268)))
def pointe(q): # bout du sabre, dans la case
    q={**POSE,**q};J=m.J;A=m.B@R(0,(0,0),q['x'],q['y'])@R(q['pen'],J['taille'],0,q['ty'])@R(q['bP'],J['EP'])@R(q['aP'],J['CP'])@R(q['wP'],J['MP']);return[(A@(*k,1))[:2]/K for k in((448,528),(330,470))]
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(6,7): # la trace du sabre, sur le chemin exact de sa pointe
        L=[pointe(pose(M,t)) for t in np.linspace(*((4.6,6) if i==6 else (5.6,6.6)),14)];n=len(L)-1;z=np.zeros((C,C),np.uint8)
        T=[a for a,_ in L]+[a+(b-a)*.42*j/n for j,(a,b) in reversed(list(enumerate(L)))];cv2.fillPoly(z,[np.array(T).round().astype(np.int32)],1);z=(z>0)&(im[...,3]==0);im[z]=(246,232,200,215 if i==6 else 120)
if __name__=='__main__':m.planche(pose,effets,'yaa_planche.png',64)
