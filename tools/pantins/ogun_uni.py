# Ogun : zone de l'arme redessinée d'un seul trait (atelier/ogun_uni.png), remise aux couleurs du dessin. Sorties : ogun_base.png et ogun_corps2.png (sans arme)
from PIL import Image,ImageDraw
import numpy as np
from scipy import ndimage as N
P=np.array(Image.open('ogun_base_v2.png').convert('RGB')).astype(float);C=np.array(Image.open('ogun_corps.png').convert('RGB')).astype(float)
g=np.array(Image.open('atelier/ogun_uni.png').convert('RGB'));l,n=N.label(g.min(2)>236);t=N.sum(l>0,l,range(n+1));fond=np.isin(l,[i for i in range(1,n+1) if t[i]>60])
u=np.array(Image.fromarray(g).resize((300,350),Image.LANCZOS)).astype(float);f=np.array(Image.fromarray((fond*255).astype(np.uint8)).resize((300,350),Image.BILINEAR))/255
o=P[320:670,90:390];gris=P[330,420];m=Image.new('L',(300,350));ImageDraw.Draw(m).polygon([(48,98),(70,98),(172,186),(172,226),(158,216),(40,132)],fill=1);arme=np.array(m)>0
ok=(f<.02)&(np.abs(o-gris).max(2)>40)&~N.binary_dilation(arme,iterations=4)
X=np.c_[u[ok],np.ones(ok.sum())];M=np.linalg.lstsq(X,o[ok],rcond=None)[0];v=np.clip(np.c_[u.reshape(-1,3),np.ones(300*350)]@M,0,255).reshape(u.shape)
lame=u.copy();gl=np.array(m)>0
sat=np.ptp(u,2)<34;fer=N.binary_opening(sat&N.binary_dilation(gl,iterations=3)&(f<.3));v[fer]=u[fer]*.93
v=v*(1-f[...,None])+gris*f[...,None]
out=P.copy();out[322:600,90:390]=v[2:280];Image.fromarray(out.astype(np.uint8)).save('ogun_base.png')
co=out.copy();q=Image.new('L',(P.shape[1],P.shape[0]));d=ImageDraw.Draw(q);d.polygon([(192,450),(196,436),(210,422),(344,540),(347,556),(346,614),(334,606)],fill=1);d.polygon([(120,380),(146,380),(146,424),(120,424)],fill=1);z=N.binary_dilation(np.array(q)>0,iterations=2)
main=Image.new('L',(P.shape[1],P.shape[0]));ImageDraw.Draw(main).polygon([(146,385),(195,385),(206,415),(207,428),(196,436),(192,452),(146,452)],fill=1);z&=~(np.array(main)>0)
bleed=C.copy();ref=(out-C)[330:600,150:340];co[z]=C[z]+0;co[380:424,120:145]=P[330,420];Image.fromarray(co.astype(np.uint8)).save('ogun_corps2.png')
