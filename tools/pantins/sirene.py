"""Mami Wata : le haut du dessin « envoûtante » (essai4) sur la vraie queue du dessin précédent (essai2)."""
import numpy as np,cv2,sys;from PIL import Image
from scipy import ndimage as nd
H,W=768,660;DX,DY=int(sys.argv[2]) if len(sys.argv)>2 else 42,int(sys.argv[3]) if len(sys.argv)>3 else -40
def lit(f):
    a=np.array(Image.open(f).convert('RGB')).astype(np.uint8);o=np.zeros((H,W,3),np.uint8);bg=np.median(a[:6].reshape(-1,3),0);o[:]=bg;o[:,:a.shape[1]]=a;d=np.abs(o.astype(int)-bg).max(2);s=o.max(2).astype(int)-o.min(2);f=(d<30)&(s<16);l,n=nd.label(f);t=nd.sum(f,l,range(n+1));return o,~np.isin(l,[i for i in range(1,n+1) if t[i]>30])
def poly(*p):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
h,mh=lit('mamiwata_essai4.png');q,mq=lit('mamiwata_essai2.png')
queue=mq&poly((186,398),(205,398),(240,412),(300,404),(322,398),(326,410),(326,452),(318,482),(296,520),(290,600),(380,625),(400,560),(500,525),(576,525),(576,740),(140,740),(140,480))
hanches=poly((226,364),(256,370),(286,374),(296,366),(312,372),(334,377),(350,362),(360,350),(366,352),(368,400),(440,400),(440,768),(0,768),(0,400),(218,400),(224,384)) # ce qu'on enlève : jambes et vieille queue
haut=mh&~hanches;l,n=nd.label(haut);haut=l==1+np.argmax(nd.sum(haut,l,range(1,n+1)))
o=np.zeros((H,W,3),np.uint8);o[:]=(206,208,212)
z=np.roll(nd.binary_erosion(queue,iterations=2),(DY,DX),(0,1));Q=np.roll(q,(DY,DX),(0,1));AX=int(sys.argv[4]) if len(sys.argv)>4 else 600
X=np.arange(W);s_=AX-X;ok=(s_>=0)&(s_<W);z2=np.zeros_like(z);Q2=np.zeros_like(Q);z2[:,ok]=z[:,s_[ok]];Q2[:,ok]=Q[:,s_[ok]];z,Q=z2,Q2 # la nageoire part derrière elle, à l'opposé de son regard
taille=poly((232,358),(296,340),(340,352),(364,346),(366,372),(300,380),(232,376))&~haut;b=nd.binary_dilation(z|taille,iterations=2);o[b]=(8,8,14);o[taille]=(10,30,66);o[z]=Q[z]
o[nd.binary_dilation(haut,iterations=3)&(z|taille)]=(10,14,28);o[haut]=h[haut] # ombre du corps sur la queue
Image.fromarray(o).save(sys.argv[1])

c=np.zeros((H,W,4),np.uint8);k=b|z;c[k]=np.dstack([o,np.full((H,W),255)])[k];Image.fromarray(c).save('mamiwata_queue.png')
c=np.zeros((H,W,4),np.uint8);c[haut]=np.dstack([h,np.full((H,W),255)])[haut];Image.fromarray(c).save('mamiwata_haut.png')
