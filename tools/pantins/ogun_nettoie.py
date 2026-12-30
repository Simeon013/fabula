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
