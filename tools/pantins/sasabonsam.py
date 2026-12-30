"""Sasabonsam, monstre des forêts akan, toujours en vol : deux ailes de chauve-souris, cornes, longue barbe, jambes qui pendent, griffes. Découpage, corrections du dessin et gestes.
python3 sasabonsam.py corrige : écrit seulement atelier/sasabonsam_corrige.png, le dessin remonté en grand."""
from marionnette import *
import sys
m=Marionnette('atelier/sasabonsam_vol.png',(0,0),640,41,(300,675),{},(400,300));P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];S0=m.src;m.f|=(S0.min(2)>120)&(Y_>250);S0=m.src=np.clip(S0*1.28+np.array((7,6,9)),0,255);g=lambda q,n:nd.binary_dilation(q,iterations=n)
PEAU,OMBRE,TOILE=(44,44,50),(24,22,28),(62,28,23)
def plein(z,t,vus):
    """la zone z avec les couleurs du dessin là où elle se voit, la teinte t ailleurs, et un trait noir sur les bords inventés"""
    vus=vus&z&~m.f;o=np.zeros((m.H,m.W,4),np.float32);o[z]=(*t,1);b=z&~nd.binary_erosion(z,iterations=4)&~vus;o[b]=(*NOIR,1);o[vus,:3]=S0[vus];return o
# --- l'aile entière : le bras qui passait devant est remplacé par la membrane
bras0=P((282,192),(262,200),(238,212),(205,228),(186,238),(168,254),(152,262),(142,272),(124,296),(128,306),(156,304),(164,292),(215,284),(232,268),(236,256),(268,248),(300,226),(310,205))
aile=P((6,152),(20,137),(60,111),(100,87),(180,60),(240,48),(248,38),(270,36),(284,26),(297,28),(294,43),(304,46),(304,62),(282,64),(266,90),(258,120),(258,152),(278,166),(292,180),(292,214),(276,240),(273,284),(264,272),(256,258),(244,256),(234,264),(224,284),(212,262),(196,250),(178,252),(162,262),(150,274),(146,250),(136,240),(120,240),(98,260),(80,290),(66,332),(60,330),(64,290),(82,245),(100,212),(92,200),(66,200),(40,215),(22,236),(20,230),(60,172),(74,152),(66,138),(46,136))
p['aile']=plein(aile&~(m.f&~g(bras0,3)),TOILE,~g(bras0,3))
# --- buste, prolongé derrière la barbe
buste=P((284,186),(300,174),(345,174),(372,182),(384,220),(384,280),(366,310),(344,330),(342,360),(300,362),(258,332),(272,300),(272,245),(284,226),(276,208))
p['buste']=plein(buste,OMBRE,~P((362,150),(420,150),(420,400),(362,400)))
# --- tête, crinière et barbe
tete=P((352,30),(362,30),(368,60),(380,72),(405,76),(408,34),(420,36),(432,62),(452,90),(460,130),(465,150),(465,180),(452,200),(448,232),(436,246),(424,254),(416,266),(410,300),(406,370),(402,374),(396,392),(384,382),(372,360),(366,330),(364,240),(358,246),(352,200),(320,186),(300,176),(286,190),(272,202),(268,192),(280,162),(278,152),(300,144),(288,140),(302,130),(300,118),(322,112),(336,104),(324,94),(350,84),(352,64))
t_=m.morceau(tete);trou=tete&(t_[...,3]<.5)&P((366,180),(412,180),(412,392),(366,392));t_[trou|((S0.max(2)>110)&(np.ptp(S0,2)<30)&tete&(Y_>215))]=(*NOIR,1);t_[((X_-437)/8.)**2+((Y_-156)/6.)**2<1]=(255,58,34,1);t_[((X_-438)/3.)**2+((Y_-156)/3.)**2<1]=(255,214,140,1);p['tete']=t_
# --- pagne de poils
poils=P((252,316),(262,330),(300,354),(340,356),(345,346),(347,362),(364,381),(342,386),(332,406),(320,426),(308,432),(303,398),(291,384),(270,376),(250,384),(238,404),(237,430),(218,448),(204,442),(178,442),(174,415),(180,395),(198,350),(194,342),(210,326),(230,316))
p['poils']=m.sous(m.morceau(poils),plein(P((240,340),(340,350),(335,395),(300,400),(270,392),(240,392)),(58,12,18),X_<0))
# --- jambes : cuisse et tibia avec le pied
cu=P((236,372),(270,366),(300,378),(306,400),(311,440),(310,480),(302,494),(280,502),(262,494),(260,460),(246,436),(236,412))
ti=P((262,470),(310,478),(308,492),(290,508),(245,536),(222,552),(218,575),(224,600),(240,624),(258,628),(266,650),(252,668),(234,670),(206,682),(168,668),(168,632),(186,625),(182,600),(168,572),(172,556),(200,540),(214,512),(222,488),(240,476))
CUF=P((330,376),(352,378),(380,402),(402,430),(422,452),(422,470),(400,500),(378,482),(362,460),(330,446),(308,428),(320,408));TIF=P((376,462),(422,462),(405,496),(360,528),(346,548),(348,566),(372,590),(400,594),(420,586),(440,606),(430,620),(404,634),(396,624),(376,624),(372,650),(346,664),(344,656),(352,632),(326,632),(326,622),(344,618),(320,592),(298,582),(292,562),(300,550),(322,536),(340,512),(344,486),(358,468))
os_=lambda a,b,e:m.os(a,b,e,PEAU,OMBRE)
p['cuP']=m.sous(m.morceau(cu),os_((272,360),(286,470),58));p['tiP']=m.sous(m.morceau(ti),os_((286,484),(262,500),36))
p['cuL']=m.sous(m.morceau(CUF),os_((322,392),(392,458),52));p['tiL']=m.sous(m.morceau(TIF),os_((398,464),(376,486),36))
# --- bras : la même main griffue des deux côtés, à la place de la main ratée
av=P((436,268),(452,282),(480,298),(505,338),(530,356),(562,374),(582,400),(582,430),(570,436),(566,410),(562,436),(546,442),(540,428),(548,410),(540,396),(530,400),(536,424),(520,430),(508,406),(504,372),(480,354),(448,342),(430,322),(426,296),(412,284),(416,268))
h0=P((288,186),(312,184),(330,200),(326,224),(306,232),(286,234),(268,244),(228,254),(216,240),(222,220),(250,206))
p['av']=m.sous(m.morceau(av),os_((432,284),(462,318),36));p['ha']=m.sous(m.morceau(h0),os_((302,208),(228,236),38))
EP,CO0,EL=(304,208),(226,236),(352,214);CO,PO=(436,290),(512,372);HP,HL=(272,372),(326,388);GP,GL=(286,484),(396,462);NQ=(282,186);COU=(350,190)
# --- bras proche, vu de l'extérieur : un seul dessin (sasabonsam_bras.sh), plié au coude par rotation autour de l'articulation, sans couture
BR=next(f for f in(f'{D}/atelier/sasabonsam_bras_ok.png',f'{D}/atelier/sasabonsam_bras_modele2.png') if os.path.exists(f));b_=np.array(Image.open(BR).convert('RGB')).astype(np.float32);yb,xb=np.mgrid[0:b_.shape[0],0:b_.shape[1]].astype(np.float32)
z_=nd.label(b_.min(2)>125)[0];f_=np.isin(z_,[n for n in range(1,z_.max()+1) if (z_==n).sum()>60]);EB,CB,SB=(108,80),(128,398),.35
d_=nd.distance_transform_edt(~f_);bo=(d_<9)&(b_.max(2)<40)&(yb<150);iy,ix=nd.distance_transform_edt(bo|f_,return_indices=True)[1];b_[bo]=b_[iy[bo],ix[bo]] # pas de trait autour de l'épaule : elle se fond dans le buste
BRAS=np.dstack([b_,(~f_).astype(np.float32)]);
BRAS[...,:3]=BRAS[...,:3]*np.array((1.04,.9,1.02))+np.array((3,3,5));q_=(nd.distance_transform_edt(~f_)<9)&(yb>=150);kk=np.clip((xb-300)/120,0,1)[...,None];BRAS[...,:3]*=1-kk*(1-np.array((1.05,1.18,1.3)));BRAS[q_,:3]=NOIR # même teinte et même épaisseur de trait que le corps
BRAS[...,:3]*=BRAS[...,3:];YG,XG=(np.mgrid[0:560,0:480]*2).astype(np.float32);YG-=100;XG-=140
TU,TF=np.degrees(math.atan2(EB[1]-CB[1],EB[0]-CB[0])),-12.
def plie(d):
    """le bras avec le coude ouvert de d degrés de plus que sur le dessin ; le haut du bras ne bouge pas"""
    X,Y=XG-CB[0],YG-CB[1];r=np.hypot(X,Y);t=np.degrees(np.arctan2(Y,X));ph=np.minimum(40,np.degrees(np.arcsin(np.minimum(1,78/np.maximum(r,1)))))
    u=(t-TU)%360;w=(TF-TU)%360;W_=w+d # u : angle depuis le haut du bras ; l'avant-bras est à w sur le dessin, à W_ une fois plié
    i0,i1=ph,W_-ph;o0,o1=W_+ph,360-ph;s_=np.where(u<=i0,u,np.where(u<i1,ph+(u-i0)*(w-2*ph)/np.maximum(i1-i0,1),np.where(u<=o0,u-d,np.where(u<o1,w+ph+(u-o0)*(360-w-2*ph)/np.maximum(o1-o0,1),u))))
    a=np.radians(s_+TU);return cv2.remap(BRAS,(CB[0]+r*np.cos(a)).astype(np.float32),(CB[1]+r*np.sin(a)).astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0))
def corps(s,q,B=None,T=(C*K,C*K)):
    p_={**POSE,**q};J=s.p;c=np.zeros((T[1],T[0],4),np.float32);B=s.B if B is None else B;U=B@R(p_['pen'],(300,340),p_['x'],p_['y']);G=B@R(p_['pen']*.4,(300,340),p_['x'],p_['y'])
    def pose(o,M,ombre=1.):
        nonlocal c;w=cv2.warpAffine(o,M[:2],T,flags=cv2.INTER_LINEAR);w[...,:3]*=ombre;c=w+c*(1-w[...,3:])
    def ailes(a,k,cou_,dx,dy,o): # a : l'aile tourne autour de l'épaule (positif : levée) ; k : raccourci vu de profil ; cou_ : les pointes traînent derrière le mouvement
        h,w=J['aile'].shape[:2];yy_,xx_=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot(xx_-NQ[0],yy_-NQ[1])/290;t=np.radians(cou_)*d**1.6;ca,sa=np.cos(t),np.sin(t);X,Y=xx_-NQ[0],yy_-NQ[1]
        A=cv2.remap(J['aile'],(NQ[0]+ca*X+sa*Y).astype(np.float32),(NQ[1]-sa*X+ca*Y).astype(np.float32),cv2.INTER_LINEAR)
        pose(A,U@R(0,(0,0),dx,dy)@R(a,NQ)@R(-24,NQ)@np.array([[1,0,0],[0,k,NQ[1]*(1-k)],[0,0,1]])@R(24,NQ),o)
    def bras(e,b,a,o):h=U@R(b,e)@R(0,(0,0),e[0]-EP[0],e[1]-EP[1])@R(-88,EP);A=h@np.array([*CO0,1.]);A0=np.linalg.inv(B)@A;V=B@R(0,(0,0),A0[0]-CO[0],A0[1]-CO[1])@R(a+p_['pen'],CO);pose(J['av'],V,o);pose(J['ha'],h,o)
    def bras_ext(e,b,a): # b : haut du bras, a : avant-bras (0 = pose du dessin d'origine) ; le coude ne s'ouvre jamais à l'envers
        d=max(-22,min(72,(47+a)-(72+b)+97.6));I=plie(d);h=U@R(b-13.6,e)@np.array([[SB,0,e[0]-SB*EB[0]],[0,SB,e[1]-SB*EB[1]],[0,0,1]])@np.array([[2,0,-140],[0,2,-100],[0,0,1.]]);pose(I,h)
    def jambe(cu,ti,H,Ge,a,b,dx,o):h=G@R(0,(0,0),dx,0)@R(a,H);pose(J[ti],h@R(b,Ge),o);pose(J[cu],h,o)
    al=p_.get('ail',(0,1,0));ar=p_.get('ail2',al);ailes(ar[0]+24,ar[1]*.95,ar[2],52,-8,.62);bras(EL,p_['bL'],p_['aL_'] if 'aL_' in p_ else 0,.7)
    jambe('cuL','tiL',HL,GL,p_['jL'][0],p_['jL'][1],-38,.68);ailes(*al,0,0,1)
    jambe('cuP','tiP',HP,GP,p_['jP'][0],p_['jP'][1],0,1);pose(J['buste'],U);pose(J['poils'],G);pose(s.VIS.get(p_['v'],J['tete']),U@R(p_['tete'],COU));bras_ext(EP,p_['bP'],p_['aP']);return c
Marionnette.corps=corps
REPOS=dict(ail=(0,1,0),bP=12,aP=-34,bL=-34,aL_=-14,jL=(30,-6),jP=(0,0))
VX,VY,VN=290,60,190;m.VIS={v:p['tete'] for v in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    n_=f'{D}/atelier/sasabonsam_{v_}.png'
    if os.path.exists(n_):b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.clip(np.array(Image.open(n_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32)*1.28+np.array((7,6,9)),0,255);m.VIS[v_]=m.morceau(tete,b_)
def bat(w,A=45,m_=-13):
    """un battement : l'aile descend vite et tendue, remonte repliée ; la pointe suit avec retard. Rend l'aile et la montée du corps"""
    w=w%(2*math.pi);u=w/(2*math.pi);f=math.pi*min(1,u/.42) if u<.42 else math.pi+math.pi*(u-.42)/.58;v=math.sin(f)
    return (m_+A*math.cos(f),1-.3*max(0,-v)-.1*max(0,v),18*v),math.cos(f-1.1)
VOL=-84
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w);R_=REPOS
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='repos':
        a,y=bat(w);a2,_=bat(w-.35);return dict(y=VOL+13*y,ail=a,ail2=a2,bP=12+3*s,aP=-34-5*s,bL=-34+3*s,aL_=-14+4*s,jL=(30+3*math.sin(w-.8),-6-5*math.sin(w-1.4)),jP=(3*math.sin(w-.5),-5*math.sin(w-1.2)),tete=1.5*math.sin(w+.6))
    if M=='marche': # il avance en volant : corps penché, jambes qui traînent derrière
        a,y=bat(w,48,-12);a2,_=bat(w-.35,48,-12);return dict(y=VOL-6+16*y,pen=17,ail=a,ail2=a2,bP=6+4*s,aP=-46-5*s,bL=-40+4*s,aL_=-26+4*s,jL=(44+4*math.sin(w-.8),6-6*math.sin(w-1.4)),jP=(22+4*math.sin(w-.5),12-6*math.sin(w-1.2)),tete=-12+1.5*s)
    if M=='attaque': # il se cabre, ailes levées, puis fond en avant et lacère des deux mains
        return dict(y=VOL+G(0,-24,-26,26,16,0),x=G(0,-26,-26,34,24,0),pen=G(0,-14,-14,24,16,0),ail=(G(32,36,36,-52,-20,32),G(1,1,1,.95,.85,1),G(0,-4,0,14,-8,0)),bP=G(12,38,42,-46,-20,12),aP=G(-34,-20,-18,-8,-10,-34),bL=G(-34,-104,-106,-46,-40,-34),aL_=G(-14,-84,-86,10,4,-14),jP=(G(0,-12,-12,26,18,0),G(0,16,16,10,6,0)),jL=(G(30,6,6,48,42,30),G(-6,10,10,6,0,-6)),tete=G(0,8,8,-14,-8,0),v='effort' if 2<=i<=8 else 'calme')
    if M=='pouvoir': # il s'élève d'un grand coup d'ailes, jambes en avant, griffes ouvertes ; 4-11 en boucle
        L=min(1,i/4);a,y=bat(2*math.pi*(i-4)/8 if i>=4 else 0,48,-10);a2,_=bat(2*math.pi*(i-4)/8-.35 if i>=4 else 0,48,-10);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        if i<4:a=(cl([(0,38),(1,-40),(4,38)],i),1,8*math.sin(i*1.5));a2=a
        return dict(y=VOL+cl([(0,0),(1,24),(4,-36)],min(i,4))+(14*(y-math.cos(-1.1)) if i>=4 else 0),pen=-10*L,ail=a,ail2=a2,bP=12-58*L+4*s,aP=-34-50*L-5*s,bL=-34-52*L-4*s,aL_=-14-52*L+5*s,jP=(-24*L+3*s,-16*L),jL=(30-26*L+3*s,-6-24*L),tete=4*L+s,v='pouvoir' if i>=2 else 'calme')
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(y=VOL+G(0,34,24,4,0),x=G(0,-26,-20,-8,0),pen=G(0,-20,-12,-2,0),ail=(G(32,-30,6,30,32),G(1,.8,.9,1,1),G(0,14,-10,0,0)),bP=G(12,34,26,16,12),aP=G(-34,-62,-56,-40,-34),bL=G(-34,-70,-56,-38,-34),aL_=G(-14,-50,-36,-16,-14),jP=(G(0,-28,-18,-4,0),G(0,-14,8,2,0)),jL=(G(30,-2,10,26,30),G(-6,-20,0,-4,-6)),tete=G(0,-10,8,3,0),v='douleur' if 1<=i<=8 else 'calme')
def effets(im,q,M,i,devant):
    if not devant and M!='pouvoir': # son ombre reste au sol, plus petite quand il monte
        h=(-q['y'])*.128;r=max(9,21-h*.32);z=((xx-PX-2)/r)**2+((yy-PY+1)/(r*.3))**2<1;im[z]=(10,8,14,120)
    if M=='attaque' and devant and i in(5,6,7): # trois griffures
        for n in range(3):
            z=np.zeros((C,C),np.uint8);x0=100+n*8;cv2.ellipse(z,(x0,86),(22,30),0,-60+(i-5)*20,40,1,2-(i==7));im[z>0]=((255,240,226),(232,120,88),(170,52,48))[i-5]+((250,230,150)[i-5],)
if __name__=='__main__' and 'corrige' not in sys.argv:m.planche(pose,effets,'sasabonsam_planche.png',80)
if __name__=='__main__' and 'corrige' in sys.argv:
    W,H=(700,780);c=corps(m,REPOS,R(0,(0,0),30,60),(W,H));bg=np.full((H,W,3),200,np.float32);o=c[...,:3]+bg*(1-c[...,3:]);Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(D+'/atelier/sasabonsam_corrige.png')
