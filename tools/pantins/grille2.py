"""grille2.py dessin.png x0 y0 x1 y1 zoom sortie.png : morceau agrandi avec un quadrillage tous les 20 px, pour placer les articulations"""
import sys;from PIL import Image,ImageDraw
f,*b,k,o=sys.argv[1:];b=[int(v) for v in b];k=int(k);a=Image.open(f).convert('RGB').crop(b).resize(((b[2]-b[0])*k,(b[3]-b[1])*k),0);d=ImageDraw.Draw(a)
for x in range(b[0]//20*20+20,b[2],20):q=(x-b[0])*k;d.line((q,0,q,a.height),fill=(0,220,255) if x%100 else (255,255,0));d.text((q+2,2),str(x),fill=(255,0,0))
for y in range(b[1]//20*20+20,b[3],20):q=(y-b[1])*k;d.line((0,q,a.width,q),fill=(0,220,255) if y%100 else (255,255,0));d.text((2,q+2),str(y),fill=(255,0,0))
a.save(o)
