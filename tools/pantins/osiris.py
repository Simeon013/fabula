"""Osiris, roi des morts et du renouveau : couronne atef, robe de plumes, crosse dans la main lointaine, fléau dans la main proche. Écrit osiris_planche.png."""
from marionnette import *
CX=262;J=dict(EP=(214,268),CP=(210,364),MP=(220,466),EL=(288,272),CL=(312,352),ML=(357,320),cou=(256,226),taille=(262,385),pP=(228,682),pL=(278,676))
m=Marionnette('atelier/osiris_dieu_d.png',(0,0),690,52,(CX,718),J,(400,280),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];g=lambda q,n:nd.binary_dilation(q,iterations=n)
def eclaire(a):
    r,v,b=a[...,0],a[...,1],a[...,2];z=(v>r*1.25)&(v>b*1.15)&(v<175);o=a.copy();o[z]=(a*(1.14,1.2,1.14)+(6,8,6))[z];d=(r>v*1.6)&(r<110);o[d]=(a*(1.25,1.12,1.12)+(6,2,2))[d];return o
m.src=eclaire(m.src);S0=m.src;PEAU,OMBRE,LOIN,ROUGE=(66,128,72),(30,70,44),(48,100,60),(92,28,30)
fond=(np.ptp(S0,2)<16)&(S0.min(2)>150)
def vert(z):return m.morceau(z&~g(fond,2))
haut=P((183,346),(186,290),(192,262),(204,248),(228,260),(246,282),(256,300),(250,347),(232,349),(233,368),(192,368),(191,347))
avant=P((191,350),(233,350),(231,384),(230,418),(233,438),(242,458),(243,480),(234,491),(214,486),(203,466),(202,440),(200,414),(192,384))
p['brasP']=m.sous(vert(haut),m.os((214,268),(210,362),38,PEAU,OMBRE));p['avP']=m.sous(vert(avant),m.os((210,364),(212,410),30,PEAU,OMBRE))
fleau=P((130,428),(178,420),(208,452),(208,476),(178,462),(173,534),(130,534))|P((230,480),(274,503),(268,517),(232,499));p['armeP']=m.sous(m.epaissit(m.morceau(fleau&~avant),fleau,2),m.os((198,462),(238,488),10,(40,70,150),(24,38,90)))
avL=P((312,366),(312,328),(334,322),(338,300),(350,296),(378,302),(380,342),(364,348),(342,344),(326,362));main_=P((336,298),(382,298),(382,348),(336,348))
p['avL']=m.sous(vert(avL),m.os((312,352),(340,330),24,LOIN,OMBRE));p['brasL']=m.os((286,272),(312,352),34,ROUGE,(52,14,18))
crosse=P((342,108),(412,108),(412,182),(376,182),(370,170),(370,716),(344,716),(344,170))
p['armeL']=m.sous(m.epaissit(m.morceau(crosse&~avL),crosse,2),m.os((357,180),(357,700),12,(196,142,54),(128,84,30)))
bras=g(haut|avant|fleau,3);t=S0.copy()
buste=P((196,250),(236,240),(290,240),(308,262),(314,300),(316,330),(320,372),(318,404),(300,404),(228,372),(224,340),(210,300))
z=buste&bras;t[z]=S0[np.clip(Y_,290,366),np.clip(X_+58,262,300)][z]*np.clip(.55+(X_-200)/120,.5,.95)[z][:,None]
robe=P((226,366),(302,398),(318,404),(316,520),(318,676),(300,680),(192,676),(196,560),(197,440),(206,380));z=robe&bras;yy_=np.clip(540+(Y_-380)*.75,540,640).astype(int);t[z]=S0[yy_,np.clip(X_,199,310)][z]
def plein(q):o=m.morceau(q&~avL,t);z=q&bras;o[z,3]=1;o[z,:3]=t[z];b=q&~nd.binary_erosion(q,iterations=4)&bras;o[b]=(*NOIR,1);return o
m.f&=~(robe|buste);m.f|=nd.binary_opening((np.abs(S0-S0[20,20]).max(2)<16),iterations=1)&((X_>306)|(Y_>664)|((X_>286)&(Y_<310))|(X_<196));p['buste']=m.sous(plein(buste),m.os((256,214),(258,262),34,PEAU,OMBRE));p['robe']=plein(robe)
p['cape']=m.morceau(P((198,258),(204,230),(236,226),(284,228),(302,252),(309,286),(302,297),(286,288),(262,277),(240,263),(216,258)))
tete=P((206,28),(342,28),(328,104),(312,166),(312,252),(296,254),(289,232),(286,252),(299,298),(305,340),(292,340),(275,300),(254,258),(238,232),(214,230),(192,216),(190,168),(204,160),(202,90))
p['tete']=m.morceau(tete)
def oeil(o,c=None):
    for a,b,rx,ry,k in((284,179,11,5.6,(12,16,12)),(286,179.5,7.5,4.2,(240,238,226)),(288,179.5,3.4,4.4,(12,14,12))) if c is None else((284,179,12,7,(12,20,12)),(286,179,8.5,5.2,c)):o[(((X_-a)/rx)**2+((Y_-b)/ry)**2<1)&(o[...,3]>.5)]=(*k,1)
    return o
oeil(p['tete'])
p['piedP']=m.sous(vert(P((206,668),(246,668),(248,690),(290,702),(308,714),(302,730),(210,724),(206,706))),m.os((228,600),(227,684),26,PEAU,OMBRE))
p['piedL']=m.sous(vert(P((250,668),(296,668),(300,680),(340,696),(340,708),(306,710),(280,700),(252,690))),m.os((278,600),(276,680),26,LOIN,OMBRE));p['piedL']=m.sous(p['piedL'],m.os((272,690),(316,700),12,LOIN))
VX,VY,VN=188,104,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/osiris_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32));n_=P((264,166),(316,166),(316,258),(288,258),(282,232),(262,214));b_[~n_]=S0[~n_];m.VIS[v_]=m.morceau(tete|(n_&(Y_<256)),b_)
        if v_=='pouvoir':oeil(m.VIS[v_],(236,255,150))
        elif v_=='effort':oeil(m.VIS[v_])
def droit(q,W=0,F=None):
    """W : inclinaison de la crosse ; le fléau garde ses lanières vers le bas (F : inclinaison du manche)"""
    q['wL']=W-q.get('pen',0)-q['bL']-q['aL'];q['wP']=(q.get('wP',0) if F is None else F)-q.get('pen',0)-q['bP']-q['aP'];return q
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return droit(dict(ty=3*s,bP=-1.2*s,aP=-2+1.4*s,wP=1.6*math.sin(w-.8),bL=-1.2*s,aL=1.6*s,ond=2*s,ph=w,tete=1.*math.sin(w+.7)))
    if M=='marche':a,b,d=pieds(i,256,228,278,.48,118,126);return droit(dict(y=d,pen=1.5,ond=(-3+5*co),ph=w*2,bP=15*co,aP=-10+6*co,wP=-5*co,bL=-7*co,aL=-3+3*co,pP=a,pL=b,tete=-1+.8*math.sin(2*w)),2+3*co)
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # la crosse se lève, puis s'abat devant lui
        return droit(dict(pen=G(0,-6,-7,8,7,0),x=G(0,-10,-10,14,11,0),bL=G(0,-22,-26,-8,-4,0),aL=G(0,-26,-28,10,8,0),bP=G(0,18,20,-12,-8,0),aP=G(-2,-30,-32,-18,-14,-2),wP=G(0,8,9,-10,-6,0),tete=G(0,5,5,-6,-4,0),ond=G(0,8,8,-14,-10,0),ph=w,pL=(G(0,2,2,12,9,0),0,0),v='effort' if 2<=i<=8 else 'calme'),G(0,-20,-24,62,54,0))
    if M=='pouvoir': # la crosse dressée, le fléau levé devant lui comme un roi ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0
        return droit(dict(y=-2*s*L,pen=-3*L,bL=-30*L-1.5*s,aL=-18*L-2*s,bP=8*L-1.5*s,aP=-2-122*L-2*s,wP=26*L+3*s,tete=-6*L+s,ond=5*s*L,ph=z,v='pouvoir' if i>=2 else 'calme'))
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return droit(dict(pen=G(0,-11,-6,-1,0),x=G(0,-18,-14,-5,0),ty=G(0,6,5,2,0),tete=G(0,-7,6,3,0),bP=G(0,20,15,5,0),aP=G(-2,-38,-28,-9,-2),wP=G(0,-14,8,4,0),bL=G(0,-14,-10,-3,0),aL=G(0,-10,-8,-3,0),ond=G(0,11,6,-4,0),ph=w,v='douleur' if 1<=i<=8 else 'calme'),G(0,-9,-5,1,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(6,7):
        for a in range(10):b=a*math.pi/5+.3;d=(5,10)[i-6];eclat(im,min(C-3,PX+42+d*math.cos(b)),PY-48+d*math.sin(b),((226,255,160),(120,206,96),(246,206,90))[a%3],2)
if __name__=='__main__':m.planche(pose,effets,'osiris_planche.png',76)
