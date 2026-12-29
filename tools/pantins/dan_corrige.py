"""Dan : tête et cou du dessin C, avec la gueule du dessin A (mâchoire, dents, langue : rien n'est inventé). Écrit dan_sans_queue.png (repère de C)."""
import numpy as np,cv2;from PIL import Image
from scipy import ndimage as nd
from dan_corps import oeil
FOND=(206,208,212);H,W=700,704
def lit(f):
    a=np.array(Image.open(f).convert('RGB'));o=np.zeros((H,W,3),np.uint8);o[:]=np.median(a[:6].reshape(-1,3),0);o[:640]=a;return o
def poly(*p):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
a,c=lit('dan_A.png'),lit('dan_C.png')
def dehors(i,mini=250):v=(np.abs(i.astype(int)-i[2,2]).max(2)<30)&(i.max(2).astype(int)-i.min(2)<16);l,n=nd.label(v);t=nd.sum(v,l,range(n+1));return np.isin(l,[k for k in range(1,n+1) if t[k]>mini])
o=c.copy();o[dehors(c)]=FOND
g=a.astype(float);b=(g[...,2]>g[...,0]*1.12)&(np.ptp(g,2)<95)&(g.max(2)<150);g[b]=np.clip(g[b]*np.array((.80,.98,1.34)),0,255);g=g.astype(np.uint8);da=dehors(a,60)
JOUE=poly((480,150),(546,188),(562,216),(566,232),(558,243),(538,230),(480,215))&~((c[...,0].astype(int)-c[...,2]>12)&(c[...,0]>60))&~dehors(c)
def pose(m,p0,p1,ang,e):
    k=cv2.getRotationMatrix2D(p0,-ang,e);k[:,2]+=(p1[0]-p0[0],p1[1]-p0[1]);w=cv2.warpAffine(g,k,(W,H),flags=cv2.INTER_NEAREST);q=cv2.warpAffine((m&~da).astype(np.uint8),k,(W,H),flags=cv2.INTER_NEAREST)>0;q&=~JOUE;o[q]=w[q];return q
# gueule et dents du C effacées, puis celles du A posées dans le même axe
o[poly((558,196),(580,200),(600,206),(616,214),(642,216),(648,230),(640,300),(530,300),(536,262),(566,252),(548,232),(540,212))&~JOUE]=FOND
MACH=poly((556,196),(566,186),(590,196),(614,216),(622,217),(630,226),(646,246),(684,256),(684,290),(630,295),(626,262),(596,262),(572,244),(556,232),(540,222),(540,196))
DENTS=poly((572,177),(646,177),(646,202),(572,202));FONDG=poly((545,176),(584,176),(584,196),(570,196),(556,192))
pose(FONDG,(560,180),(557,184),14,1.);pose(MACH,(556,196),(552,199),11,1.);pose(DENTS,(612,180),(607,210),16,1.12)
# la lèvre du C repasse devant la racine des dents
L=poly((540,180),(552,182),(575,196),(590,203),(610,211),(630,217),(650,216),(652,170),(560,140));z=L&~dehors(c)&~((c[...,0].astype(int)-c[...,2]>12)&(c[...,0]<240)&(np.mgrid[:H,:W][0]>184));o[z]=c[z]
v=np.abs(o.astype(int)-FOND).max(2)>3;l,n=nd.label(v);o[v&(l!=1+np.argmax(nd.sum(v,l,range(1,n+1))))]=FOND
v=np.abs(o.astype(int)-FOND).max(2)>3;zj=poly((505,205),(575,205),(590,262),(505,250));f=nd.binary_closing(v,np.ones((3,3)),iterations=7)&zj&~v;o[f]=(24,40,104);e=nd.binary_dilation(~(v|f),iterations=3)&(v|f)&zj&(np.mgrid[:H,:W][0]>200)&(np.mgrid[:H,:W][1]<572);o[e]=(6,6,16) # dessous de joue continu
o=o.astype(np.float32);oeil(o);Image.fromarray(np.dstack([o,(np.abs(o-FOND).max(2)>3)*255.]).astype(np.uint8)).save('dan_sans_queue.png')
