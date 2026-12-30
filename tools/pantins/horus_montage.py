"""Horus : le corps du deuxième dessin, la tête de faucon et la double couronne redessinées, la perruque d'origine remontée jusqu'à la couronne -> atelier/horus_dieu_c.png"""
import numpy as np,cv2
from PIL import Image
a=np.array(Image.open('atelier/horus_dieu_b.png').convert('RGB')).astype(np.float32);t=np.array(Image.open('atelier/horus_tete.png').convert('RGB').resize((256,256),Image.LANCZOS)).astype(np.float32)
H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);bg=a[20,460];tb=t[4,4];o=a.copy()
T=np.tile(bg,(H,W,1));T[0:256,150:406]=t-tb+bg;fond=np.abs(T-bg).max(2)<16
f=lambda *p:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.array(p,np.int32)],1)>0
# 1. on efface l'ancienne tête
z=f((180,0),(350,0),(350,236),(316,236),(312,262),(290,262),(270,262),(180,262));o[z&(Y<250)]=bg
# 2. la perruque d'origine, étirée vers le haut
sy=np.where(Y<262,197+(Y-161)*(65/101.),Y);P=cv2.remap(a,X,sy.astype(np.float32),cv2.INTER_LINEAR)
visage=f((248,160),(350,160),(350,214),(312,224),(304,256),(256,256));m=visage&~fond;m=cv2.dilate(m.astype(np.uint8),np.ones((2,2)))>0
o[m]=T[m]
w=(np.abs(P-bg).max(2)>30)&f((180,161),(272,161),(284,200),(286,262),(286,300),(180,300))&(P.min(2)<150);w=cv2.morphologyEx(w.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;w&=Y<262;o[w]=P[w]
# 3. la couronne, avec un vrai volume
c=f((190,0),(352,0),(352,110),(306,118),(308,167),(206,167))&~fond;q=T.copy()
rg=(q[...,0]>110)&(q[...,1]<70);v=np.interp(X,(205,222,250,290,304),(.62,1.12,1.18,.86,.6));q[rg]=(q*(v*np.interp(Y,(10,160),(1.12,.92)))[...,None])[rg]
bl=(q.min(2)>170)&c;v=np.interp(X-(Y-60)*.12,(226,240,258,285),(.86,1,.97,.74));q[bl]=(np.array((246,242,232))*v[...,None])[bl];o[c]=q[c]
g=(Y>250)&(Y<260)&(X>282)&(X<312)&(o.min(2)>110);o[g]=(20,16,24) # le bas de la gorge se ferme sur le collier
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save('atelier/horus_dieu_c.png')
