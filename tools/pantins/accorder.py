"""Accorde un dessin détouré au style des autres Légendes : même taille, pixels nets, couleurs limitées, contour sombre.
accorder(chemin, haut, fin, couleurs, contour, blanc) : haut = hauteur sur la carte, fin = pixels du dessin par pixel de carte (1 = comme les anciennes)"""
import sys;import numpy as np;from PIL import Image;from scipy import ndimage as nd
CONTOUR=(18,12,20)
def accorder(f,haut,fin=1,couleurs=28,contour=1,blanc=255):
    im=Image.open(f).convert('RGBA');a=np.array(im).astype(float);al=a[...,3:]/255
    H=round(haut*fin)-2*contour;W=max(1,round(im.width*H/im.height))
    # moyenne de surface, transparence comprise : chaque pixel résume fidèlement ce qu'il couvre
    r=lambda v:np.array(Image.fromarray(v.astype(np.float32)).resize((W,H),Image.BOX))
    A=r(al[...,0]);C=np.dstack([r(a[...,i]*al[...,0]) for i in range(3)])/np.maximum(A,.02)[...,None]
    m=A>.5;o=Image.fromarray(np.clip(C,0,255).astype(np.uint8))
    pal=Image.fromarray(np.clip(C,0,255).astype(np.uint8)[m][None]).quantize(couleurs,Image.MEDIANCUT,kmeans=3)
    o=np.array(o.quantize(palette=pal,dither=0).convert('RGB')).astype(float)
    # blancs moins éclatants, comme sur les autres figurines ; les tons moyens et la peau ne bougent pas
    l=o.max(2,keepdims=True);o=np.where(l>170,o*(170+(l-170)*(blanc-170)/85)/np.maximum(l,1),o)
    e=contour;R=np.zeros((H+2*e,W+2*e,4),np.uint8);M=np.pad(m,e);R[e:H+e,e:W+e,:3]=o;R[...,3]=M*255
    if e:v=nd.binary_dilation(M,iterations=e)&~M;R[v]=(*CONTOUR,255)
    R[R[...,3]==0]=0;return Image.fromarray(R)
if __name__=='__main__':
    r=accorder(sys.argv[1],float(sys.argv[3]),int(sys.argv[4]),contour=int(sys.argv[4]),blanc=236);r.save(sys.argv[2]);print(r.size)
