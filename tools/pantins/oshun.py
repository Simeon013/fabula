"""Oshun, orisha de la rivière, de l'amour et de l'or : découpage, gestes et miroir qui flotte à côté d'elle. Écrit oshun_planche.png."""
from marionnette import *
from scipy.interpolate import CubicSpline
m=Marionnette('atelier/oshun_dieu.png',(0,0),632,41,(268,668),dict(EP=(233,218),CP=(219,318),MP=(228,412),EL=(298,226),CL=(322,322),ML=(352,372),cou=(262,176),taille=(278,345),pP=(200,560),pL=(330,556)),(350,285),640)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,OR,ORO,CHEV=(92,46,36),(50,28,38),(222,160,40),(150,92,26),(20,14,30)
def eclaire(a):
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>40)&(r>v*1.4)&(r<v*3)&(v<b*1.7)&(r<170);o=a.copy()
    for c in range(3):o[...,c]=np.where(z,a[...,c]*1.16,a[...,c])
    return o
m.src=eclaire(m.src)
bras=P((206,252),(212,222),(228,200),(243,197),(258,208),(263,226),(258,244),(249,258),(247,276),(243,296),(238,312),(234,328),(203,328),(202,280))
avant=P((201,308),(240,308),(235,330),(236,398),(246,420),(249,436),(253,452),(246,458),(243,472),(206,452),(208,424),(204,380))
p['brasP']=m.sous(m.morceau(bras),m.os((233,220),(219,318),24,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((219,318),(222,340),24,PEAU,OMBRE))
tete=P((190,125),(188,80),(205,35),(270,30),(310,40),(322,90),(326,150),(312,184),(280,182),(268,178),(252,182),(256,200),(236,196),(222,202),(210,222),(204,275),(184,272),(186,215),(204,165),(214,150));p['tete']=m.morceau(tete)
# les tresses du dos continuent derrière l'épaule quand le bras se lève
z=P((200,200),(236,190),(262,196),(262,232),(250,262),(236,276),(206,276),(196,262))&(p['tete'][...,3]<.5);p['tete'][z]=(*CHEV,1);tr=z&(((X_*.55+Y_)%13<3));p['tete'][tr]=(52,42,66,1)
def avec_tresses(o):n=o.copy();n[z]=p['tete'][z];return n
buste=P((250,176),(284,178),(300,205),(322,232),(340,262),(332,286),(322,300),(322,345),(236,345),(240,306),(244,280),(249,258),(258,244),(263,226),(252,200))
p['buste']=m.morceau(buste&~tete&~bras);B=p['buste'];m.peint(B,P((226,212),(262,200),(270,262),(238,266)),OMBRE);m.peint(B,P((234,262),(262,256),(262,346),(238,346)),ORO)
aL=P((318,312),(330,322),(348,345),(362,362),(388,388),(388,418),(354,418),(342,392),(330,376),(318,358));p['avL']=m.sous(m.morceau(aL),m.os((312,306),(336,352),22,PEAU,OMBRE));p['brasL']=m.os((298,228),(321,322),24,PEAU,OMBRE)
robe=P((236,316),(320,316),(318,392),(340,470),(352,540),(372,618),(330,642),(200,642),(130,634),(118,612),(40,610),(40,570),(70,552),(122,560),(170,490),(192,430),(192,384),(203,358),(236,345))&~aL
cache=avant|bras;fr=m.src.copy();zi=(nd.binary_dilation(cache,iterations=5)&P((196,345),(256,345),(258,480),(200,480))).astype(np.uint8);fr=cv2.inpaint(np.clip(fr,0,255).astype(np.uint8),zi,7,cv2.INPAINT_TELEA).astype(np.float32)
zp=zi.astype(bool);fr[zp]=fr[zp]*.6+(np.array(ORO)+(np.array(OR)-np.array(ORO))*np.clip((X_-196)/60,0,1)[...,None])[zp]*.4
robe&=~((m.src[...,0]>m.src[...,1]*1.7)&(m.src[...,0]<130)&(Y_>622));pale=nd.binary_dilation((np.ptp(fr,2)<95)&(fr.min(2)>75)&(Y_>300)&(Y_<470)&(X_<262),iterations=2);fr[pale]=(188,124,30);p['robe']=m.morceau(robe,fr)
piP=P((146,690),(148,626),(212,626),(240,650),(240,690));piL=P((318,690),(322,622),(362,612),(420,640),(420,690))
p['piedP']=m.sous(m.morceau(piP&~robe),m.os((205,540),(172,634),26,OMBRE));p['piedL']=m.sous(m.morceau(piL&~robe),m.os((322,540),(342,630),26,PEAU,OMBRE));p['piedP'][...,:3]*=.92
def articule(o,G0,A0):
    n=o.copy();n[...,3]*=(Y_<A0[1]+6);n[...,:3]*=(Y_<A0[1]+6)[...,None];b=o.copy();z=Y_>=A0[1]-10;b[...,3]*=z;b[...,:3]*=z[...,None]
    def f(G,A,ang):
        u=np.subtract(A0,G0);v=np.subtract(A,G);an=math.degrees(math.atan2(v[1],v[0])-math.atan2(u[1],u[0]));k=math.hypot(*v)/math.hypot(*u)
        E=np.array([[1,0,0],[0,k,G0[1]*(1-k)],[0,0,1]]);T=R(an,G0,G[0]-G0[0],G[1]-G0[1])@E;F=R(ang,A0,A[0]-A0[0],A[1]-A0[1])
        a,c=(cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR) for q,M in((n,T),(b,F)));return c+a*(1-c[...,3:])
    return f
JAMBE=dict(piedP=(articule(p['piedP'],(205,540),(172,638)),638),piedL=(articule(p['piedL'],(322,540),(342,634)),634))
PAS=np.array([(0,48,-2,-12,30),(1,34,0,-3,27),(3,6,0,0,15),(5,-22,-3,5,2),(6,-38,-13,16,-3),(7,-46,-25,24,2),(9,-16,-31,18,26),(11,34,-12,-7,38),(12,48,-2,-12,30)],float)
SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def jambe_marche(o,i,cx):
    f,ay=JAMBE[o];ax,le,an,gx=SPL(i%12);return f((cx+gx,540),(cx+ax,ay+le),an)
def propre(a,v): # le fond clair collé au profil devient contour ; le halo des yeux ne garde que leur éclat
    n=a.shape[0];o=a.copy();l,_=nd.label(a.min(2)>135);b=set(np.unique(np.concatenate([l[0],l[:,0],l[:,-1]])))-{0};o[np.isin(l,list(b))]=(18,12,20)
    if v=='pouvoir':
        k=n/384;q=np.zeros((n,n),np.uint8);cv2.fillPoly(q,[(np.array([(226,222),(262,190),(302,176),(338,182),(352,215),(352,262),(300,268),(236,268)])*k).astype(np.int32)],1);z=(q>0)&(a[...,0]>120)&(a[...,1]>a[...,0]*.55)
        o[z]=np.array(PEAU)*1.25;y_,x_=np.mgrid[0:n,0:n]/k
        for ex,rx in((272,21),(334,11)):o[((x_-ex)/rx)**2+((y_-222)/9.5)**2<1]=(255,232,140)
    return o
VX,VY,VN=165,20,180;m.VIS=dict(calme=p['tete'],douleur=p['tete'],pouvoir=p['tete'],effort=p['tete'])
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/oshun_{v_}.png'
    if os.path.exists(f_):b_=m.src.copy();b_[VY:VY+VN,VX:VX+VN]=propre(eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32)),v_);m.VIS[v_]=avec_tresses(m.morceau(tete,b_))
ASTRE=True # faux : le miroir est dessiné par vodun.js pendant le pouvoir
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-1.6*s,aP=-2+2*s,bL=-2*s,aL=-3*s,ond=3*s,ph=w,tete=1.1*math.sin(w+.7),mir=(0,2.2*math.sin(w-.6),3*math.sin(w),max(0,1-abs(i-5)/2.)))
    if M=='marche':
        d_,*Q=foulee(i,104,98,.85);PJ={} # vrai pas humain, le bassin suit la jambe d'appui
        for o_,cx,(g_,a_,an_) in zip(('piedP','piedL'),(256,264),Q):f_,ay=JAMBE[o_];y_=ay-202+d_;PJ[o_]=f_((cx+g_[0],y_+g_[1]),(cx+a_[0],y_+a_[1]),an_)
        return dict(y=d_,pen=1.5,ond=-9+9*co,ph=w*2,bP=13*co,aP=-9-7*co,bL=-13*co,aL=-8-6*co,pieces=PJ,tete=-1+1.2*math.sin(2*w),mir=(-4+1.5*math.sin(w-1),2.5*math.sin(2*w-1.2),-9+3*s,0))
    g=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # elle tend la main : le miroir s'avance, s'incline, attrape le soleil et le renvoie
        return dict(pen=g(0,-6,-2,7,5,0),x=g(0,-9,-4,13,9,0),bL=g(0,-26,-46,-64,-56,0),aL=g(0,-62,-46,-14,-20,0),bP=g(0,10,16,30,24,0),aP=g(0,-22,-22,-26,-20,0),tete=g(0,4,0,-4,-3,0),ond=g(0,9,2,-15,-10,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,0,2,9,6,0),0,0),mir=(g(0,-7,-3,7,5,0),g(0,-9,-7,1,0,0),g(0,-34,-20,16,10,0),g(0,.8,1,1,.6,0)))
    if M=='pouvoir': # les deux mains s'ouvrent vers le ciel ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-8*L-3*s*L,bP=-98*L-3*s,aP=-34*L+3*s,bL=-84*L+3*s,aL=-40*L-3*s,tete=-9*L+s,ond=9*s*L,ph=z,v='pouvoir' if i>=2 else 'calme',L=L,mir=(-36*L,-46*L-3*s*L,8*s*L,L) if ASTRE else None)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-12,-6,-1,0),x=g(0,-22,-17,-6,0),ty=g(0,7,7,2,0),tete=g(0,-9,8,4,0),bP=g(0,26,18,6,0),aP=g(0,-46,-34,-10,0),bL=g(0,-44,-32,-10,0),aL=g(0,-60,-44,-14,0),ond=g(0,18,8,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0),mir=(g(0,-4,2,1,0),g(0,5,-3,1,0),g(0,38,-24,10,0),-1))
MIR=None
if os.path.exists(f'{D}/oshun_miroir.png'):MIR=np.array(Image.open(f'{D}/oshun_miroir.png').convert('RGBA'))
def effets(im,q,M,i,devant):
    if not devant or not q.get('mir') or MIR is None:return
    x,y,a,l=q['mir'];X,Y=PX+36+x,PY-60+y;h,w=MIR.shape[:2];T=cv2.getRotationMatrix2D((w/2,h/2),-a,1);T[:,2]+=(round(X-w/2),round(Y-h/2));o=cv2.warpAffine(MIR,T,(C,C),flags=cv2.INTER_NEAREST);z=o[...,3]>127;im[z]=np.dstack([o[...,:3],np.full((C,C),255)])[z]
    if l<0:im[z,:3]=(im[z,:3]*.72).astype(np.uint8)
    if l>.3: # l'éclat sur le bronze
        r=int(2+7*l);cx,cy=int(X-3),int(Y-7)
        for k in range(-r,r+1):
            for b,c_ in(((cx+k,cy),k),((cx,cy+k),k)):eclat(im,b[0],b[1],(255,252,226) if abs(c_)<r*.6 else (255,226,140),1 if abs(c_)>2 else 2)
def planche(sortie='oshun_planche.png'): # sixième rangée : le pouvoir sans le miroir
    global ASTRE
    ASTRE=True;m.planche(pose,effets,sortie,64);a=Image.open(f'{D}/{sortie}');ASTRE=False;m.planche(pose,effets,sortie,64);b=Image.open(f'{D}/{sortie}').crop((0,3*C,12*C,4*C));q=Image.new('RGBA',(12*C,6*C));q.paste(a,(0,0));q.paste(b,(0,5*C));q.save(f'{D}/{sortie}',optimize=True)
if __name__=='__main__':planche()
