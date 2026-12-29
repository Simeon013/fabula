"""feuille.py planche.png sortie.png : toute la planche sur fond d'herbe, et contrôle des débordements de case"""
import sys,numpy as np;from PIL import Image
im=Image.open(sys.argv[1]);a=np.array(im)[...,3]
for r in range(5):
    for i in range(12):
        c=a[r*160:r*160+160,i*160:i*160+160];b=[n for n,l in(('haut',c[0]),('bas',c[-1]),('gauche',c[:,0]),('droite',c[:,-1])) if l.max()>0]
        if b:print('déborde',r,i,b)
W=Image.new('RGB',im.size,(96,128,84));W.paste(im,(0,0),im);W.save(sys.argv[2])
