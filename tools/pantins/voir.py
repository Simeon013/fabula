"""voir.py sortie.png [lignes] : agrandit la planche pour contrôler chaque image"""
import sys;from PIL import Image
im=Image.open('mawulisa_planche.png');L=[int(c) for c in(sys.argv[2] if len(sys.argv)>2 else '01234')];z=2 if len(L)>2 else 3
W=Image.new('RGB',(6*130*z,len(L)*2*125*z),(96,128,84))
for a,r in enumerate(L):
    for i in range(12):
        f=im.crop((i*160+22,r*160+22,i*160+152,r*160+147));f=f.resize((130*z,125*z),0);W.paste(f,(i%6*130*z,(a*2+i//6)*125*z),f)
W.save(sys.argv[1])
