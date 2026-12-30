"""Le Tabouret d'or du pouvoir de Yaa Asantewaa : dessin fait d'après un poids à or akan (Met, objet 317686, domaine public), détouré et réduit. Écrit img/effets/tabouret.png."""
import sys,os;import numpy as np;from PIL import Image;from scipy import ndimage as nd
D=os.path.dirname(os.path.abspath(__file__));f=sys.argv[1] if len(sys.argv)>1 else D+'/atelier/tabouret.png'
a=np.array(Image.open(f).convert('RGB')).astype(np.float32);sat=a.max(2)-a.min(2);v=(sat>34)|(a.max(2)<70);v=nd.binary_opening(v,iterations=1);l,n=nd.label(nd.binary_dilation(v,iterations=3));t=nd.sum(v,l,range(1,n+1));v&=l==1+int(np.argmax(t))
fond=~v;l,n=nd.label(fond);t=nd.sum(fond,l,range(n+1));v|=(t[l]<120)&fond
y,x=np.where(v);a=a[y.min():y.max()+1,x.min():x.max()+1];v=v[y.min():y.max()+1,x.min():x.max()+1];W=112;H=round(W*v.shape[0]/v.shape[1])
r=lambda q:np.array(Image.fromarray(q.astype(np.float32)).resize((W,H),Image.BOX));al=r(v*1.);c=np.dstack([r(a[...,k]*v) for k in range(3)])/np.maximum(al,.02)[...,None];m=al>.5
if len(sys.argv)>1:g=c.mean(2,keepdims=True)/150;c=np.clip(np.array((250,186,64))*g,0,255) # essai d'après la photo
o=np.zeros((H+4,W+4,4),np.uint8);M=np.zeros((H+4,W+4),bool);M[2:-2,2:-2]=m
q=np.array(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).quantize(20,Image.MEDIANCUT,kmeans=3).convert('RGB'));o[2:-2,2:-2,:3]=q;o[...,3]=M*255;b=nd.binary_dilation(M,iterations=1)&~M;o[b]=(38,16,14,255);o[~(M|b)]=0
Image.fromarray(o).save(D+'/../../img/effets/tabouret.png',optimize=True);print(o.shape)
