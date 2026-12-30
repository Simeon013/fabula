"""Le grand fromager du pouvoir d'Asase Yaa : dessin de Flux détouré et réduit. Écrit img/effets/fromager.png."""
import os;import numpy as np;from PIL import Image;from scipy import ndimage as nd
D=os.path.dirname(os.path.abspath(__file__));a=np.array(Image.open(D+'/atelier/fromager.png').convert('RGB')).astype(np.float32)
bg=np.median(a[:8].reshape(-1,3),0);z=(np.abs(a-bg).max(2)<26)|(a.min(2)>112);l,n=nd.label(z);b=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0};t=nd.sum(z,l,range(n+1));b|={i for i in range(1,n+1) if t[i]>60};v=~nd.binary_dilation(np.isin(l,list(b)));l,n=nd.label(v);v=l==1+int(np.argmax(nd.sum(v,l,range(1,n+1))))
y,x=np.where(v);a=a[y.min():y.max()+1,x.min():x.max()+1];v=v[y.min():y.max()+1,x.min():x.max()+1];W=270;H=round(W*v.shape[0]/v.shape[1])
r=lambda q:np.array(Image.fromarray(q.astype(np.float32)).resize((W,H),Image.BOX));al=r(v*1.);c=np.dstack([r(a[...,k]*v) for k in range(3)])/np.maximum(al,.02)[...,None];M=np.zeros((H+4,W+4),bool);M[2:-2,2:-2]=al>.5
o=np.zeros((H+4,W+4,4),np.uint8);o[2:-2,2:-2,:3]=np.array(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).quantize(32,Image.MEDIANCUT,kmeans=3).convert('RGB'));o[...,3]=M*255;b=nd.binary_dilation(M,iterations=1)&~M;o[b]=(16,20,14,255);o[~(M|b)]=0
Image.fromarray(o).save(D+'/../../img/effets/fromager.png',optimize=True);print(o.shape)
