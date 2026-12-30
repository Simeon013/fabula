# Ogun : retire la deuxième lame dessinée par erreur (son manche ressortait derrière le dos). Entrée atelier/ogun_dieu.png, sortie ogun_base.png
from PIL import Image,ImageDraw
import numpy as np
a=np.array(Image.open('atelier/ogun_dieu.png').convert('RGB'));H,L=a.shape[:2]
def poly(P,ox,oy):
    m=Image.new('L',(L,H));ImageDraw.Draw(m).polygon([(ox+x/4,oy+y/4) for x,y in P],fill=1);return np.array(m)>0
d=lambda P:poly([(x-660,y) for x,y in P],320,370);g=lambda P:poly(P,70,270)
lame=d([(742,92),(960,60),(1400,480),(1400,745),(1000,745),(800,480),(790,440),(776,320),(752,215)])
poing=d([(764,84),(868,60),(935,180),(922,255),(888,280),(850,293),(815,290),(790,272),(772,235),(765,190)])
bracelet=d([(700,0),(870,0),(868,62),(768,98),(738,100)])
manche=g([(30,70),(140,70),(226,176),(232,215),(244,310),(150,300),(30,220)])|g([(470,345),(503,388),(489,418),(484,440),(468,440)])
m=(lame&~poing&~bracelet)|manche
fond=np.array(Image.fromarray(a).crop((400,300,440,340))).reshape(-1,3).mean(0);a[m]=fond
Image.fromarray(a).save('ogun_base.png')
# Prise en main : le manche traverse vraiment le poing. Le bout du manche (dessiné par l'outil, pris sur la lame en trop) ressort derrière la main,
# dans l'axe de la lame ; la lame est un peu plus grande.
src=np.array(Image.open('atelier/ogun_dieu.png').convert('RGB'))
def zone(P):
    m=Image.new('L',(L,H));ImageDraw.Draw(m).polygon(P,fill=1);return np.array(m)>0
ys,xs=np.where(zone([(80,288),(106,288),(124,311),(127,318),(127,345),(118,342),(80,326)])&(np.abs(src.astype(int)-fond).max(2)>45))
fondm=np.abs(a.astype(int)-fond).max(2)<26
DX,DY=35,77
for y,x in zip(ys,xs):
    if fondm[y+DY,x+DX] or x+DX<146:a[y+DY,x+DX]=src[y,x]
arme=zone([(205,479),(203,474),(229,438),(236,440),(300,480),(322,500),(338,522),(347,552),(320,553),(295,545),(262,520),(222,484),(214,480)])
from scipy import ndimage as N
col=a.astype(int);gris=(np.ptp(col,2)<26)&(col.max(2)>45)&(np.arange(L)[None]>226)&arme # lame seule, sans bouts de jupe, puis son contour
gris=N.binary_opening(gris);l_,n_=N.label(gris);gris=N.binary_fill_holes(l_==1+np.argmax(N.sum(gris,l_,range(1,n_+1))));bord=N.binary_dilation(gris,np.ones((3,3)),2)&~gris
garde=arme&(np.arange(L)[None]<236);a2=a.copy();a2[bord&~garde]=(8,8,12);arme=garde|gris|bord
im=Image.fromarray(np.dstack([a2,(arme*255).astype(np.uint8)]),'RGBA');K=1.25;cx,cy=206,451
im=im.transform((L,H),Image.AFFINE,(1/K,0,cx-cx/K,0,1/K,cy-cy/K),Image.NEAREST)
o=Image.fromarray(a).convert('RGBA');o.alpha_composite(im);o.convert('RGB').save('ogun_base.png');im.save('ogun_lame.png')
