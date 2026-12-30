"""Sekhmet : le disque solaire devient uni, sans rayons d'éventail -> atelier/sekhmet_dieu_b.png"""
import numpy as np,cv2
from PIL import Image
a=np.array(Image.open('atelier/sekhmet_dieu.png').convert('RGB')).astype(np.float32);H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W]
P=np.zeros((H,W),np.uint8);cv2.fillPoly(P,[np.array([(196,86),(200,66),(210,46),(228,34),(246,31),(246,64),(248,76),(240,79),(234,90),(222,98),(212,110),(204,124),(200,122)],np.int32)],1)
r,v,b=a[...,0],a[...,1],a[...,2];z=(P>0)&(v>30)&(r>70);z=cv2.dilate(z.astype(np.uint8),np.ones((3,3)))*P>0
c=np.clip(1.1-np.hypot(X-232,Y-52)/95,.5,1.1);a[z]=(np.array((212,24,30))*c[...,None])[z]
q=(P>0)&~z&(r>70);a[q]=(np.array((212,24,30))*c[...,None])[q]
m=z|q;m2=(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0)&(P>0)&~m;a[m2]=(np.array((212,24,30))*c[...,None])[m2]
t=np.clip((X-238)/10,0,1)*(X<252)*(Y<76)*(a[...,1]<60)*(a[...,0]>90);src=a.copy();a=np.where((t>0)[...,None],cv2.GaussianBlur(src,(9,1),3),src) # raccord doux
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('atelier/sekhmet_dieu_b.png')
