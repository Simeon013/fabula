"""Tano, dieu akan de la rivière : couronne de roseaux, grand kente bleu à bandes or et blanc, lance de fer. Découpage et gestes. Écrit tano_planche.png."""
from marionnette import *
from scipy.interpolate import CubicSpline
class Tano(Marionnette):
    def ondule(s,o,k,ph):
        """k = (balancement, serrage) : au repos, le bas du pagne se resserre autour des pieds joints"""
        k,e=k if isinstance(k,tuple) else (k,.34);y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-430)/210,0,1);d=k*q**1.4+4*np.sin(ph+q*4)*q
        return cv2.remap(o,((x-d-262)/(1-e*q**.8)+262).astype(np.float32),y,cv2.INTER_LINEAR)
m=Tano('atelier/tano_dieu_b.png',(0,0),654,44,(262,674),dict(EP=(208,228),CP=(180,316),MP=(188,428),EL=(306,230),CL=(330,318),ML=(366,372),cou=(262,182),taille=(262,390),pP=(248,640),pL=(280,640)),(430,210),658)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,BOIS=(92,44,27),(52,22,20),(104,54,32);S0=m.src;g=lambda q,n:nd.binary_dilation(q,iterations=n)
# --- le kente, d'un seul tenant sous le bras, la main et la lance : bleu profond qui suit les plis du dessin, bandes or bordées de blanc
bras=P((206,198),(186,208),(181,232),(170,262),(162,296),(157,322),(198,324),(202,308),(212,280),(222,258),(238,246),(236,214),(226,200))
avant=P((158,300),(202,300),(199,330),(198,384),(202,402),(214,424),(216,450),(206,458),(184,460),(170,446),(165,430),(172,404),(168,386),(160,350))
hampe=P((112,150),(127,150),(252,684),(232,684));fer=P((88,40),(97,40),(130,128),(124,158),(110,158),(94,134))
drape=P((276,192),(300,196),(310,216),(317,240),(320,290),(320,360),(328,388),(344,470),(346,520),(354,560),(372,584),(394,602),(372,622),(356,632),(330,628),(300,642),(262,654),(220,650),(180,636),(140,612),(124,602),(152,572),(164,524),(184,498),(178,440),(176,400),(196,340),(204,300),(262,276),(284,248),(290,214))
peau=(S0[...,0]>S0[...,2]*1.25)&(S0[...,0]<165)
vu=drape&~g(avant|bras|hampe,3)&~m.f&~(peau&~P((180,370),(330,370),(400,620),(120,660)));o=S0.mean(2);W_=lambda s:cv2.GaussianBlur((o*vu).astype(np.float32),(0,0),s)/np.maximum(cv2.GaussianBlur(vu.astype(np.float32),(0,0),s),1e-3)
k=np.clip((np.where(cv2.GaussianBlur(vu.astype(np.float32),(0,0),5)>.25,W_(5),W_(24))-95)/60,-1.2,1.2);cote=np.clip((300-np.abs(X_-262)*1.5)/300,.3,1)
t=np.clip(np.array((32,64,170))+k[...,None]*np.array((24,38,54)),0,255)*(.72+.28*cote[...,None]);om=np.clip(1+k*.28,.62,1.12)*(.8+.2*cote)
def bandes(e):
    z=np.zeros((m.H,m.W),np.uint8)
    for q in([(180,404),(240,397),(285,380),(312,358),(324,330)],[(160,520),(190,540),(225,550),(258,544),(300,515),(330,488),(360,470)],[(118,560),(165,590),(205,602),(260,606),(310,592),(350,574),(400,592)]):cv2.polylines(z,[np.array(q,np.int32)],False,1,e,cv2.LINE_AA)
    return z>0
noir=g(nd.binary_opening((S0.max(2)<40)&vu,np.ones((2,2))),1);n_=bandes(27);t[n_]=(np.array((222,228,240))*om[...,None])[n_];t[noir]=(16,24,74);n_=bandes(9);t[n_]=(np.array((222,164,54))*om[...,None])[n_]
bord=drape&~nd.binary_erosion(drape,iterations=4);t[bord]=NOIR;t[vu]=t[vu]*.92+S0[vu]*.08
def tissu(z):q=np.zeros((m.H,m.W,4),np.float32);z=z&drape;q[z,:3]=t[z];q[z,3]=1;return q
# --- buste : la peau du dessin, puis le haut du pagne par-dessus (la pointe de tissu qui dépassait de la poitrine est retirée)
torse=P((228,184),(284,172),(284,192),(300,200),(314,220),(318,250),(318,310),(204,310),(204,204),(222,196))
B=m.morceau(torse&~drape);m.peint(B,P((206,204),(236,190),(262,232),(262,300),(206,300)),OMBRE);m.peint(B,P((230,168),(284,164),(284,200),(230,200)),OMBRE);H=tissu(Y_<440);p['buste']=H+B*(1-H[...,3:]);p['robe']=tissu(Y_>=386)
# --- bras, main, lance entière
p['brasP']=m.sous(m.morceau(bras&~drape),m.os((206,226),(180,316),40,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((180,316),(184,344),32,PEAU,OMBRE));p['mainP']=m.morceau(avant&(Y_>404))
lance=m.morceau((hampe&~g(avant|bras,3)&((Y_<296)|(Y_>462)))|fer);bois=lambda o:o*((o[...,0]>o[...,2]*1.12)|(Y_<166))[...,None];p['armeP']=m.sous(m.epaissit(bois(lance),Y_<166,2),m.os((119,150),(242,676),13,BOIS,(74,36,24)))
for c_ in('brasP','avP','mainP'): # restes de tissu bleu au bord du bras
    o=p[c_];b_=(o[...,3]>.5)&((o[...,2]>o[...,0]*1.05)&(o[...,2]>40)|(o[...,:3].min(2)>120));b_=g(b_,2)&(o[...,3]>.5)&~((o[...,0]>o[...,2]*1.3)&(o[...,0]>60));o[b_]=(*OMBRE,1) if c_!='mainP' else 0
aL=P((321,300),(338,316),(352,336),(372,352),(386,356),(402,374),(402,392),(386,410),(368,404),(352,384),(334,368),(320,358));p['avL']=m.sous(m.morceau(aL),m.os((330,318),(350,350),26,PEAU));p['brasL']=m.os((306,230),(330,318),30,PEAU,OMBRE)
# --- tête, couronne et tresses
tete=P((168,20),(296,14),(306,76),(318,124),(318,150),(308,178),(284,180),(268,172),(244,184),(228,186),(204,198),(190,206),(188,180),(206,140),(208,122),(168,104));p['tete']=m.morceau(tete);q_=p['tete'];q_[((X_-290)/8.)**2+((Y_-125)/5.)**2<1]=(236,230,224,1);q_[((X_-294)/3.6)**2+((Y_-125)/5.)**2<1]=(18,12,16,1)
# --- pieds : le pied posé du dessin, vu de profil ; celui de derrière est dans l'ombre
pied=P((318,596),(345,596),(356,630),(410,634),(410,664),(360,676),(316,676))&~((S0[...,2]>S0[...,0]*1.05)&(Y_<634)&(X_>342));pd=m.morceau(pied)
pd=m.sous(pd,m.os((336,520),(336,632),30,PEAU,OMBRE));F=cv2.warpAffine(pd,np.float32([[1,0,-56],[0,1,0]]),(m.W,m.H));p['piedL']=F.copy();p['piedL'][...,:3]*=.74;p['piedP']=cv2.warpAffine(pd,np.float32([[1,0,-88],[0,1,0]]),(m.W,m.H))
def articule(o,G0,A0):
    n=o.copy();z=(Y_<A0[1]+4)[...,None];n*=z;b=o*(Y_>=A0[1]-12)[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u);E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,R(an,G0,G[0]-G0[0],G[1]-G0[1])@E),(b,R(ang,A0,A[0]-A0[0],A[1]-A0[1]))));return c+a*(1-c[...,3:])
    return f
JAMBE=dict(piedP=articule(p['piedP'],(248,520),(248,640)),piedL=articule(p['piedL'],(280,520),(280,640)))
VX,VY,VN=165,12,184;m.VIS={v:p['tete'] for v in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/tano_{v_}.png'
    if os.path.exists(f_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);m.VIS[v_]=m.morceau(tete&(p['tete'][...,3]>.5)|tete&~m.f,b_)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-1.2*s,aP=1.2*s,wP=0,bL=-1.5*s,aL=1.5*s,ond=(4*s,.34),ph=w,tete=.8*math.sin(w+.7))
    if M=='marche':
        d_,*Q=foulee(i,106,116,.95);PJ={}
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(256,268),Q):y_=640-222+d_;PJ[o_]=JAMBE[o_]((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=1.5,ond=(-8+8*co,.06+.12*abs(s)),ph=w*2,bP=9*co,aP=-6-4*co,wP=-3-5*co,bL=-15*co,aL=-8+5*co,pieces=PJ,tete=-1+math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # la lance bascule, pointe en avant, puis frappe d'estoc
        return dict(pen=G(0,-7,-6,11,9,0),x=G(0,-14,-12,18,13,0),bP=G(0,46,42,-62,-52,0),aP=G(0,-84,-80,-20,-26,0),wP=G(0,138,136,176,172,0),bL=G(0,-42,-40,26,20,0),aL=G(0,-30,-28,-8,-10,0),tete=G(0,5,4,-7,-5,0),ond=(G(0,14,10,-24,-18,0),G(.34,.16,.12,-.02,.04,.34)),ph=w,v='effort' if 2<=i<=8 else 'calme',pP=(G(0,-16,-16,-30,-26,0),0,0),pL=(G(0,14,14,44,36,0),0,0))
    if M=='pouvoir': # il lève sa lance, la plante d'un coup : la rivière sort de terre ; 4-11 en boucle, la main tendue commande la crue
        L=min(1,i/4);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0;u=(0,.7,1,.45,0)[min(i,4)]
        return dict(y=0,pen=2*L-5*u,bP=-26*L-50*u,aP=-16*L-44*u,wP=70*L+94*u,bL=-52*L-4*s,aL=-22*L-5*s,tete=-3*L-5*u+s,ond=((-14+9*s)*L,.34-.3*L),ph=z,v='pouvoir' if i>=1 else 'calme',pP=(-20*L,0,0),pL=(20*L,0,0))
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=G(0,-12,-7,-1,0),x=G(0,-20,-16,-6,0),ty=G(0,7,6,2,0),tete=G(0,-7,7,3,0),bP=G(0,16,11,4,0),aP=G(0,-30,-20,-6,0),wP=G(0,10,7,2,0),bL=G(0,-46,-32,-9,0),aL=G(0,-40,-28,-8,0),ond=(G(0,18,8,-6,0),G(.34,.1,.14,.3,.34)),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(G(0,-22,-16,-4,0),0,0),pL=(G(0,8,6,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(5,6,7): # deux filets d'eau s'enroulent autour de la lance et giclent à la pointe
        y0,x1=PY-46,PX+(56,76,76)[i-5];al=(235,220,140)[i-5];o=np.zeros((C,C,3),np.uint8);o[...]=(18,12,20)
        for f,c in((0,(130,196,240)),(math.pi,(236,250,255))):
            P=[(x,int(round(y0+math.sin(x*.34+f+i*1.7)*(7-4*(x-PX-30)/50)))) for x in range(PX+30,x1+3)]
            for a,b in zip(P,P[1:]):
                if math.cos(b[0]*.34+f+i*1.7)>-.2 and b[0]<C-1:z=np.zeros((C,C),np.uint8);cv2.line(z,a,b,1,2);im[z>0]=(*c,al)
        for a in range(7):
            b=(a-3)*.42;d=6+(i-5)*5+a%3*2;eclat(im,min(C-3,x1+d*math.cos(b)),y0+d*math.sin(b),((236,250,255),(112,204,236))[a%2],2)
if __name__=='__main__':m.planche(pose,effets,'tano_planche.png',64)
