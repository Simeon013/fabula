"""Isis, déesse égyptienne de la magie, disque solaire et cornes, robe de lin blanc : découpage et gestes. Écrit isis_planche.png."""
from marionnette import *
from sekhmet import Sekhmet
CX=262;J=dict(EP=(228,288),CP=(226,390),MP=(248,494),EL=(288,298),CL=(300,392),ML=(316,492),cou=(260,240),taille=(274,390),pP=(230,708),pL=(272,698))
class Isis(Sekhmet):pass
m=Isis('atelier/isis_dieu_b.png',(0,0),734,49.5,(CX,746),J,(404,280),900)
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W];S0=m.src;PEAU,OMBRE,LOIN,LIN=(112,46,24),(66,26,18),(92,38,22),(206,206,216);g=lambda q,n:nd.binary_dilation(q,iterations=n)
haut=P((207,292),(212,278),(224,270),(240,272),(254,284),(262,298),(258,314),(248,324),(249,392),(230,402),(206,396),(206,330))
avant=P((206,382),(247,382),(248,414),(254,440),(262,458),(267,480),(265,512),(257,525),(244,524),(226,516),(223,480),(214,440),(207,410))
main_L=P((310,430),(317,444),(326,470),(328,500),(319,514),(311,512))
buste=P((214,268),(250,258),(284,262),(306,296),(318,316),(316,340),(305,378),(306,394),(238,394),(242,360),(238,320),(222,290))
robe=P((240,379),(309,379),(308,404),(311,440),(313,520),(315,600),(321,670),(319,678),(290,683),(212,681),(181,673),(184,630),(190,540),(196,440),(206,410),(226,396))
m.f&=~(robe|buste);m.f|=(np.ptp(S0,2)<12)&(S0.min(2)>150)&(Y_>684)
fond_=(np.ptp(S0,2)<14)&(np.abs(S0-S0[20,20]).max(2)<30)&~robe&~buste;peau=lambda z:m.morceau(z&~g(fond_,1)&~((S0.min(2)>150)))
p['brasP']=m.sous(peau(haut),m.os((228,290),(226,386),33,PEAU,OMBRE));p['avP']=m.sous(peau(avant),m.os((226,390),(232,424),30,PEAU,OMBRE))
p['avL']=m.sous(peau(main_L),m.os((300,392),(314,462),20,LOIN,OMBRE));p['avL']=m.sous(p['avL'],m.os((318,486),(320,498),15,LOIN));p['brasL']=m.os((288,298),(300,392),26,LOIN,OMBRE)
b_=np.zeros((m.H,m.W),np.uint8);cv2.line(b_,(303,424),(321,418),1,9);z=(b_>0)&(p['avL'][...,3]>.5);p['avL'][z]=(214,156,48,1)
# le lin caché par le bras reprend les plis du bas
bras=g(haut|avant,4);t=S0.copy();z=robe&bras;yy_=np.clip(566+(Y_-400)*.7,560,650).astype(int);t[z]=S0[yy_,np.clip(X_,194,300)][z]*np.clip(.72+(X_-196)/130,.7,1)[z][:,None]
z=robe&bras&(Y_<404);t[z]=(150,22,28);z=buste&bras&(Y_<382);t[z]=np.array(LIN)*np.clip(.62+(X_-236)/70,.6,1)[z][:,None]
def plein(q):o=m.morceau(q&~main_L,t);z=q&bras;o[z,3]=1;o[z,:3]=t[z];b=q&~nd.binary_erosion(q,iterations=4)&bras;o[b]=(*NOIR,1);return o
p['buste']=plein(buste);p['robe']=plein(robe);p['buste']=m.sous(p['buste'],m.os((262,226),(264,272),32,PEAU,OMBRE))
p['cape']=m.morceau(P((203,296),(210,266),(236,246),(258,262),(276,262),(284,256),(300,276),(313,302),(306,313),(290,312),(274,304),(260,292),(242,276),(224,271),(212,280),(208,298)))
tete=P((200,6),(302,6),(302,104),(284,118),(300,136),(312,160),(320,200),(312,238),(290,240),(280,236),(277,262),(277,314),(261,314),(258,262),(246,246),(232,250),(212,266),(206,290),(208,392),(192,392),(187,300),(196,240),(202,180),(201,145),(210,124),(226,108),(208,90));p['tete']=m.morceau(tete)
def oeil(o,c=None):
    for a,b,rx,ry,k in((291,183,11,6,(14,8,12)),(293,183.5,6.5,4.6,(238,234,226)),(295,183.5,3.4,4.8,(14,8,12))) if c is None else((291,183,12,7.5,(14,8,12)),(293,183,8,5.4,c)):o[((X_-a)/rx)**2+((Y_-b)/ry)**2<1]=(*k,1)
    return o
oeil(p['tete'])
# les cornes : un trait plus fort, un peu plus ouvert, pour qu'elles se lisent en petit
o_=p['tete'];corn=np.zeros((m.H,m.W,4),np.float32)
for e_,c_ in((25,NOIR),(14,(250,238,214))):
    for s_ in(-1,1):
        L_=np.array([(255+s_*x,y) for x,y in((8,104),(26,96),(38,80),(45,60),(47,36),(44,14))],np.int32);t_=np.zeros((m.H,m.W),np.uint8);cv2.polylines(t_,[L_],False,1,e_);corn[t_>0]=(*c_,1)
z=(corn[...,3]>0)&~(((X_-255)/31)**2+((Y_-65)/31)**2<1)&(Y_<108);cornes=z;o_[z]=corn[z]
p['piedP']=m.sous(m.morceau(P((214,683),(249,683),(249,700),(264,716),(300,730),(313,742),(307,752),(210,750),(208,720))),m.os((232,620),(231,696),24,PEAU,OMBRE))
p['piedL']=m.sous(m.morceau(P((256,683),(291,683),(291,698),(308,714),(345,726),(346,738),(314,738),(286,722),(264,708))),m.os((272,620),(272,694),22,LOIN));p['piedL']=m.sous(p['piedL'],m.os((274,712),(310,726),12,LOIN))
VX,VY,VN=192,108,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/isis_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32);n_=P((268,160),(326,150),(326,244),(280,244),(276,220));b_[~n_]=S0[~n_];m.VIS[v_]=m.morceau(tete|(n_&(Y_<242)),b_)
        m.VIS[v_][cornes]=corn[cornes]
        if v_=='pouvoir':oeil(m.VIS[v_],(150,250,240))
        elif v_=='effort':oeil(m.VIS[v_])
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3*s,bP=-1.2*s,aP=-2+1.4*s,bL=-1.5*s,aL=2*s,ond=2*s,ph=w,tete=1.1*math.sin(w+.7))
    if M=='marche':a,b,d=pieds(i,250,230,272,.5,118,128);return dict(y=d,pen=1.5,ond=(-4+6*co,.07*abs(co)),ph=w*2,bP=16*co,aP=-11+7*co,bL=-15*co,aL=-9-6*co,pP=a,pL=b,tete=-1+.9*math.sin(2*w))
    G=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # la croix de vie s'allume dans sa main, ramenée au cœur puis tendue
        return dict(pen=G(0,-5,-5,7,6,0),x=G(0,-8,-8,11,9,0),bP=G(0,14,12,-70,-60,0),aP=G(-2,-112,-112,-14,-20,-2),bL=G(0,16,16,-14,-10,0),aL=G(0,-40,-40,-24,-20,0),tete=G(0,4,3,-4,-3,0),ond=G(0,8,6,-13,-9,0),ph=w,pL=(G(0,3,3,12,9,0),0,0),v='effort' if 3<=i<=8 else 'calme')
    if M=='pouvoir': # elle élève les deux mains ouvertes devant elle ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z) if i>=4 else 0
        return dict(y=-3*s*L,pen=-3*L,bP=-46*L-2*s,aP=-2-66*L-3*s,bL=-66*L-2*s,aL=-40*L-3*s,tete=-7*L+s,ond=(6*s*L,.05*L),ph=z,v='pouvoir' if i>=2 else 'calme')
    G=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=G(0,-11,-6,-1,0),x=G(0,-18,-14,-5,0),ty=G(0,6,5,2,0),tete=G(0,-7,6,3,0),bP=G(0,22,16,6,0),aP=G(-2,-44,-32,-10,-2),bL=G(0,-24,-16,-5,0),aL=G(0,-16,-12,-4,0),ond=G(0,12,7,-4,0),ph=w,v='douleur' if 1<=i<=8 else 'calme')
def main_P(q):
    J=m.J;U=m.B@R(0,(0,0),q['x'],q['y'])@R(q['pen'],J['taille'],0,q['ty']);x,y,_=U@R(q['bP'],J['EP'])@R(q['aP'],J['CP'])@np.array((*J['MP'],1.));return x/K,y/K
ANKH=["  ###  "," #   # "," #   # ","  # #  ","#######","  ###  ","   #   ","   #   ","   #   ","   #   "]
def effets(im,q,M,i,devant):
    if M=='attaque' and devant and 2<=i<=9:
        x,y=main_P(q);x,y=int(x)-5,int(y)-14
        for r in(1,0): # contour, puis l'or
            for b,l in enumerate(ANKH):
                for a,c in enumerate(l):
                    if c=='#':
                        X,Y=x+a*2,y+b*2
                        if r:im[max(0,Y-1):Y+3,max(0,X-1):X+3]=(*CONTOUR,255)
                        else:im[Y:Y+2,X:X+2]=((255,246,196,255) if (a+b)%5==0 or i in(5,6) else (240,186,62,255))
        if i in(5,6,7):
            for k in range(8):b=k*math.pi/4;d=(9,14,19)[i-5];eclat(im,x+6+d*math.cos(b),y+7+d*math.sin(b),((150,240,236),(255,240,180))[k%2],2)
if __name__=='__main__':m.planche(pose,effets,'isis_planche.png',72)
