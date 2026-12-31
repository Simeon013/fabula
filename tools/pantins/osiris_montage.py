"""Osiris : le corps au manteau de plumes tourné vers la droite, peau verte partout, vraie couronne atef (prise dans osiris_tete.png). Toile 512x736 (32 px ajoutés en haut).
sans argument : ébauche + gros plan à redessiner (osiris_tete2_ref.png) ; « monter » : recolle osiris_tete2.png -> osiris_dieu_d.png"""
import sys,numpy as np,cv2
from PIL import Image
a=np.array(Image.open('atelier/osiris_dieu_c.png').convert('RGB'))[:,::-1];H,W=a.shape[:2];bg=a[20,20].copy();o=np.empty((H+32,W,3),np.uint8);o[:]=bg;o[32:]=a
Y,X=np.mgrid[0:H+32,0:W];D=32
def poly(*q):m=np.zeros((H+D,W),np.uint8);cv2.fillPoly(m,[np.array([(511-x,y+D) for x,y in q],np.int32)],1);return m>0
# peau brune -> verte (bras, mains, pieds)
z=poly((284,306),(324,306),(326,470),(262,470),(268,400),(284,392))|poly((130,262),(204,280),(204,330),(130,316))|poly((168,636),(312,636),(312,700),(168,700))|poly((205,128),(290,128),(290,212),(205,212))
f=o.astype(int);br=z&(f[...,0]-f[...,2]>14)&(f[...,0]>f[...,1]*1.22)&(f[...,0]<185)&(f[...,1]-f[...,2]<44)
g=np.clip(f[...,0]/105,0,1.5)[...,None]*np.array([58,118,66]);o[br]=np.clip(g[br],0,255).astype(np.uint8)
# le chapeau s'en va, la couronne atef arrive
o[poly((150,0),(330,0),(330,112),(322,136),(206,136),(206,95),(150,95))]=bg
t=Image.open('atelier/osiris_tete.png').convert('RGB');n=np.array(t);h=np.zeros((384,384),np.uint8);cv2.fillPoly(h,[np.array([(92,8),(284,8),(268,150),(264,196),(120,224),(112,196),(128,180)],np.int32)],1)
c=n.astype(int);fond=(np.abs(c-c[4,4]).max(2)<14);_,l=cv2.connectedComponents(fond.astype(np.uint8));ext=np.isin(l,np.unique(np.r_[l[0],l[:,0],l[:,-1]]))&fond;h=(h>0)&~ext
k=.68;M=cv2.getRotationMatrix2D((190,206),-9,k);M=M*1.0;M[0,2]+=256-190;M[1,2]+=(134+D)-206
C=cv2.warpAffine(n,M,(W,H+D),flags=cv2.INTER_AREA);A=cv2.warpAffine(h.astype(np.float32),M,(W,H+D))[...,None];A=np.clip(A*1.6-.3,0,1);o=(C*A+o*(1-A)).astype(np.uint8)
# le fléau : trois lanières de perles à la tête du manche
for q in range(3):
    pts=[(162-q*9+int(3*np.sin(v/9+q)),446+v) for v in range(0,74-q*7,2)]
    cv2.polylines(o,[np.array(pts,np.int32)],False,(12,10,14),9)
    for i,(x,y) in enumerate(pts[::2]):cv2.circle(o,(x,y),2,((226,176,54),(40,84,170),(226,176,54),(170,40,36))[i%4],-1)
    x,y=pts[-1];cv2.ellipse(o,(x,y+4),(5,8),0,0,360,(12,10,14),-1);cv2.ellipse(o,(x,y+4),(3,6),0,0,360,(226,176,54),-1)
if 'monter' in sys.argv:
    q=np.array(Image.open('atelier/osiris_tete2.png').convert('RGB').resize((256,256),Image.LANCZOS)).astype(float);q+=bg-q[4,4].astype(float);rf=np.array(Image.open('atelier/osiris_tete2_ref.png').convert('RGB').resize((256,256),Image.LANCZOS)).astype(float);vide=(np.abs(rf-bg).max(2)<12).astype(np.uint8);vide[:,100:]=0;vide[150:]=0;vide=cv2.erode(vide,np.ones((3,3)))>0;q[vide]=bg # une plume en trop
    s=np.clip((236-np.arange(256))/14,0,1)[:,None,None];x=np.arange(256);s=s*np.clip(np.minimum(x,255-x)/6,0,1)[None,:,None]
    p=o[0:256,128:384].astype(float);o[0:256,128:384]=np.clip(q*s+p*(1-s),0,255);
    q=np.array(Image.open('atelier/osiris_fleau.png').convert('RGB').resize((192,192),Image.LANCZOS)).astype(float);q+=bg-q[4,4].astype(float);x=np.arange(192);w=np.clip(np.minimum(x,191-x)/8,0,1);s=(w[:,None]*w[None])[...,None];fl=np.zeros((H+D,W),np.uint8) # seulement le fléau : la main reste celle du dessin
    for t_ in([(130,428),(178,422),(204,452),(203,472),(178,462),(172,532),(130,532)],[(234,483),(274,504),(268,516),(236,498)]):cv2.fillPoly(fl,[np.array(t_,np.int32)],1)
    s=s*fl[380:572,100:292,None];p=o[380:572,100:292].astype(float);o[380:572,100:292]=np.clip(q*s+p*(1-s),0,255);b_=o[298:348,336:382].astype(int);v_=(b_[...,0]>=b_[...,1]-4)&(b_[...,0]>40)&(b_[...,0]-b_[...,2]<60)&(b_[...,0]<170)&~((np.mgrid[0:50,0:46][1]>12)&(np.mgrid[0:50,0:46][1]<32)&(b_[...,0]-b_[...,2]>24));b_[v_]=(b_[v_,0]/105.)[:,None]*np.array([58,118,66]);o[298:348,336:382]=np.clip(b_,0,255);Image.fromarray(o).save('atelier/osiris_dieu_d.png')
else:Image.fromarray(o).save('/tmp/claude-0/s/798190100527/scratchpad/b.png');Image.fromarray(o[0:256,128:384]).resize((384,384),Image.LANCZOS).save('atelier/osiris_tete2_ref.png');Image.fromarray(o[380:572,100:292]).resize((384,384),Image.LANCZOS).save('atelier/osiris_fleau_ref.png')
