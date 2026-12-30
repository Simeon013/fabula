"""Oya, orisha des vents et des tempêtes : découpage et gestes. L'épée est dans la main du côté de l'ennemi. Écrit oya_planche.png."""
from marionnette import *
from scipy.interpolate import CubicSpline
m=Marionnette('atelier/oya_dieu.png',(0,0),660,42.5,(262,676),dict(EP=(206,224),CP=(192,314),MP=(206,418),EL=(286,226),CL=(303,322),ML=(334,430),cou=(240,172),taille=(256,332),pP=(200,540),pL=(300,540)),(350,235),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,VIN,NUIT=(122,64,38),(64,34,28),(84,14,34),(46,18,44)
def eclaire(a):
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>45)&(v>r*.42)&(v<r*.68)&(b<v)&(r<150);o=a.copy()
    for c in range(3):o[...,c]=np.where(z,a[...,c]*1.06,a[...,c])
    t=(r>v*1.12)&(b>v*1.05)&(r<170)|((b>v)&(b>r*.9)&(np.ptp(a,2)>9)&(r<120)) # le tissu, trop sombre une fois réduit
    for c in range(3):o[...,c]=np.where(t&~z&((Y_>180) if a.shape[0]==m.H else False),np.minimum(a[...,c]*1.38+4,255),o[...,c])
    return o
m.src=eclaire(m.src);S0=m.src
tete=P((140,175),(140,10),(330,10),(330,130),(306,172),(266,166),(264,184),(222,184),(218,172),(196,180))
p['tete']=m.morceau(tete)
p['tete'][((X_-285)/6.5)**2+((Y_-118)/5.)**2<1]=(236,226,214,1);p['tete'][((X_-289)/3.)**2+((Y_-118)/5.)**2<1]=(20,12,14,1) # l'œil, assez grand pour survivre à la réduction
bras=P((172,330),(160,300),(170,240),(172,205),(192,184),(212,186),(228,206),(232,226),(222,240),(222,262),(219,282),(210,306),(212,330))
p['brasP']=m.sous(m.morceau(bras),m.os((206,224),(192,312),34,PEAU,OMBRE))
avant=P((166,300),(204,304),(213,322),(216,372),(221,404),(238,428),(239,448),(234,458),(196,458),(189,440),(188,412),(180,376),(170,345))
p['avP']=m.sous(m.morceau(avant),m.os((192,314),(196,350),32,PEAU,OMBRE))
# l'épée de cuivre, sa garde et sa poignée
ep=P((322,458),(338,440),(366,412),(380,412),(378,426),(356,444),(400,482),(470,552),(462,560),(436,554),(396,528),(332,472),(322,470))|P((308,410),(322,410),(338,428),(342,440),(328,460),(316,440))
aL=P((299,314),(312,316),(330,356),(344,388),(342,400),(354,424),(350,436),(340,440),(326,428),(318,400),(312,392),(300,350))
p['armeL']=m.sous(m.morceau(ep),m.os((324,424),(340,444),13,(40,32,48)));p['avL']=m.sous(m.morceau(aL&~P((322,458),(338,440),(366,412),(380,412),(378,426),(356,444))),m.os((304,322),(337,424),25,PEAU,OMBRE))
p['brasL']=m.os((286,228),(303,322),31,PEAU,OMBRE)
buste=P((196,186),(226,166),(262,166),(268,182),(286,188),(304,218),(318,240),(314,262),(304,290),(304,350),(206,336),(212,300),(219,282),(222,240))
p['buste']=m.morceau(buste&~tete&~bras);B=p['buste'];m.peint(B,P((214,196),(226,168),(262,166),(264,190)),OMBRE);m.peint(B,P((182,214),(200,190),(232,190),(232,250),(222,268),(196,262)),OMBRE);m.peint(B,P((204,250),(236,244),(236,340),(208,336)),NUIT)
# la jupe : ce que le bras cache est repris du tissu voisin
fr=S0.copy();cache=nd.binary_dilation(bras|avant,iterations=4)&P((206,312),(246,330),(246,470),(170,470),(170,356))
de=np.roll(S0,-52,1);fr[cache]=de[cache]*.82
peau=(S0[...,0]>42)&(S0[...,1]>S0[...,0]*.42)&(S0[...,1]<S0[...,0]*.7)&(S0[...,2]<S0[...,1])
robe=P((206,312),(268,330),(302,334),(304,360),(322,440),(334,480),(342,548),(326,556),(318,500),(306,540),(298,582),(270,590),(200,590),(110,570),(100,500),(150,470),(140,430),(130,392),(172,352))
bas=nd.binary_opening(peau&(Y_>478)&robe,iterations=2);bas=nd.binary_dilation(bas,iterations=2)&(P((294,470),(324,470),(328,600),(276,600),(284,540))|P((130,600),(150,540),(186,516),(214,560),(196,584),(186,600)))
robe&=~bas&~nd.binary_dilation((S0.min(2)>105)&(Y_>300),iterations=3);p['robe']=m.morceau(robe,fr)
piP=P((104,690),(104,640),(130,600),(148,540),(190,510),(222,560),(200,590),(176,640),(220,656),(220,690));piL=P((306,690),(310,630),(276,580),(284,530),(300,470),(326,480),(330,560),(346,630),(424,646),(424,690))
rP=m.os((206,500),(160,620),44,OMBRE);p['piedP']=m.sous(m.morceau(piP&(~robe|bas)),rP);rL=m.os((300,480),(326,625),36,PEAU,OMBRE);p['piedL']=m.sous(m.morceau(piL&(~robe|bas)),rL)
def articule(o,G0,A0):
    n=o.copy();n[...,3]*=(Y_<A0[1]+6);n[...,:3]*=(Y_<A0[1]+6)[...,None];b=o.copy();z=Y_>=A0[1]-10;b[...,3]*=z;b[...,:3]*=z[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u)
        E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]]);T=R(an,G0,G[0]-G0[0],G[1]-G0[1])@E;F=R(ang,A0,A[0]-A0[0],A[1]-A0[1])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,T),(b,F)));return c+a*(1-c[...,3:])
    return f
JAMBE=dict(piedP=(articule(p['piedP'],(206,500),(150,640)),640),piedL=(articule(p['piedL'],(300,500),(330,642)),642))
PAS=np.array([(0,62,-2,-15,38),(1,44,0,-3,34),(3,8,0,0,19),(5,-28,-3,5,2),(6,-48,-15,18,-4),(7,-58,-30,27,2),(9,-22,-38,20,33),(11,44,-14,-8,48),(12,62,-2,-15,38)],float)
SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def debout(e):
    """jambes de repos (e=0 : pieds rapprochés) qui s'écartent jusqu'au pas du dessin (e=1)"""
    j=lambda o,H,A,hx,ax:JAMBE[o][0]((hx+(H[0]-hx)*e,H[1]),(ax+(A[0]-ax)*e,A[1]),0)
    return dict(piedP=j('piedP',(206, 500),(150, 640),246,228),piedL=j('piedL',(300, 500),(330, 642),264,272))
def jambe_marche(o,i,cx):
    f,ay=JAMBE[o];ax,le,an,gx=SPL(i%12);return f((cx+gx,500),(cx+ax,ay+le),an)
VX,VY,VN=145,15,190;
def sans_halo(a): # à petite taille le halo violet faisait des lunettes : on ne garde que l'éclat des yeux
    r,v,b=a[...,0],a[...,1],a[...,2];z=(b>v*1.35)&(b>60)&(Y_[:a.shape[0],:a.shape[1]]<150);coeur=nd.binary_dilation(a.min(2)>150,iterations=3)&z;o=a.copy();k=np.clip(v/70,.35,1)[...,None];o[z]=(np.array(PEAU)*k)[z];o[coeur]=(232,160,255);return o
m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/oya_{v_}.png'
    if os.path.exists(f_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=(sans_halo if v_=='pouvoir' else lambda a:a)(eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32)));m.VIS[v_]=m.morceau(tete,b_)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(pieces=debout(0),ty=3*s,bP=-1.6*s,aP=2*s,bL=-2*s,aL=-1.5*s,wL=1.5*s,ond=5*s,ph=w,tete=.9*math.sin(w+.7))
    if M=='marche':
        d_,*Q=foulee(i,104,140,1.12);PJ={} # vrai pas humain, le bassin suit la jambe d'appui
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(246,256),Q):f_,ay=JAMBE[o_];y_=ay-244+d_;PJ[o_]=f_((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=3,ond=-10+10*co,ph=w*2,bP=14*co,aP=-10-7*co,bL=-9*co,aL=-8-5*co,wL=4,pieces=PJ,tete=-1.5)
    g=lambda *L:cl(list(zip((0,3,4,5,6,8,11),L)),i)
    if M=='attaque': # elle lève l'épée, fend l'air devant elle et la jupe suit
        return dict(pieces=debout(g(0,.7,1,1,1,.8,0)),pen=g(0,-9,-10,6,13,11,0),x=g(0,-13,-13,20,32,26,0),bL=g(0,-138,-142,-96,-52,-42,0),aL=g(0,-34,-36,-12,-6,-8,0),wL=g(0,10,8,10,6,4,0),bP=g(0,20,22,34,42,32,0),aP=g(0,-30,-30,-26,-20,-16,0),tete=g(0,5,5,-3,-7,-5,0),ond=g(0,16,17,-20,-28,-18,0),ph=w,v='effort' if 2<=i<=8 else 'calme',avant=int(5<=i<=9),pL=(g(0,-2,-2,12,16,12,0),0,0),pP=(g(0,2,2,-10,-14,-10,0),0,0))
    if M=='pouvoir': # l'épée appelle le vent ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(pieces=debout(.2*L),y=-1.5*s*L,pen=-3*L+.8*s,bL=-146*L-3*s,aL=-22*L+2*s,wL=34*L+2*s,bP=13*L+2*s,aP=-20*L-2*s,tete=-6*L+s,ond=(13+13*s)*L,ph=2*z,v='pouvoir' if i>=2 else 'calme',L=L) # droite et calme : seul le vent bouge
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pieces=debout(g(0,.6,.5,.2,0)),pen=g(0,-13,-7,-1,0),x=g(0,-23,-18,-7,0),ty=g(0,8,8,3,0),tete=g(0,-9,8,4,0),bP=g(0,24,18,6,0),aP=g(0,-44,-32,-10,0),bL=g(0,-24,-16,-5,0),aL=g(0,-26,-18,-6,0),wL=g(0,16,10,3,0),ond=g(0,20,9,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and not devant and i in(5,6,7): # la trace de l'épée, couleur de vent
        cx,cy=PX+12,PY-52;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-105,-28),(-60,20),(-8,40))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<58)&(d>58-11*f)
        im[z]=((246,224,255,235),(206,160,232,200),(134,88,168,120))[i-5]
if __name__=='__main__':m.planche(pose,effets,'oya_planche.png',64)
