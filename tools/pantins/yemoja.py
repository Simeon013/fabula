"""Yemoja, orisha de l'océan : découpage et gestes. Son éventail d'argent (abebe) tient dans la main proche. Écrit yemoja_planche.png."""
from marionnette import *
from scipy.interpolate import CubicSpline
m=Marionnette('atelier/yemoja_dieu.png',(0,0),646,43,(258,664),dict(EP=(224,206),CP=(216,292),MP=(244,412),EL=(300,216),CL=(322,300),ML=(352,372),cou=(258,166),taille=(282,300),pP=(200,560),pL=(320,556)),(320,300),628)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,CHEV=(104,48,26),(54,24,22),(20,18,24)
def eclaire(a): # peau plus profonde, moins orangée ; bleu un peu plus sobre
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>45)&(r>v*1.55)&(v>b*1.05);u=(b>r*1.6)&(b>60);o=a.copy()
    for c,(k,q) in enumerate(((.78,2),(.84,2),(1,12))):o[...,c]=np.where(z,a[...,c]*k+q,np.where(u,a[...,c]*(1,.92,.86)[c]+(6,2,0)[c],a[...,c]))
    return o
m.src=eclaire(m.src);S0=m.src
def decale(dx,dy):return np.roll(np.roll(S0,-dy,0),-dx,1) # la texture prise dx plus à droite, dy plus bas
bras=P((195,292),(196,200),(204,186),(226,170),(246,174),(254,196),(256,212),(246,232),(243,262),(238,282),(238,306),(196,306))
avant=P((194,280),(236,280),(240,316),(242,356),(250,368),(251,390),(266,402),(271,420),(269,440),(256,440),(228,432),(222,424),(222,392),(218,368),(204,334))
p['brasP']=m.sous(m.morceau(bras),m.os((224,206),(216,292),36,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((216,292),(224,330),34,PEAU,OMBRE))
p['mainP']=m.morceau(P((222,390),(250,388),(266,402),(271,420),(269,440),(256,440),(228,432),(222,424)))
# l'éventail : le disque se rapproche de la main (manche court, comme un vrai abebe)
manche=P((204,396),(222,400),(222,416),(204,414))|P((266,420),(312,436),(312,449),(266,435));disq=((X_-378.5)/33)**2+((Y_-434.5)/47.5)**2<1;L0=m.morceau(manche);d_=m.morceau(disq|P((338,444),(352,450),(356,466),(338,462)))
d_=cv2.warpAffine(d_,np.float32([[1,0,-44],[0,1,-16]]),(m.W,m.H));L0=d_+L0*(1-d_[...,3:]);p['armeP']=m.sous(L0,m.os((212,405),(284,431),9,(206,206,216)))
# tête et longues tresses ; derrière le bras, les tresses continuent
tete=P((200,40),(290,14),(300,60),(324,110),(312,156),(282,158),(282,172),(250,166),(238,168),(226,178),(208,204),(198,226),(196,290),(204,330),(214,352),(206,392),(150,392),(138,330),(150,250),(176,160))
p['tete']=m.morceau(tete);p['tete'][((X_-296)/6.5)**2+((Y_-104)/5.)**2<1]=(236,230,224,1);p['tete'][((X_-300)/3.)**2+((Y_-104)/5.)**2<1]=(18,12,16,1);z=P((190,200),(214,176),(236,172),(240,240),(236,300),(226,344),(206,372),(190,350))&(p['tete'][...,3]<.5);t_=decale(-34,0);n_=t_.max(2)<95;p['tete'][z]=(*CHEV,1);p['tete'][z&n_]=np.dstack([t_,np.ones((m.H,m.W))])[z&n_]
buste=P((236,166),(284,166),(304,180),(322,206),(338,216),(346,240),(330,268),(328,318),(238,318),(240,276),(246,240),(254,214),(240,196))
p['buste']=m.morceau(buste&~bras);B=p['buste'];m.peint(B,P((222,178),(256,176),(262,220),(248,250),(238,250),(222,220)),OMBRE);m.peint(B,P((236,240),(262,230),(262,318),(236,318)),(150,160,196))
aL=P((318,306),(328,318),(346,338),(356,358),(372,376),(374,394),(350,392),(340,404),(336,384),(336,356),(326,336),(318,322));p['avL']=m.sous(m.sous(m.morceau(aL),m.os((345,372),(354,396),19,PEAU)),m.os((316,296),(340,348),22,PEAU,OMBRE));p['brasL']=m.os((300,218),(321,300),26,PEAU,OMBRE)
# la robe entière : sous le bras, la main, le manche et le disque, le tissu voisin continue
fr=S0.copy();g=lambda q,n:nd.binary_dilation(q,iterations=n)
for zo,dx,dy in((g(avant|P((204,396),(222,400),(222,416),(204,414)),5)&(X_<275)&(Y_>300),-22,72),(P((262,414),(352,444),(352,468),(262,436)),0,30),(g(disq|aL,5)&(X_>326),0,88)):q=decale(dx,dy);fr[zo]=q[zo]
robe=P((238,286),(328,286),(326,318),(334,346),(350,400),(366,460),(380,520),(396,556),(414,580),(376,606),(362,618),(300,632),(240,638),(180,630),(130,616),(68,556),(120,502),(170,440),(190,392),(206,352),(232,310))
bas=(S0[...,0]>S0[...,2]*1.5)&(Y_>605);robe&=~g(bas,2);fond=m.f.copy();m.f=m.f&~(P((206,352),(238,300),(262,440),(200,440))|P((326,330),(334,346),(366,460),(380,520),(340,480)));p['robe']=m.morceau(robe,fr);m.f=fond
piP=P((130,606),(200,622),(212,640),(228,650),(228,676),(150,676));piL=P((312,618),(358,612),(376,634),(420,650),(420,676),(312,676))
p['piedP']=m.sous(m.morceau(piP&~robe),m.os((214,540),(170,634),30,OMBRE));p['piedL']=m.sous(m.morceau(piL&~robe),m.os((318,540),(338,634),30,PEAU,OMBRE));p['piedP'][...,:3]*=.95
if os.path.exists(f'{D}/atelier/yemoja_robe.png'): # la jupe redessinée d'un seul trait par l'outil, à la place du raccord
    n_=np.array(Image.open(f'{D}/atelier/yemoja_robe.png').convert('RGB').resize((364,364),Image.LANCZOS)).astype(np.float32);q=S0.copy();q[280:644,56:420]=n_;bl_=lambda a:(a[...,2]>a[...,0]*1.8)&(a[...,2]>60)
    t_=bl_(q)&bl_(S0)&(Y_>470)&(Y_<590)&(p['robe'][...,3]>.5);u_=bl_(q)
    for c in range(3):v_=np.linspace(0,100,33);q[...,c]=np.where(u_,np.interp(q[...,c],np.percentile(q[...,c][t_],v_)+np.arange(33)*1e-3,np.percentile(S0[...,c][t_],v_)),q[...,c]) # mêmes bleus que le dessin
    f_=(np.clip((548-Y_)/50,0,1)*np.clip((Y_-314)/8,0,1)*(p['robe'][...,3]>.5)*(~(q.min(2)>150)|((X_>290)&(X_<356))))[...,None];p['robe'][...,:3]=q*f_+p['robe'][...,:3]*(1-f_)
for c_ in('avP','mainP','armeP','avL','brasP'): # restes de tissu bleu autour des mains
    o=p[c_];b_=(o[...,2]>o[...,0]*1.35)&(o[...,2]>45)&(o[...,3]>.5);b_=nd.binary_dilation(b_,iterations=1)&(o[...,:3].max(2)<140)|b_
    if c_=='avL':o[b_]=(*OMBRE,1)
    else:o[b_]=0
def articule(o,G0,A0):
    n=o.copy();n[...,3]*=(Y_<A0[1]+6);n[...,:3]*=(Y_<A0[1]+6)[...,None];b=o.copy();z=Y_>=A0[1]-10;b[...,3]*=z;b[...,:3]*=z[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u)
        E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]]);T=R(an,G0,G[0]-G0[0],G[1]-G0[1])@E;F=R(ang,A0,A[0]-A0[0],A[1]-A0[1])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,T),(b,F)));return c+a*(1-c[...,3:])
    return f
JAMBE=dict(piedP=(articule(p['piedP'],(214,540),(172,640)),640),piedL=(articule(p['piedL'],(318,540),(338,640)),640))
PAS=np.array([(0,54,-2,-12,30),(1,38,0,-3,27),(3,6,0,0,15),(5,-24,-3,5,2),(6,-42,-13,16,-3),(7,-50,-25,24,2),(9,-18,-31,18,26),(11,38,-12,-7,38),(12,54,-2,-12,30)],float)
SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def jambe_marche(o,i,cx):
    f,ay=JAMBE[o];ax,le,an,gx=SPL(i%12);return f((cx+gx,540),(cx+ax,ay+le),an)
VX,VY,VN=175,12,170;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
def propre(a):l,_=nd.label(((a.min(2)>125)&(np.ptp(a,2)<40))|((a[...,2]>a[...,0]*1.5)&(a[...,2]>70)));b=set(np.unique(np.concatenate([l[0],l[:,-1]])))-{0};o=a.copy();o[nd.binary_dilation(np.isin(l,list(b)))]=(18,12,20);return o # enlève le fond, gris ou bleu
def sans_halo(a):
    r,v,b=a[...,0],a[...,1],a[...,2];n=a.shape[0];y,x=np.mgrid[0:n,0:n];q=(x>.56*n)&(y>.40*n)&(y<.66*n);z=q&(b>r*1.02)&(b>70)&(np.ptp(a,2)>14);c=nd.binary_dilation(q&(a.min(2)>165),iterations=1);o=a.copy();o[z]=PEAU;o[c]=(214,240,255);return o
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/yemoja_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();n=eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32));n=propre(n);b_[VY:VY+VN,VX:VX+VN]=sans_halo(n) if v_=='pouvoir' else n
        o=m.morceau(tete,b_);o[z]=p['tete'][z];m.VIS[v_]=o
if 'pouvoir' in m.VIS and os.path.exists(f'{D}/atelier/yemoja_pouvoir.png'): # un œil lumineux, pas une lunette : on retire le halo et on repose l'œil
    V_=m.VIS['pouvoir'];h_=(((X_-284)/17)**2+((Y_-103)/13.)**2<1)&(V_[...,:3].max(2)>40)&~((Y_<95)&(V_[...,:3].max(2)<75));V_[h_,:3]=np.median(V_[112:122,296:302,:3].reshape(-1,3),0)
    V_[((X_-289)/9.5)**2+((Y_-102)/6.5)**2<1]=(120,196,240,1);V_[((X_-289)/7)**2+((Y_-102)/4.3)**2<1]=(214,246,255,1);V_[((X_-290)/4)**2+((Y_-102)/2.8)**2<1]=(246,254,255,1)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-1.4*s,aP=-2+1.6*s,wP=2*s,bL=-2*s,aL=-2*s,ond=4*s,ph=w,tete=.8*math.sin(w+.7))
    if M=='marche':
        d_,*Q=foulee(i,104,100,.85);PJ={} # vrai pas humain, le bassin suit la jambe d'appui
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(256,264),Q):f_,ay=JAMBE[o_];y_=ay-204+d_;PJ[o_]=f_((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=1.5,ond=-10+9*co,ph=w*2,bP=9*co,aP=-8-5*co,wP=-4*co,bL=-13*co,aL=-8-6*co,pieces=PJ,tete=-1+math.sin(2*w))
    g=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # l'éventail passe derrière elle puis balaie l'air : il en part une vague
        return dict(pen=g(0,-7,-3,9,7,0),x=g(0,-10,-4,15,11,0),bP=g(0,-168,-150,-66,-46,0),aP=g(0,-38,-34,-6,-10,0),wP=g(0,4,10,24,14,0),bL=g(0,-20,-14,12,10,0),aL=g(0,-34,-28,-14,-12,0),tete=g(0,4,1,-4,-3,0),ond=g(0,13,4,-20,-14,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,0,2,9,6,0),0,0))
    if M=='pouvoir': # éventail vers le ciel, l'autre main appelle la mer ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-8*L-3*s*L,bP=-96*L-3*s,aP=-40*L+3*s,wP=(26+4*s)*L,bL=-66*L+4*s,aL=-44*L-4*s,tete=-7*L+s,ond=(6+12*s)*L,ph=z,v='pouvoir' if i>=2 else 'calme',L=L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-12,-6,-1,0),x=g(0,-22,-17,-6,0),ty=g(0,7,7,2,0),tete=g(0,-7,7,3,0),bP=g(0,20,14,5,0),aP=g(0,-40,-28,-8,0),wP=g(0,-14,-8,-2,0),bL=g(0,-40,-28,-9,0),aL=g(0,-54,-38,-12,0),ond=g(0,18,8,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and not devant and i in(4,5,6): # l'écume derrière l'éventail
        cx,cy=PX+8,PY-52;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-120,-50),(-84,-10),(-36,18))[i-4];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<54)&(d>54-10*f)
        im[z]=((226,244,255,235),(130,196,240,200),(64,128,204,120))[i-4]
if __name__=='__main__':m.planche(pose,effets,'yemoja_planche.png',64)
