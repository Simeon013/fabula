"""zoom.py cle sortie.png r,c r,c … : quelques cases d'une planche, agrandies quatre fois"""
import sys;from PIL import Image
k,o,*L=sys.argv[1:];im=Image.open(f'{k}_planche.png');W=Image.new('RGB',(450*min(4,len(L)),450*((len(L)+3)//4)),(110,146,92))
for i,q in enumerate(L):r,c=map(int,q.split(','));a=im.crop((c*160+15,r*160+10,c*160+165,r*160+160)).resize((450,450),0);W.paste(a,(i%4*450,i//4*450),a)
W.save(o)
