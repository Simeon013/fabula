"""Sobek, seigneur du Nil : corps d'homme, tête et queue de crocodile, couronne à cornes, disque et plumes. Sans arme : il attrape et mord. Écrit sobek_planche.png."""
import threading
from marionnette import *
from jambes import Jambes
TL=threading.local()
class Sobek(Marionnette):
    """la queue, derrière tout, se courbe de plus en plus vers sa pointe ; le pagne s'élargit au pas"""
    def corps(s,q):
        TL.ev=q.get('ev',0);c=super().corps(q);p={**POSE,**q};G=s.B@R(0,(0,0),p['x'],p['y'])@R(p['pen']*.3,s.J['taille'],0,p['ty']);a,b=p.get('queue',(0,0));y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);cx,cy=205,545;r=np.hypot(x-cx,y-cy);t=np.radians(a*np.clip(r/230,0,1.2)**1.2+b*np.clip(r/230,0,1.2)**2.5);co,si=np.cos(t),np.sin(t)
        o=cv2.remap(s.p['queue'],(cx+co*(x-cx)+si*(y-cy)).astype(np.float32),(cy-si*(x-cx)+co*(y-cy)).astype(np.float32),cv2.INTER_LINEAR);w=cv2.warpAffine(o,G[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);return c+w*(1-c[...,3:])
    def ondule(s,o,k,ph):
        y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-470)/140,0,1);d=k*q**1.4+3*np.sin(ph+q*4)*q
        return cv2.remap(o,(252+(x-d-252)/(1+getattr(TL,'ev',0)*q)).astype(np.float32),y,cv2.INTER_LINEAR)
J=dict(EP=(194,330),CP=(168,424),MP=(192,500),EL=(304,330),CL=(316,418),ML=(326,484),cou=(258,280),taille=(256,450),pP=(208,750),pL=(262,735))
m=Sobek('atelier/sobek_dieu_e.png',(0,0),778,55,(236,790),J,(470,140))
def eclaire(a):
    l=a.max(2,keepdims=True);return np.where(l<150,a*(1+.42*np.clip(1-l/150,0,1))+np.clip(l-14,0,12)*.9,a)
m.src=eclaire(m.src);S0=m.src
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];PEAU,OMBRE,LOIN=(112,58,32),(70,32,20),(84,42,24);g=lambda q,n:nd.binary_dilation(q,iterations=n)
clair=g((np.ptp(S0,2)<20)&(S0.min(2)>140),2);haut=P((160,316),(170,302),(190,296),(212,298),(228,306),(236,322),(236,340),(226,354),(212,366),(210,392),(204,410),(202,430),(146,430),(146,362),(158,346))
avant=P((143,404),(204,404),(200,424),(202,450),(208,484),(213,508),(228,524),(234,548),(228,566),(216,572),(190,566),(177,548),(176,518),(170,496),(156,468),(146,436))
p['brasP']=m.sous(m.morceau(haut&~clair),m.os((194,330),(170,424),44,PEAU,OMBRE));p['avP']=m.sous(m.morceau(avant&~clair),m.os((168,424),(176,452),40,PEAU,OMBRE))
avL=P((306,400),(326,410),(328,452),(336,474),(340,492),(349,518),(349,540),(334,558),(320,550),(318,520),(318,498),(312,474),(308,440))
p['avL']=m.sous(m.morceau(avL&~P((300,400),(312,400),(312,440),(300,440))),m.os((316,418),(320,466),26,LOIN,OMBRE));p['brasL']=m.os((304,330),(316,418),36,LOIN,OMBRE)
# le torse, complété sous le bras proche
torse=P((196,286),(208,272),(232,262),(262,292),(292,286),(322,292),(334,326),(340,352),(326,384),(318,392),(316,440),(314,462),(202,462),(204,420),(206,390),(196,350),(188,320))
bras=g(haut|avant,3);B=m.morceau(torse&~bras&~(clair&(X_<222)&(Y_>380)));t=S0.copy()
for y in range(262,462):
    xs=np.where(torse[y]&bras[y])[0]
    if len(xs):x1=xs.max()+3;t[y,xs]=S0[y,np.clip(2*x1-xs,0,300)]*np.clip(.6+(xs-196)/90,.5,.95)[:,None]
q_=torse&(bras|(clair&(X_<222)&(Y_>380)));B[q_,:3]=t[q_];B[q_,3]=1;b_=torse&~nd.binary_erosion(torse,iterations=4)&bras;B[b_]=(*NOIR,1);p['buste']=m.sous(B,m.os((262,262),(262,300),44,(40,104,52),(24,66,36)))
# le pagne blanc, complété sous la main
pag=P((204,430),(314,430),(316,470),(322,540),(329,602),(312,614),(262,618),(224,612),(171,602),(178,548),(194,480));main=g(avant,3);R_=m.morceau(pag&~main);z=pag&main;R_[z,:3]=S0[576,np.clip(X_,184,326)][z];R_[z&(Y_<470),:3]=(168,116,34);R_[z,3]=1;b_=z&~nd.binary_erosion(pag,iterations=4);R_[b_]=(*NOIR,1);p['robe']=R_
# la tête : couronne, perruque et gueule ; la mèche de devant reste sur le collier
tete=P((196,0),(330,0),(330,150),(420,190),(420,240),(395,268),(330,264),(304,268),(294,290),(262,294),(252,276),(238,268),(218,268),(202,276),(186,296),(164,304),(158,330),(160,350),(152,372),(128,372),(126,330),(150,250),(196,180))
p['tete']=m.morceau(tete)
que=P((0,680),(60,676),(108,640),(128,600),(126,510),(200,500),(210,610),(206,700),(160,744),(60,760),(0,730))&~g(avant|haut,2)&~g(pag,1)
jb=P((184,612),(300,612),(300,800),(180,800));Q_=m.morceau(que&~g(jb,1));Q_=m.sous(Q_,m.os((190,545),(190,596),44,(38,92,48),(22,60,34)));p['queue']=Q_
def oeil(o,c,r=1.):
    for k,e in((1.7,(10,14,10)),(1.,c)):o[(((X_-300)/(7*k*r))**2+((Y_-196)/(4.4*k*r))**2<1)&(o[...,3]>.5)]=(*e,1)
    return o
oeil(p['tete'],(255,216,40),1.1)
def jambe(cu,mo,pi,H,G0,A0,l,c):return m.sous(m.morceau(cu),m.os(H,G0,l,c,OMBRE)),m.sous(m.morceau(mo),m.os(G0,(A0[0],A0[1]-14),l-22,c)),m.sous(m.morceau(pi),m.os(A0,(A0[0],A0[1]+8),l-26,c)),H,G0,A0
JP=jambe(P((186,618),(234,618),(234,640),(184,640)),P((186,628),(236,628),(233,680),(226,740),(227,752),(190,752),(186,700),(180,660)),P((190,738),(228,738),(246,752),(280,768),(300,782),(296,797),(240,797),(182,782)),(226,470),(210,630),(208,750),52,PEAU)
JL=jambe(P((240,618),(300,618),(294,640),(240,640)),P((240,626),(298,626),(290,660),(283,700),(283,738),(241,740),(243,690),(240,660)),P((240,726),(284,726),(310,744),(346,756),(352,770),(338,774),(284,772),(262,758),(242,748)),(276,470),(266,628),(262,735),48,LOIN)
j=Jambes(m,JP,JL,(236,256),470,750);p['piedP']=j.plie(JP,JP[3],JP[5],0);p['piedL']=j.plie(JL,JL[3],JL[5],0)
VX,VY,VN=226,136,190;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir'):
    f_=f'{D}/atelier/sobek_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32));n_=P((268,190),(290,178),(300,150),(414,138),(414,322),(330,322),(318,284),(296,268),(268,262));b_[~n_]=S0[~n_];ciel=nd.binary_opening((np.ptp(b_,2)<17)&(b_.min(2)>165)&(b_.max(2)<228),iterations=2)&n_;ciel=g(ciel,2);m.VIS[v_]=m.morceau((tete|(n_&(Y_<310)&~((Y_>272)&(X_<318))))&~ciel,b_)
        if v_!='douleur':oeil(m.VIS[v_],(255,240,120),1.5)
if os.path.exists(f'{D}/atelier/sobek_pouvoir.png'):m.VIS['effort']=m.VIS['pouvoir']
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-2-1.4*s,aP=-3+1.4*s,bL=-1.5*s,aL=-2+2*s,ond=1.5*s,ph=w,queue=(3*s,9*math.sin(w-1)),tete=1.1*math.sin(w+.7),pieces=j.debout(0))
    if M=='marche':J_,d_=j.marche(i,.86);return dict(y=d_,pen=3,ond=3*co,ev=.1+.1*abs(co),ph=w*2,queue=(4+7*s,8+16*math.sin(w-1.1)),bP=17*co,aP=-12+6*co,bL=-18*co,aL=-12-7*co,pieces=J_,tete=-2+math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # il se ramasse, bondit, attrape des deux mains et mord
        return dict(pieces=j.debout(G(0,.4,.5,1.25,1,0),G(0,8,8,16,10,0)),ev=G(0,.04,.05,.22,.16,0),pen=G(0,-9,-10,17,12,0),x=G(0,-14,-16,30,20,0),bP=G(-2,22,26,-66,-50,-2),aP=G(-3,-58,-64,-22,-30,-3),bL=G(0,-60,-70,-84,-56,0),aL=G(-2,-50,-54,-10,-26,-2),tete=G(0,-10,-12,4,2,0),ond=G(0,5,6,-12,-8,0),ph=w,queue=(G(0,6,8,26,16,0),G(0,16,20,34,18,0)),v='effort' if 1<=i<=6 else 'calme')
    if M=='pouvoir': # ses deux bras s'ouvrent comme une gueule, il rugit, la queue se dresse ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(pieces=j.debout(.35*L),ev=.06*L,pen=-3*L,bP=-2-44*L+3*s,aP=-3-22*L+3*s,bL=-112*L-3*s,aL=-2-24*L-4*s,tete=-7*L+1.5*s,ond=4*s*L,ph=z,queue=(24*L+4*s,34*L+12*s),v='pouvoir' if i>=2 else 'effort')
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pieces=j.debout(G(0,.6,.5,.2,0)),ev=G(0,.08,.06,.02,0),pen=G(0,-12,-7,-1,0),x=G(0,-20,-16,-6,0),ty=G(0,7,6,2,0),tete=G(0,-8,7,3,0),bP=G(-2,20,14,6,-2),aP=G(-3,-40,-30,-10,-3),bL=G(0,-30,-20,-6,0),aL=G(-2,-36,-24,-8,-2),ond=G(0,10,5,-3,0),ph=w,queue=(G(0,14,10,4,0),G(0,26,14,6,0)),v='douleur' if 1<=i<=8 else 'calme')
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and i in(5,6,7): # l'eau du Nil gicle sous la morsure
        k=i-5
        for r,c in((36,(24,70,130)),(33,(60,150,206)),(30,(214,244,252))):
            for a in range(-58+k*20,46+k*6,2):
                b=math.radians(a)
                if k<2 or a%6==0:eclat(im,PX+12+r*math.cos(b)*1.1,PY-56+r*math.sin(b)*1.2,c)
if __name__=='__main__':m.planche(pose,effets,'sobek_planche.png',72)
