# Ogun : pose la vraie machette (dessin atelier/ogun_arme_21.png fait d'après une photo) sur le dessin nettoyé. Sorties : ogun_base.png, ogun_corps.png (sans arme), ogun_machette.png (arme seule)
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
from scipy import ndimage as N
G=np.array(Image.open('atelier/ogun_arme_21.png').convert('RGB')).astype(float);P=Image.open('ogun_propre.png').convert('RGB')
O=np.array(P.crop((90,320,390,670)).resize((384,448),Image.LANCZOS)).astype(float);h,w=O.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(float)
def zone(p):
    m=Image.new('L',(w,h));ImageDraw.Draw(m).polygon(p,fill=1);return np.array(m)>0
# corps sans arme : dessin d'origine là où la nouvelle lame est, nouveau dessin là où l'ancienne était, le reste comblé
vieille=zone([(136,125),(152,130),(190,148),(262,196),(305,228),(328,262),(334,300),(300,300),(262,286),(196,238),(158,212),(142,208),(134,166)])
neuve=zone([(136,130),(172,150),(184,154),(345,302),(364,378),(352,376),(150,192),(134,166)])
neuve&=~((X>314)&(Y<299));B=O.copy();B[vieille&~neuve]=G[vieille&~neuve]
main=zone([(60,80),(130,80),(145,112),(152,132),(150,140),(138,138),(135,150),(134,172),(60,172)])
B=cv2.inpaint(np.clip(B,0,255).astype(np.uint8),((vieille&neuve&~main)*255).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(float)
# lame : u le long du dos, v vers le tranchant
dx,dy=.732,.681;U=(X-178)*dx+(Y-160)*dy;V=(X-178)*-dy+(Y-160)*dx
U0,UC,U1=-26,196,246;t=np.clip((U-U0)/(U1-U0),0,1);V=V-3;L=25+27*t**1.2
dans=(U>=U0)&(V>=0)&(V<=L)&(U<=UC+(U1-UC)*V/L)
us=4+(U-U0)/(U1-U0)*266;vs=np.clip(V/L,.3,.78)*(32+4*us/275)
tex=lambda c:N.map_coordinates(G[...,c],[160+us*dy+vs*dx,178+us*dx-vs*dy],order=1)
lame=np.dstack([tex(c) for c in range(3)]);gr=lame.mean(2,keepdims=True);lame=gr*np.array([.97,.98,1.06])*1.18+6
fil=(V>L-6)|(U>UC+(U1-UC)*V/L-4.5);r=N.gaussian_filter(np.random.default_rng(3).normal(size=(h,w)),3);r=r/r.std()
lame=np.where((fil&dans)[...,None],np.array([186,189,196])+r[...,None]*13,lame);lame=np.where(((V<3)&dans)[...,None],lame+14,lame)
arme=np.zeros((h,w,4));arme[dans]=np.dstack([lame,np.full((h,w),255)])[dans]
# virole contre le poing, manche juste derrière
vir=(U>=U0-7)&(U<U0)&(V>=-2)&(V<=27);arme[vir]=np.dstack([np.full((h,w),c+0.) for c in(150,134,104)]+[np.full((h,w),255.)])[vir];arme[vir&(V>19),:3]*=.72
man=(U>=U0-26)&(U<U0-7)&(V>=0)&(V<=25);arme[man]=(58,40,34,255);arme[man&(V<8),:3]=(86,62,50)
bout=zone([(36,70),(76,70),(76,122),(36,116)])&(np.abs(G-G[20,20]).max(2)>60)&(X<74);ys,xs=np.where(bout)
for y,x in zip(ys,xs):arme[y+8,x+11]=(*G[y,x],255)
plein=arme[...,3]>0;bord=N.binary_dilation(plein,np.ones((3,3)),2)&~plein;arme[bord]=(8,8,12,255)
bras=(np.abs(O-O[20,20]).max(2)>40)&(X<150)&(Y<172)&(X<135) # poing et bracelet devant le manche
bras|=main&(O[...,0]>O[...,1]*1.35)
A=arme.copy();A[bras]=0
F=B*(1-A[...,3:]/255)+A[...,:3]*A[...,3:]/255
def pose(im,nom):
    c=P.copy();c.paste(Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((300,350),Image.LANCZOS),(90,320));c.save(nom)
pose(F,'ogun_base.png');pose(B,'ogun_corps.png');Image.fromarray(np.clip(arme,0,255).astype(np.uint8),'RGBA').save('ogun_machette.png')
