"""Tire des maquettes validées les grandes images d'effet du Vodun, pour le jeu -> img/effets/*.png (2 pixels d'image par pixel de carte). À lancer depuis tools/pantins, une image par appel : effets_jeu.py belier|porte|gubasa|miroir|astres|dan"""
import sys;q=sys.argv[1];sys.argv=['x','pouvoir_fond_dan.png' if q=='dan' else 'pouvoir_fond.png','','']
import numpy as np;from PIL import Image
def sauve(n,o,a,coul=64):
    a=np.asarray(a);d=np.dstack([np.clip(o[...,:3],0,255),(a*255 if a.dtype==bool else a)]).astype(np.uint8);y,x=np.where(d[...,3]>0);b=(x.min(),y.min(),x.max()+1,y.max()+1);im=Image.fromarray(d).crop(b);im.quantize(coul,method=Image.Quantize.FASTOCTREE,dither=0).save(f'../../img/effets/{n}.png',optimize=True);print(n,b,im.size)
if q=='belier':
    import pouvoir_heviosso as p,scipy.ndimage as nd
    from pouvoir_heviosso import BAS,X,Y,H,W
    for n,(r,a) in zip(('belier_calme','belier_rugit'),p.TETES):
        z=a&((Y<150)|(X>p.GX+30)&(Y<196));z=nd.binary_opening(z,iterations=2);v=nd.binary_dilation(z,iterations=3)&~z;o=r.copy();o[v]=(18,18,44);b=z&~nd.binary_erosion(z,iterations=2);o[b]=o[b]*.4+np.array((206,216,250))*.6;sauve(n,o,z|v)
    print('oeil',p.E0,'gueule',p.GU)
if q=='porte':
    import pouvoir_legba as p;sauve('porte',p.PO,p.PM);o,v=p.reduite(50,58);sauve('porte_petite',o,v)
if q=='gubasa':
    import pouvoir_gu as p,scipy.ndimage as nd
    a=p.SA[58];m=a[...,3]>.5;v=nd.binary_dilation(m)&~m;o=a[...,:3].copy();o[v]=p.mw.CONTOUR;sauve('gubasa',o,m|v)
if q=='miroir':
    import pouvoir_mamiwata as p
    o=p.MI[...,:3].copy();a=p.MM.copy();g=p.GL&(p.MI[...,3]<=2);al=np.where(a,255,0);al[p.GL]=0;b=np.dstack([o,al]);sauve('miroir',o,al.astype(np.uint8));v=np.zeros(p.GL.shape+(3,));v[:]=255;sauve('miroir_verre',v,p.GL)
if q=='astres':
    import pouvoir_mawu as p
    for n in('sol','lun'):
        im=np.full((p.H,p.W,3),-999.);p.astre(im,200,150,26,n,0);sauve({'sol':'soleil','lun':'lune'}[n],im,im[...,0]>-500)
if q=='dan':
    import pouvoir_dan as p,scipy.ndimage as nd
    o,a=p.tete(0,0,0,.36);v=nd.binary_dilation(a,iterations=2)&~a;o=o.copy();o[v]=p.dn.CONTOUR;sauve('dan_tete',o,a|v);print('ancre 80,80')
if q=='oshe': # la double hache de Shango, agrandie en foudre
    import shango as p,cv2,scipy.ndimage as nd
    a=p.p['armeP'][36:364,66:190];w=cv2.resize(a,(62,164),interpolation=cv2.INTER_AREA);m=w[...,3]>.45;o=w[...,:3]/np.maximum(w[...,3:],.02);L=o.max(2,keepdims=True);o=np.clip(o*1.25+np.array((36,22,18)),0,255);v=nd.binary_dilation(m,iterations=2)&~m;b=m&~nd.binary_erosion(m);o[b]=o[b]*.3+np.array((255,226,190))*.7;o[v]=(120,16,28);sauve('oshe',np.pad(o,((3,3),(3,3),(0,0))) if 0 else o,m|v)
