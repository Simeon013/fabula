"""Isis : le corps du premier dessin, la tête et la coiffe redessinées -> atelier/isis_dieu_b.png (60 px plus haut)"""
import numpy as np,cv2
from PIL import Image
a=np.array(Image.open('atelier/isis_dieu.png').convert('RGB')).astype(np.float32);bg=a[20,20].copy();H,W=a.shape[:2];o=np.tile(bg,(H+60,W,1));o[60:]=a;o=o.astype(np.float32)
t=np.array(Image.open('atelier/isis_tete.png').convert('RGB').resize((256,256),Image.LANCZOS)).astype(np.float32);t+=bg-t[4,4]
# calage : le visage et le cou (zone commune) doivent tomber au même endroit
r=o[150:250,130:386];best=None
for dy in range(-12,13):
    for dx in range(-8,9):
        q=t[185+0:240];Y0=185+dy;p=o[Y0:Y0+55,130+dx:386+dx];e=np.abs(p-q)[:,40:170].mean()
        if best is None or e<best[0]:best=(e,dx,dy)
print(best);e,dx,dy=best
S=236 # couture dans le cou et les tresses
Y=np.arange(H+60)[:,None];k=np.clip((S+dy-Y)/10,0,1)[...,None]
T=o.copy();T[:]=bg;y0=max(0,dy);T[y0:256+dy,130+dx:386+dx]=t[y0-dy:]
z=np.zeros((H+60,W),np.float32);z[:256+dy,130+dx:386+dx]=1;k=k*z[...,None];o=T*k+o*(1-k)
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save('atelier/isis_dieu_b.png')
