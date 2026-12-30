"""La grande aile d'Horus : détourée, réduite au grain du jeu -> img/effets/aile.png et aile_loin.png (l'autre aile, dans l'ombre). Affiche le point d'attache."""
import os,numpy as np;from PIL import Image;from scipy import ndimage as nd
D=os.path.dirname(os.path.abspath(__file__));a=np.array(Image.open(D+'/atelier/horus_aile.png').convert('RGB')).astype(float);bg=np.median(a[:6].reshape(-1,3),0)
v=~((np.abs(a-bg).max(2)<34)&(np.ptp(a,2)<22));l,n=nd.label(v);v=l==1+np.argmax(nd.sum(v,l,range(1,n+1)))
y,x=np.where(v);x0,y0=x.min(),y.min();a=a[y0:y.max()+1,x0:x.max()+1];v=v[y0:y.max()+1,x0:x.max()+1];K=2.1;w,h=int(a.shape[1]/K),int(a.shape[0]/K)
r=lambda q:np.array(Image.fromarray(q.astype(np.float32)).resize((w,h),Image.BOX));al=r(v);c=np.dstack([r(a[...,i]*v) for i in range(3)])/np.maximum(al,.05)[...,None];m=np.pad(al>.45,2);c=np.pad(np.clip(c*1.22+8,0,255),((2,2),(2,2),(0,0)))
c=np.array(Image.fromarray(c.astype(np.uint8)).quantize(48,Image.MEDIANCUT,kmeans=3).convert('RGB'));b=nd.binary_dilation(m)&~m
for n_,k in(('aile',1.),('aile_loin',.66)):o=np.zeros((*m.shape,4),np.uint8);o[m,:3]=(c[m]*k).astype(np.uint8);o[b]=(18,12,20,255);o[m,3]=255;Image.fromarray(o).save(f'{D}/../../img/effets/{n_}.png',optimize=True)
print(m.shape[::-1],'attache',round((468-x0)/K+2),round((352-y0)/K+2))
