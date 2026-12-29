"""Réduit un dessin à la taille du jeu, puis repose les traits du visage qui se perdent à la réduction."""
import sys;import numpy as np;from PIL import Image;from scipy import ndimage as nd
def reduire(f,H,visage=()):
    a=np.array(Image.open(f).convert('RGB')).astype(int);l,_=nd.label(np.abs(a-a[4,4]).max(2)<30);m=nd.binary_opening(l!=l[4,4]);n=nd.binary_fill_holes(m)
    ys,xs=np.where(m);k=(ys.max()-ys.min()+1)/H;w=int((xs.max()-xs.min()+1)/k)+1;o=np.zeros((H+2,w+2,4),np.uint8)
    for y in range(H):
        for x in range(w):
            s=(slice(int(ys.min()+y*k),int(ys.min()+(y+1)*k)),slice(int(xs.min()+x*k),int(xs.min()+(x+1)*k)));mm=m[s]
            if mm.size and mm.mean()>.5:c=a[s][mm];d=c[c.max(1)>60];o[y+1,x+1]=(*np.median(d if len(d)>len(c)*.3 else c,0).astype(int),255)
    p=nd.binary_opening(np.pad(o[:,:,3]>0,2),np.ones((2,2)))[2:-2,2:-2];o[~p]=0;v=nd.binary_dilation(p)&~p;o[v]=(16,10,18,255)
    for x,y,c in visage:o[y,x]=(*c,255)
    return Image.fromarray(o)
N,B,S,L,O=(24,10,12),(226,206,192),(74,30,24),(134,54,46),(92,40,30)
V62=[(10,6,S),(11,6,S),(13,6,S),(14,6,S),(10,7,B),(11,7,N),(13,7,B),(14,7,N),(13,9,O),(12,11,L),(13,11,L)]
P=(128,60,42)
V88=[(14,8,S),(15,8,S),(16,8,S),(19,8,S),(20,8,S),(14,9,P),(15,9,B),(16,9,N),(17,9,P),(18,9,P),(19,9,B),(20,9,N),(18,12,O),(19,12,O),(16,14,L),(17,14,L),(18,14,L)]
if __name__=='__main__':
    W=Image.new('RGB',(1560,760),(96,128,84));x=10
    for H,v,z in((62,(),11),(62,V62,11),(88,(),8),(88,V88,8)):
        r=reduire('mawulisa_base.png',H,v);print(H,r.size);r=r.crop((0,0,r.width,30 if H==62 else 43));z2=16 if H==62 else 11;r=r.resize((r.width*z2,r.height*z2),0);W.paste(r,(x,20),r);x+=390
    W.crop((0,0,1560,510)).save(sys.argv[1])
