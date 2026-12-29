"""Dan : corps du dessin A (dan_bas.png, repère de A) + cou et tête du dessin C (dan_sans_queue.png). Un point (x,y) de C tombe en (x+87,y-20) dans A."""
import numpy as np,cv2;from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('dan_A.png').convert('RGB')).astype(np.float32);H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W];bg=np.median(a[:6].reshape(-1,3),0);mx,sa=a.max(2),a.max(2)-a.min(2)
z=(np.abs(a-bg).max(2)<30)&(sa<16)|((Y>440)&(sa<14)&(mx>95));l,n=nd.label(z);t=nd.sum(z,l,range(n+1));m=~np.isin(l,[i for i in range(1,n+1) if t[i]>200])
P=lambda *p:(lambda q:(cv2.fillPoly(q,[np.array(p,np.int32)],1),q>0)[1])(np.zeros((H,W),np.uint8))
m&=~P((392,0),(392,338),(414,366),(440,372),(452,398),(580,398),(600,440),(704,440),(704,0));l,n=nd.label(m);m=l==1+np.argmax(nd.sum(m,l,range(1,n+1)))
b=(a[...,2]>a[...,0]*1.12)&(sa<95)&(mx<150);g=a.copy();g[b]=np.clip(a[b]*np.array((.80,.98,1.34)),0,255) # même bleu que la tête
Image.fromarray(np.dstack([g*m[...,None],m*255.]).astype(np.uint8)).save('dan_bas.png')
if __name__=='__main__':
    import sys;c=np.array(Image.open('dan_sans_queue.png')).astype(np.float32);R=np.zeros((720,820,3),np.float32);R[:]=(206,208,212);k=m;R[60:60+H,20:20+W][k]=g[k]
    n=P((0,0),(704,0),(704,640),(0,640));hc=c.shape[0];C=np.zeros(c.shape[:2],np.uint8);cv2.fillPoly(C,[np.array([(398,523),(478,523),(490,500),(496,470),(505,420),(480,350),(704,350),(704,0),(230,0),(230,180),(270,345),(316,338),(330,380),(344,412),(344,440),(344,470),(360,500)],np.int32)],1);k=(C>0)&(c[...,3]>0);ys,xs=np.where(k);R[ys+40,xs+107]=c[ys,xs,:3]
    Image.fromarray(R.astype(np.uint8)).save(sys.argv[1])
