"""Ogun, orisha du fer et de la forge : découpage, gestes et effets. Écrit ogun_planche.png."""
from marionnette import *
from scipy.interpolate import CubicSpline
m=Marionnette('ogun_corps3.png' if os.path.exists(f'{D}/ogun_corps3.png') else 'ogun_corps2.png',(0,0),655,43,(262,668),dict(EP=(186,214),CP=(160,302),MP=(176,418),EL=(306,216),CL=(338,308),ML=(366,415),cou=(256,152),taille=(270,335),pP=(170,560),pL=(320,556)),(365,240),644)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,BOIS=(98,52,34),(58,32,26),(62,44,38)
def eclaire(a): # la peau, très foncée, garde son modelé une fois réduite
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>40)&(r>v*1.3)&(r<v*2.6)&(v>=b*.95)&(r<150)&~P((200,318),(345,318),(345,470),(280,500),(225,445));o=a.copy()
    for c in range(3):o[...,c]=np.where(z,a[...,c]*1.18,a[...,c])
    return o
m.src=eclaire(m.src);B0=np.array(Image.open(f'{D}/ogun_base.png').convert('RGB')).astype(np.float32)
vert=(m.src[...,1]>m.src[...,0]*1.12)&(m.src[...,1]>m.src[...,2]*1.1)
tete=P((180,85),(215,10),(325,10),(345,95),(338,165),(300,165),(290,150),(280,152),(262,158),(244,146),(230,132),(214,142),(190,142))
p['tete']=m.morceau(tete)
# manteau de palmes proche : il couvre l'épaule
z0=P((128,240),(128,180),(162,158),(180,160),(206,162),(232,182),(256,196),(256,238),(236,236),(212,232),(170,232),(140,234));pal=nd.binary_closing(vert&z0,iterations=2)&z0;p['cape']=m.morceau(nd.binary_dilation(pal,iterations=3)&z0)
bras=P((134,222),(150,196),(166,170),(206,166),(222,200),(222,228),(214,250),(202,286),(186,300),(186,322),(130,322),(132,290),(140,262))
p['brasP']=m.sous(m.morceau(bras),m.os((186,214),(161,300),44,PEAU,OMBRE))
avant=P((124,308),(186,308),(192,330),(188,384),(204,402),(208,420),(207,432),(196,440),(192,456),(142,456),(140,396),(128,350));poing=P((142,386),(188,384),(204,402),(208,420),(207,430),(195,436),(192,456),(142,456))
p['avP']=m.morceau(avant);p['mainP']=m.morceau(poing)
bl=P((186,452),(196,430),(211,422),(345,540),(349,556),(348,616),(332,608));g=B0;fer=bl&((np.ptp(g,2)<30)|P((190,448),(196,428),(216,424),(206,452)))&(np.abs(g-m.src).max(2)>12)|(bl&nd.binary_dilation(bl&(np.ptp(g,2)<24)&(g.max(2)>45),iterations=3)&(g.max(2)<60))
fer=nd.binary_fill_holes(nd.binary_opening(fer));l_,n_=nd.label(fer);fer=l_==1+np.argmax(nd.sum(fer,l_,range(1,n_+1)))
L0=np.zeros((m.H,m.W,4),np.float32);L0[...,3]=fer;L0[...,:3]=g*fer[...,None];bout=P((120,382),(147,382),(147,424),(120,424))&(np.abs(g-g[330,420]).max(2)>40);L0[bout]=np.dstack([g,np.ones(g.shape[:2],np.float32)])[bout]
p['armeP']=m.sous(L0,m.os((146,402),(200,438),17,BOIS))
aL=P((338,312),(352,312),(372,382),(374,394),(392,418),(388,436),(366,446),(346,436),(344,396),(338,396),(338,350))
p['avL']=m.sous(m.morceau(aL),m.os((330,316),(352,384),30,(92,98,110)));p['brasL']=m.os((306,218),(337,308),40,PEAU,OMBRE)
bu=P((160,232),(150,196),(162,156),(226,132),(240,100),(282,110),(292,164),(306,160),(340,196),(340,238),(330,250),(332,300),(346,330),(205,335),(208,312),(216,302),(203,286),(214,250),(218,228))
p['buste']=m.morceau(bu&~tete);m.peint(p['buste'],P((240,160),(228,134),(244,108),(282,112),(290,160)),OMBRE);m.peint(p['buste'],P((166,190),(190,166),(222,168),(222,240),(206,280),(176,262)),OMBRE)
robe=P((206,316),(346,316),(346,340),(338,345),(340,400),(352,460),(356,592),(330,600),(312,602),(300,622),(190,622),(192,604),(200,588),(186,592),(178,578),(150,582),(140,545),(182,486),(188,452),(192,436),(206,430),(206,412),(190,394),(190,368),(206,345))&~aL
robe&=~((m.src[...,0]>m.src[...,1]*1.3)&(Y_>578));p['robe']=m.morceau(robe)
piP=P((122,690),(122,600),(158,572),(196,572),(190,600),(188,625),(240,650),(240,690));piL=P((300,690),(306,600),(318,586),(345,586),(352,618),(430,636),(430,690))
p['piedP']=m.sous(m.morceau(piP&~robe),m.os((196,505),(170,606),38,OMBRE));p['piedL']=m.sous(m.morceau(piL&~robe),m.os((308,505),(328,606),34,PEAU,OMBRE));p['piedL'][...,:3]*=.9
def articule(o,G0,A0):
    n=o.copy();n[...,3]*=(Y_<A0[1]+6);n[...,:3]*=(Y_<A0[1]+6)[...,None];b=o.copy();z=Y_>=A0[1]-10;b[...,3]*=z;b[...,:3]*=z[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u)
        E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]]);T=R(an,G0,G[0]-G0[0],G[1]-G0[1])@E;F=R(ang,A0,A[0]-A0[0],A[1]-A0[1])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,T),(b,F)));return c+a*(1-c[...,3:])
    return f
JAMBE=dict(piedP=(articule(p['piedP'],(196,508),(160,628)),628),piedL=(articule(p['piedL'],(308,508),(326,622)),622))
PAS=np.array([(0,58,-2,-16,40),(1,42,0,-3,36),(3,8,0,0,20),(5,-26,-3,5,2),(6,-44,-15,18,-4),(7,-54,-30,27,2),(9,-20,-38,20,34),(11,42,-14,-8,50),(12,58,-2,-16,40)],float)
SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def debout(e):
    """jambes de repos (e=0 : pieds rapprochés) qui s'écartent jusqu'au pas du dessin (e=1)"""
    j=lambda o,H,A,hx,ax:JAMBE[o][0]((hx+(H[0]-hx)*e,H[1]),(ax+(A[0]-ax)*e,A[1]),0)
    return dict(piedP=j('piedP',(196, 508),(160, 628),236,216),piedL=j('piedL',(308, 508),(326, 622),256,272))
def jambe_marche(o,i,cx):
    f,ay=JAMBE[o];ax,le,an,gx=SPL(i%12);return f((cx+gx,508),(cx+ax,ay+le),an)
m.visages('ogun',tete,(175,0,175))
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/ogun_{v_}.png'
    if os.path.exists(f_):b_=m.src.copy();b_[0:175,175:350]=np.array(Image.open(f_).convert('RGB').resize((175,175),Image.LANCZOS)).astype(np.float32);m.VIS[v_]=m.morceau(tete,eclaire(b_))
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(pieces=debout(0),ty=3.5*s,bP=-1.5*s,aP=1.5*s,wP=1.2*s,bL=-1.5*s,aL=-1.5*s,ond=2*s,ph=w,tete=.6*math.sin(w+.6))
    if M=='marche':
        d_,*Q=foulee(i,100,122,1.12);PJ={} # vrai pas humain, le bassin suit la jambe d'appui
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(242,250),Q):f_,ay=JAMBE[o_];y_=ay-222+d_;PJ[o_]=f_((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=3,ond=-5+8*co,ph=w*2,bP=9*co,aP=-8-5*co,wP=6,bL=-12*co,aL=-14-6*co,pieces=PJ,tete=-2)
    if M=='attaque': # la machette monte derrière la tête, puis s'abat devant lui, tranchant en avant
        g=lambda *L:cl(list(zip((0,3,4,5,6,8,11),L)),i)
        return dict(pieces=debout(g(0,.7,1,1,1,.8,0)),pen=g(0,-10,-10,8,16,14,0),x=g(0,-14,-12,26,36,30,0),bP=g(0,-142,-146,-104,-62,-44,0),aP=g(0,-62,-66,-14,-8,-8,0),wP=g(0,-18,-22,14,34,30,0),bL=g(0,-46,-48,14,34,28,0),aL=g(0,-34,-34,-20,-12,-14,0),tete=g(0,4,4,-5,-8,-6,0),ond=g(0,12,13,-20,-24,-16,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,-2,-2,14,18,14,0),0,0),pP=(g(0,2,2,-12,-16,-12,0),0,0))
    if M=='pouvoir': # machette dressée vers le ciel ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(pieces=debout(.9*L),y=-8*L-3*s*(i>=4),bP=-192*L-2*s,aP=-14*L+2*s,wP=88*L,bL=-22*L+2*s,aL=-34*L,tete=-7*L,ond=10*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(-10*L,0,0),pL=(12*L,0,0),L=L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pieces=debout(g(0,.6,.5,.2,0)),pen=g(0,-13,-7,-1,0),x=g(0,-24,-20,-8,0),ty=g(0,8,8,3,0),tete=g(0,-8,8,4,0),bP=g(0,16,12,4,0),aP=g(0,-20,-14,-4,0),wP=g(0,-14,-10,-4,0),bL=g(0,-40,-30,-10,0),aL=g(0,-50,-36,-12,0),ond=g(0,20,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0),pL=(g(0,2,1,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and not devant and i in(5,6,7): # la trace de la machette
        cx,cy=PX+10,PY-50;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-120,-22),(-62,24),(-6,46))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<56)&(d>56-12*f)
        im[z]=((255,236,206,235),(255,196,120,200),(226,124,58,120))[i-5]
if __name__=='__main__':m.planche(pose,effets,'ogun_planche.png')
