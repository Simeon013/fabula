"""Bustes 48×48 (fond transparent) tirés des dessins Flux validés -> img/bustes/<clé>.png. Depuis la racine du projet."""
import sys,numpy as np,scipy.ndimage as nd
from PIL import Image
C=dict(heviosso=('heviosso_base2',190,12,240),sakpata=('sakpata_base',190,12,262),legba=('legba_base',160,6,262),mamiwata=('mamiwata_haut',165,8,262),gu=('gu_base',165,10,256),dan=('dan_base',488,40,300),mawulisa=('mawulisa_base_hd',10,-6,196))
for k in sys.argv[1:] or C:
    n,x,y,c=C[k];im=Image.open(f'tools/pantins/{n}.png').convert('RGBA');a=np.asarray(im).astype(float)
    if a[...,3].min()>250: # fond gris uni : on l'efface depuis les bords
        f=np.median(a[:6,:,:3],axis=(0,1));z=np.abs(a[...,:3]-f).max(2)<26;l,_=nd.label(z);b=set(l[0])|set(l[:,0])|set(l[:,-1]);b.discard(0);t=np.bincount(l.ravel());m=np.isin(l,list(b))|(z&(t[l]>60)&(np.ptp(a[...,:3],2)<14));a[...,3]=np.where(m,0,255)
    a[...,:3]*=a[...,3:]/255;im=Image.fromarray(a.astype(np.uint8)).crop((x,y,x+c,y+c)).resize((48,48),Image.BOX);p=np.asarray(im).astype(float);o=p[...,3]>120;r=np.clip(p[...,:3]*255/np.maximum(p[...,3:],1),0,255)
    r=np.clip((r-110)*1.1+114,0,255);q=np.asarray(Image.fromarray(r.astype(np.uint8)).quantize(40,dither=Image.Dither.NONE).convert('RGB')).astype(float)
    e=nd.binary_dilation(o)&~o;q[e]=(16,12,14);out=np.dstack([q,(o|e)*255]).astype(np.uint8);Image.fromarray(out).save(f'img/bustes/{k}.png',optimize=True)
