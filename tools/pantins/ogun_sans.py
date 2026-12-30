"""Ogun sans arme : la jupe entière vient du dessin atelier/ogun_sans.png, ramenée aux couleurs de ogun_base.png -> ogun_corps3.png"""
import numpy as np,cv2;from PIL import Image;from scipy import ndimage as nd
a=np.array(Image.open('ogun_corps2.png').convert('RGB')).astype(np.float32);b=np.array(Image.open('ogun_base.png').convert('RGB')).astype(np.float32)
n=np.full(a.shape,255,np.float32);n[320:670,90:390]=np.array(Image.open('atelier/ogun_sans.png').convert('RGB').resize((300,350),Image.LANCZOS)).astype(np.float32)
bl=np.abs(a-b).max(2)>8;z=nd.binary_dilation(nd.binary_closing(bl,iterations=4),iterations=7);z[:432]=0;z[:,:197]=0
sur=nd.binary_dilation(z,iterations=40)&~z&(np.arange(a.shape[0])[:,None]>430);sur[620:]=0
o=n.copy()
for nom,f in(('vert',lambda q:q[...,1]>q[...,0]*1.05),('brun',lambda q:(q[...,0]>=q[...,1]*1.05)&(q.max(2)<235))):
    s,t=sur&f(n),sur&f(a);d=z&f(n)
    for c in range(3):
        q=np.linspace(0,100,41);o[...,c][d]=np.interp(n[...,c][d],np.percentile(n[...,c][s],q)+np.arange(41)*1e-3,np.percentile(a[...,c][t],q))
p=z&(o[...,0]>150)&(o[...,0]>o[...,2]*1.8)&(o[...,0]>o[...,1]*1.25);o[p]=(94,48,32) # reste de peau trop claire
w=z&(n.min(2)<225);r=a.copy();r[w]=o[w];bg=z&~w;r[bg]=np.median(a[:6].reshape(-1,3),0)
Image.fromarray(np.clip(r,0,255).astype(np.uint8)).save('ogun_corps3.png')
