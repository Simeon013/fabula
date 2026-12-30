import sys;sys.path.insert(0,'/home/user/fabula/tools/pantins')
import numpy as np,cv2;from PIL import Image;from scipy import ndimage as nd
from marionnette import CONTOUR
P='/home/user/fabula/tools/pantins/'
s=np.array(Image.open(P+'atelier/tano_dieu_b.png').convert('RGB')).astype(np.float32);H,W=s.shape[:2]
bg=np.median(s[:6].reshape(-1,3),0);d=np.abs(s-bg).max(2);l,n=nd.label((d<60)&(np.ptp(s,2)<16));b=set(np.unique(np.r_[l[0],l[:,0],l[:,-1],l[-1]]))-{0};f=np.isin(l,list(b))
for i in range(1,n+1): # trous de fond entre lance et corps
    m=l==i
    if not f[m][0] and m.sum()>150 and np.abs(s[m].mean(0)-bg).max()<14:f|=m
a=~f;l,n=nd.label(a);a=l==1+np.argmax(nd.sum(a,l,range(1,n+1)))
Y,X=np.mgrid[0:H,0:W];z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.array([(200,290),(255,232),(300,190),(350,240),(335,300),(350,470),(395,590),(395,630),(120,655),(120,590),(205,440)],np.int32)],1)
peau=(s[...,0]>s[...,2]*1.25)&(s[...,0]<165);tissu=(z>0)&a&~peau
bas=np.zeros((H,W),np.uint8);cv2.fillPoly(bas,[np.array([(205,655),(262,655),(262,704),(205,704)],np.int32)],1);gris=(bas>0)&(np.ptp(s,2)<30)&(s.max(2)>90);a&=~gris;tissu&=a
ys,xs=np.where(a);y1=ys.max()+1;y0=ys.min()
def red(src,haut,lisse):
    o=src.copy()
    if lisse:
        g=cv2.GaussianBlur(o,(0,0),5);c=cv2.GaussianBlur(tissu.astype(np.float32),(0,0),5)[...,None]
        g=cv2.GaussianBlur(o*tissu[...,None],(0,0),5)/np.maximum(c,.05);lum=g.mean(2,keepdims=True)
        k=(lum-95)/60;t=np.clip(np.array((34,66,176))+k*np.array((26,40,58)),0,255).astype(np.float32)
        def bandes(e):
            m=np.zeros((H,W),np.uint8)
            for q in([(196,402),(240,396),(285,380),(312,358),(322,330)],[(180,505),(215,548),(255,545),(300,515),(330,488),(356,472)],[(130,572),(165,590),(205,602),(260,606),(310,592),(350,572),(395,588)]):cv2.polylines(m,[np.array(q,np.int32)],False,1,e,cv2.LINE_AA)
            return (m>0)&tissu
        gold=bandes(9);blanc=bandes(27)&~gold;ombre=np.clip(1+k*.28,.62,1.12)
        noir=(o.max(2)<40)&tissu;noir=nd.binary_dilation(nd.binary_opening(noir,np.ones((2,2))))&tissu;t[blanc]=(np.array((222,228,240))*ombre)[blanc];t[gold]=(np.array((222,164,54))*ombre)[gold];t[noir]=(14,22,70)
        o=np.where(tissu[...,None],t*.9+o*.1,o)
    e=haut*2/(y1-y0);h2,w2=round(H*e),round(W*e);A=a.astype(np.float32)[...,None];q=cv2.resize(np.dstack([o*A,A]),(w2,h2),interpolation=cv2.INTER_AREA);al=q[...,3];c=q[...,:3]/np.maximum(al,.02)[...,None];m=al>.5
    p=Image.fromarray(np.clip(c,0,255).astype(np.uint8)).quantize(48,Image.MEDIANCUT,kmeans=3,dither=0).convert('RGB');c=np.pad(np.array(p),((3,3),(3,3),(0,0)));m=np.pad(m,3);v=nd.binary_dilation(m,iterations=2)&~m;c[v]=CONTOUR;m|=v
    r=np.dstack([c,m*255]).astype(np.uint8);ys_,xs_=np.where(m);return Image.fromarray(r[ys_.min():ys_.max()+1,xs_.min():xs_.max()+1])
T=Image.new('RGB',(560,130),(104,148,72));x=10
L=[Image.open(P+k+'_planche.png').convert('RGBA').crop((0,0,160,160)) for k in('shango','esu')];L=[i.crop(i.getbbox()) for i in L]+[red(s,44,0),red(s,44,1)];L.append(Image.open(P+'yemoja_planche.png').convert('RGBA').crop((0,0,160,160)));L[-1]=L[-1].crop(L[-1].getbbox())
for i in L:print(i.size);T.paste(i,(x,122-i.height),i);x+=i.width+20
T=T.crop((0,0,x,130));T.resize((T.width*4,520),0).save('/tmp/claude-0/s/798190100527/scratchpad/illus/tano_taille.png');Image.fromarray((tissu*255).astype(np.uint8)).save('/tmp/claude-0/s/798190100527/scratchpad/b.png')
