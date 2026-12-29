"""grille.py dessin.png sortie.png : quadrillage tous les 50 px pour repérer les articulations"""
import sys;from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);im=Image.open(sys.argv[1]).convert('RGB').resize((1440,1920),0);d=ImageDraw.Draw(im);z=2.5
for v in range(0,776,25):
    c=(255,0,200) if v%50==0 else (90,200,220)
    if v<576:d.line((v*z,0,v*z,1920),fill=c);v%50==0 and [d.text((v*z+2,y),str(v),font=F,fill=(255,0,0)) for y in(0,960)]
    d.line((0,v*z,1440,v*z),fill=c);v%50==0 and [d.text((x,v*z+1),str(v),font=F,fill=(255,0,0)) for x in(0,1400)]
im.save(sys.argv[2])
