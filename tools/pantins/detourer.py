"""Enlève seulement le fond d'un dessin : aucun trait du personnage n'est modifié. detourer.py entrée sortie"""
import sys;import numpy as np;from PIL import Image;from scipy import ndimage as nd
a=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float);bg=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3)]),0)
d=np.abs(a-bg).max(2);sat=a.max(2)-a.min(2);l,n=nd.label((d<26)&(sat<14))
bord=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0}
sz=nd.sum(l>0,l,range(n+1));fond=np.isin(l,list(bord))
for t in sys.argv[3:]: # trous à ouvrir (entre le bras et le corps) : y,x
    y,x=map(int,t.split(","));fond|=l==l[y,x]
g,k=nd.label(~fond);t=nd.sum(~fond,g,range(k+1));m=g==np.argmax(t)
al=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.6),0,1)
o=np.dstack([a,al*255]).astype(np.uint8);ys,xs=np.where(m);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
Image.fromarray(o).save(sys.argv[2],optimize=True);print(o.shape,[ (int(i),int(sz[i]),[int(v) for v in nd.center_of_mass(l==i)]) for i in range(1,n+1) if i not in bord and sz[i]>60])
