"""zoom.py planche.png sortie.png r,i r,i ... : images choisies en très grand, pour contrôler les raccords"""
import sys;from PIL import Image
im=Image.open(sys.argv[1]);L=[tuple(map(int,a.split(','))) for a in sys.argv[3:]];W=Image.new('RGB',(4*500,(len(L)+3)//4*560),(96,128,84))
for n,(r,i) in enumerate(L):f=im.crop((i*160+22,r*160+36,i*160+122,r*160+148)).resize((500,560),0);W.paste(f,(n%4*500,n//4*560),f)
W.save(sys.argv[2])
