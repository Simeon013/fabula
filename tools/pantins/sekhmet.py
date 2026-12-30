"""Sekhmet, déesse lionne d'Égypte, disque solaire et robe rouge sang : découpage et gestes. Écrit sekhmet_planche.png."""
from marionnette import *
CX=250
class Sekhmet(Marionnette):
    def ondule(s,o,k,ph):
        k,e=k if isinstance(k,tuple) else (k,0);y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-s.ry[0])/s.ry[1],0,1);d=k*q**1.4+3*np.sin(ph+q*4)*q;return cv2.remap(o,((x-d-CX)/(1+e*q)+CX).astype(np.float32),y,cv2.INTER_LINEAR)
J=dict(EP=(218,206),CP=(214,306),MP=(248,410),EL=(286,216),CL=(298,308),ML=(318,400),cou=(262,184),taille=(268,318),pP=(224,642),pL=(264,630))
m=Sekhmet('atelier/sekhmet_dieu_b.png',(0,0),658,46,(CX,680),J,(330,280),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];S0=m.src;LOIN=(90,53,34);PEAU,OMBRE,ROUGE,ROMB=(108,64,40),(66,38,28),(124,16,28),(74,8,20);m.f|=(np.ptp(S0,2)<16)&(S0.min(2)>140)&(Y_>560);g=lambda q,n:nd.binary_dilation(q,iterations=n)
haut=P((190,240),(194,206),(202,190),(214,181),(228,181),(240,188),(250,202),(256,218),(254,232),(242,242),(240,262),(236,282),(234,300),(240,318),(192,318),(194,290))
avant=P((192,298),(236,298),(240,328),(250,366),(258,378),(257,396),(268,408),(274,430),(274,450),(262,460),(232,456),(226,438),(226,410),(222,390),(208,352),(194,322))
main_L=P((307,330),(320,346),(326,372),(334,398),(334,430),(326,444),(312,442),(310,400))
p['brasP']=m.sous(m.morceau(haut),m.os((220,208),(214,300),34,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant),m.os((214,306),(222,342),32,PEAU,OMBRE))
p['avL']=m.sous(m.morceau(main_L),m.os((298,308),(314,372),22,LOIN,OMBRE));p['avL']=m.sous(p['avL'],m.os((319,396),(321,424),20,LOIN));p['brasL']=m.os((286,216),(298,308),28,LOIN,OMBRE)
# la robe d'un seul tenant : ce que le bras cache reprend le tissu du bas
bras=g(haut|avant,4);t=S0.copy()
buste=P((214,184),(262,190),(296,226),(312,234),(315,246),(306,272),(303,312),(303,330),(230,330),(232,300),(222,262))
robe=P((228,306),(305,306),(308,360),(311,470),(315,560),(315,600),(290,612),(232,612),(196,606),(178,590),(182,540),(190,450),(193,400),(204,350),(218,322))
z=robe&bras;yy_=np.clip(478+(Y_-320)*.6,470,570).astype(int);t[z]=S0[yy_,np.clip(X_,196,300)][z]*.96;c_=P((222,306),(262,306),(262,330),(222,330))&bras;t[c_]=S0[np.clip(Y_,308,328),np.clip(X_+22,244,290)][c_]
z=buste&bras&(Y_<306);t[z]=ROMB
plein=lambda q:(lambda o:(o.__setitem__((q&bras,3),1),o.__setitem__((q&bras,slice(0,3)),t[q&bras]),o)[2])(m.morceau(q&~main_L,t))
def cerne(o,q):b=q&~nd.binary_erosion(q,iterations=4)&bras;o[b]=(*NOIR,1);return o
p['buste']=cerne(plein(buste),buste);p['robe']=cerne(plein(robe),robe)
p['cape']=m.morceau(P((196,196),(204,174),(228,166),(246,178),(262,206),(274,206),(280,172),(292,182),(306,208),(312,228),(304,236),(280,234),(262,222),(246,204),(232,186),(218,180),(206,186)))
tete=P((182,20),(290,20),(306,66),(306,84),(330,106),(347,124),(344,142),(334,168),(308,172),(290,164),(282,176),(280,196),(274,214),(260,206),(244,184),(228,170),(206,174),(198,190),(194,214),(192,246),(192,294),(180,294),(164,280),(166,200),(180,136),(182,90));p['tete']=m.morceau(tete)
def oeil(o,c,r=1.):
    for a,b,k,e in((292,109,2.1,(20,10,12)),(296,110,1.,c)):o[(((X_-a)/(7*k*r))**2+((Y_-b)/(5.4*k*r))**2<1)&(o[...,3]>.5)]=(*e,1)
    q=np.zeros((m.H,m.W),np.uint8);cv2.line(q,(282,104),(270,100),1,6);o[q>0]=(20,10,12,1)
    return o
oeil(p['tete'],(255,240,170),1.)
p['piedP']=m.sous(m.morceau(P((206,600),(241,600),(241,620),(252,634),(292,658),(305,674),(300,688),(204,688),(198,650))),m.os((226,556),(224,632),26,PEAU,OMBRE))
p['piedL']=m.sous(m.morceau(P((247,600),(280,600),(286,624),(338,646),(337,664),(298,660),(264,642),(248,626))),m.os((264,556),(262,630),24,OMBRE));p['piedL']=m.sous(p['piedL'],m.os((264,642),(296,654),12,OMBRE))
VX,VY,VN=203,42,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/sekhmet_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);n_=P((236,78),(362,78),(362,200),(286,200),(280,176),(252,160),(236,130));b_[~n_]=S0[~n_];m.VIS[v_]=m.morceau(tete|(n_&(X_>286)&(Y_>84)&(Y_<194)),b_)
        if v_!='douleur':oeil(m.VIS[v_],(255,250,190) if v_=='pouvoir' else (255,240,170),1.3 if v_=='pouvoir' else 1.)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-1.2*s,aP=-2+1.4*s,bL=-1.5*s,aL=2*s,ond=2*s,ph=w,tete=1.2*math.sin(w+.7))
    if M=='marche':a,b,d=pieds(i,248,224,264,.52);return dict(y=d,pen=2.5,ond=(-4+7*co,.08*abs(co)),ph=w*2,bP=18*co,aP=-13+8*co,bL=-17*co,aL=-10-7*co,pP=a,pL=b,tete=-2+math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # elle ramène ses griffes près de l'épaule, puis lacère droit devant
        return dict(pen=G(0,-8,-7,12,11,0),x=G(0,-14,-12,20,17,0),bP=G(0,46,50,-84,-34,0),aP=G(-2,-112,-116,-8,-16,-2),bL=G(0,28,28,-18,-10,0),aL=G(0,-70,-70,-40,-34,0),tete=G(0,5,4,-7,-6,0),ond=G(0,9,7,-16,-12,0),ph=w,pP=(G(0,-6,-6,-4,-3,0),0,0),pL=(G(0,4,4,16,12,0),0,0),v='effort' if 2<=i<=8 else 'calme')
    if M=='pouvoir': # elle inspire en se redressant, puis rugit penchée en avant ; 4-11 en boucle
        K_=lambda a,b,c:cl([(0,a),(2,b),(4,c)],min(i,4));z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0;v=math.sin(3*z)*.8 if i>=4 else 0
        return dict(pen=K_(0,-9,11)+s,x=K_(0,-8,6)+v,bP=K_(0,16,30)+2*s,aP=K_(-2,-36,-58)-3*s,bL=K_(0,10,16)+2*s,aL=K_(0,-40,-66)-3*s,tete=K_(0,10,-9)+1.2*v,ond=K_(0,8,-14)+5*s,ph=2*z,pL=(K_(0,2,8),0,0),v='pouvoir' if i>=2 else 'calme')
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=G(0,-12,-7,-1,0),x=G(0,-20,-15,-6,0),ty=G(0,6,5,2,0),tete=G(0,-8,7,3,0),bP=G(0,24,17,6,0),aP=G(-2,-46,-32,-10,-2),bL=G(0,-26,-18,-5,0),aL=G(0,-14,-10,-4,0),ond=G(0,13,7,-4,0),ph=w,v='douleur' if 1<=i<=8 else 'calme')
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(5,6,7): # trois griffures de feu
        for k in range(3):
            for u in range(26):
                b=u/25;al=(b<.55,True,b>.45)[i-5]
                if al:X=PX+25+k*6+9*math.sin(b*2.4);Y=PY-62+36*b+k*2;eclat(im,X,Y,((255,246,206),(255,190,70),(232,88,40))[min(2,int(abs(b-.5)*5))],3 if .25<b<.75 else 2)
if __name__=='__main__':m.planche(pose,effets,'sekhmet_planche.png',72)
