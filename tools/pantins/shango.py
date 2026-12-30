"""Shango, orisha du tonnerre, roi d'Oyo : découpage, gestes et effets. Écrit shango_planche.png."""
from marionnette import *
m=Marionnette('shango_base.png',(0,0),672,42,(262,676),dict(EP=(170,208),CP=(130,302),MP=(126,222),EL=(308,213),CL=(330,273),cou=(246,166),taille=(256,335),pP=(186,560),pL=(306,556)),(360,215))
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W]
d=np.abs(m.src-np.median(m.src[:6].reshape(-1,3),0)).max(2);l,_=nd.label((d<26)&(m.src.max(2)-m.src.min(2)<16));m.f=np.isin(l,list(set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0})) # le pagne blanc n'est pas du fond
m.f|=P((140,205),(147,205),(147,238),(140,238))&(d<40)
def eclaire(a): # la peau, très foncée, garde son modelé une fois réduite
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>38)&(r>v*1.25)&(r<v*2.3)&(v>=b)&(r<135)&~((X_<150)&(Y_<197))&~P((190,316),(320,316),(350,560),(330,560),(280,500),(275,590),(150,590),(150,480));k=np.where(P((255,78),(304,78),(312,140),(262,142)),1.42,1.2);o=a.copy()
    for c in range(3):o[...,c]=np.where(z,a[...,c]*k,a[...,c])
    return o
def tresses(a):
    """les tresses du dessin sont presque noires : leurs reflets sont renforcés, torsade par torsade, pour rester des tresses une fois réduites"""
    z=P((205,100),(233,103),(226,128),(228,150),(222,172),(216,184),(172,184),(181,150),(198,112))&(a.max(2)<75);o=a.copy();y,x=Y_.astype(float),X_.astype(float);u=(x-205)*.86+(y-100)*.51;v=-(x-205)*.51+(y-100)*.86
    w=np.sin(u*2*np.pi/13);b=w>.25;n=b&(np.sin(v*2*np.pi/11+u*.5)>-.35);o[z&~b]=(9,8,12);o[z&b]=(28,21,22);o[z&n]=(64,49,45);return o
m.src=tresses(eclaire(m.src));PEAU,OMBRE,BOIS=(104,60,36),(62,36,24),(120,62,36)
tete=P((172,185),(183,181),(196,176),(212,170),(217,175),(218,198),(227,198),(228,180),(221,161),(233,143),(243,148),(256,142),(262,160),(267,170),(277,176),(303,178),(310,157),(305,120),(302,77),(288,48),(281,23),(262,14),(238,14),(211,33),(212,51),(215,57),(206,75),(206,105),(196,117),(189,129),(180,137))
p['tete']=m.morceau(tete)
poing=P((102,199),(118,196),(140,196),(141,193),(152,195),(151,213),(142,215),(141,243),(125,249),(108,249),(101,230))
manche=P((122,192),(142,192),(140,260),(133,326),(140,335),(136,362),(106,362),(106,335),(114,326),(118,260))
hache=P((70,38),(184,38),(184,132),(146,132),(141,197),(118,197),(118,132),(70,132))
avant=P((102,236),(140,236),(138,268),(146,277),(151,296),(148,313),(140,325),(110,325),(95,302),(95,280),(100,262))
bras=P((146,206),(152,198),(165,190),(184,184),(196,194),(190,215),(184,230),(184,266),(172,280),(160,306),(140,325),(126,325),(130,290),(142,276),(139,256),(141,236))
src2=cv2.inpaint(np.clip(m.src,0,255).astype(np.uint8),((manche&P((95,247),(151,247),(151,322),(95,322)))*255).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32)
p['avP']=m.morceau(avant,src2);p['mainP']=m.morceau(poing)
p['armeP']=m.sous(m.sous(m.morceau(hache),m.morceau(manche&(Y_>247))),m.os((131,190),(127,260),13,BOIS))
p['brasP']=m.sous(m.morceau(bras&~avant&~poing),m.os((164,232),(133,298),34,PEAU,OMBRE))
bL=P((312,200),(321,206),(322,221),(335,222),(334,238),(343,249),(347,258),(338,284),(322,294),(306,284),(304,256),(317,240),(314,224));aL=P((345,250),(395,262),(400,256),(440,252),(492,264),(492,296),(470,308),(410,305),(400,307),(340,307),(320,293),(334,272))
p['brasL']=m.sous(m.morceau(bL&~aL),m.os((306,218),(328,272),32,PEAU,OMBRE));p['avL']=m.sous(m.morceau(aL),m.os((331,273),(350,279),32,PEAU))
jambe=P((284,470),(292,487),(303,517),(323,545),(330,556),(330,600),(334,640),(386,668),(384,688),(280,674),(282,620),(287,598),(273,570),(278,533))
# les deux vrais pieds du dessin : le proche est posé de trois quarts, le lointain de profil et dans l'ombre
proche=P((160,572),(222,572),(222,588),(208,620),(208,646),(232,672),(232,690),(150,690),(150,660),(158,640),(164,630))
p['piedP']=m.sous(m.morceau(proche),m.os((188,520),(186,600),42,PEAU,OMBRE))
p['piedL']=m.sous(m.morceau(jambe&(Y_>500)),m.os((302,510),(306,606),36,OMBRE));p['piedL'][...,:3]*=.86
# jambes articulées pour la marche : tibia (genou -> cheville) et pied (qui tourne à la cheville), tirés du dessin
from scipy.interpolate import CubicSpline
def articule(o,G0,A0):
    n=o.copy();n[...,3]*=(Y_<A0[1]+6);n[...,:3]*=(Y_<A0[1]+6)[...,None];b=o.copy();z=Y_>=A0[1]-10;b[...,3]*=z;b[...,:3]*=z[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u)
        E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]]);T=R(an,G0,G[0]-G0[0],G[1]-G0[1])@E;F=R(ang,A0,A[0]-A0[0],A[1]-A0[1])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,T),(b,F)));return c+a*(1-c[...,3:])
    return f
JAMBE=dict(piedP=(articule(p['piedP'],(187,510),(184,636)),636),piedL=(articule(p['piedL'],(302,504),(307,629)),629))
# un pas : (image, cheville x, cheville levée, angle du pied, genou x), x compté depuis le milieu du corps
PAS=np.array([(0,58,-2,-16,40),(1,42,0,-3,36),(3,8,0,0,20),(5,-26,-3,5,2),(6,-44,-15,18,-4),(7,-54,-30,27,2),(9,-20,-38,20,34),(11,42,-14,-8,50),(12,58,-2,-16,40)],float)
SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def jambe_marche(o,i,cx):
    f,ay=JAMBE[o];ax,le,an,gx=SPL(i%12);return f((cx+gx,508),(cx+ax,ay+le),an)
robe=P((198,317),(308,317),(311,348),(321,370),(336,407),(338,433),(348,483),(346,557),(335,557),(323,546),(303,518),(292,488),(288,460),(284,470),(278,533),(276,567),(250,583),(220,589),(217,581),(160,579),(151,567),(155,533),(160,507),(163,480),(170,447),(170,420),(179,393),(184,360),(195,343))
p['robe']=m.morceau(robe)
bu=P((184,184),(210,165),(225,150),(232,138),(285,160),(300,181),(313,187),(323,208),(320,236),(306,256),(307,325),(199,325),(203,298),(195,282),(184,262),(184,230),(196,194))
p['buste']=m.morceau(bu&~tete);m.peint(p['buste'],P((186,190),(214,166),(226,140),(286,140),(292,186),(230,212)),OMBRE);m.peint(p['buste'],P((186,190),(200,186),(196,240),(186,262)),OMBRE)
m.visages('shango',tete,(160,0,180))
for v_ in('douleur','pouvoir','effort'): # mêmes retouches de peau et de tresses que le dessin de base
    if os.path.exists(f'shango_visage_{v_}.png'):b_=m.src.copy();b_[0:180,160:340]=np.array(Image.open(f'shango_visage_{v_}.png').convert('RGB').resize((180,180),Image.LANCZOS)).astype(np.float32);m.VIS[v_]=m.morceau(tete,tresses(eclaire(b_)))
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3.5*s,bP=-1.5*s,aP=1.5*s,bL=20-1.8*s,aL=40-1.2*s,ond=2*s,ph=w,tete=.6*math.sin(w+.6))
    if M=='marche':
        d_,*Q=foulee(i,100,128,1.12);PJ={} # vrai pas humain, le bassin suit la jambe d'appui
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(248,254),Q):f_,ay=JAMBE[o_];y_=ay-228+d_;PJ[o_]=f_((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=4,ond=-6+9*co,ph=w*2,bP=7*co,aP=-6*co,wP=4,bL=20-14*co,aL=28-6*co,pieces=PJ,tete=-2)
    if M=='attaque': # la hache passe derrière la tête puis s'abat devant lui
        g=lambda *L:cl(list(zip((0,3,4,5,6,8,11),L)),i)
        return dict(pen=g(0,-11,-10,9,16,14,0),x=g(0,-16,-14,24,34,28,0),bP=g(0,96,104,214,248,256,360),aP=g(0,-104,-104,-138,-146,-138,0),wP=g(0,-26,-34,-4,12,6,-360),bL=g(20,-8,-10,40,58,50,20),aL=g(40,-6,-8,40,46,44,40),tete=g(0,5,5,-5,-8,-6,0),ond=g(0,13,14,-22,-26,-16,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,-2,-2,16,20,16,0),0,0),pP=(g(0,2,2,-16,-20,-14,0),0,0))
    if M=='pouvoir': # hache tendue vers le ciel, la foudre y descend ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-8*L-3*s*(i>=4),bP=140*L+2*s,aP=-134*L-2*s,wP=6*L,bL=20-30*L+3*s,aL=40-52*L,tete=-7*L,ond=10*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(-14*L,0,0),pL=(14*L,0,0),L=L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-13,-7,-1,0),x=g(0,-24,-20,-8,0),ty=g(0,8,8,3,0),tete=g(0,-8,8,4,0),bP=g(0,-14,-10,-4,0),aP=g(0,24,16,6,0),wP=g(0,-20,-12,-4,0),bL=g(20,-14,-6,12,20),aL=g(40,-50,-36,20,40),ond=g(0,22,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0),pL=(g(0,2,1,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and not devant and i in(5,6,7): # la trace de la hache
        cx,cy=PX+2,PY-54;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-128,-24),(-66,20),(-8,44))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<45)&(d>45-12*f)
        im[z]=((255,240,200,235),(255,214,130,200),(236,150,70,120))[i-5]
if __name__=='__main__':m.planche(pose,effets,'shango_planche.png')
