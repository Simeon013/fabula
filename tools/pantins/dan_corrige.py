"""Dan : le dessin C, avec la langue et la queue enroulée du dessin A. Écrit dan_base.png."""
import numpy as np,cv2;from PIL import Image
from scipy import ndimage as nd
FOND=(206,208,212);H,W=700,704;HAUT=0
def lit(f):
    a=np.array(Image.open(f).convert('RGB'));o=np.zeros((H,W,3),np.uint8);o[:]=np.median(a[:6].reshape(-1,3),0);o[:640]=a;return o
def poly(*p):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
a,c=lit('dan_A.png'),lit('dan_C.png');vide=lambda i:(np.abs(i.astype(int)-i[2,2]).max(2)<30)&(i.max(2).astype(int)-i.min(2)<16)
def dehors(i):l,n=nd.label(vide(i));t=nd.sum(vide(i),l,range(n+1));return np.isin(l,[k for k in range(1,n+1) if t[k]>250])
fc=dehors(c);o=c.copy();o[fc]=FOND
# --- l'ancienne langue s'en va, le bout de la mâchoire est redessiné dessous
rose=lambda i:(i[...,0].astype(int)-i[...,2]>12)&(i[...,0]>90)
o[poly((530,262),(570,252),(583,270),(604,270),(604,305),(530,305))]=FOND
b_=poly((552,192),(575,196),(600,240),(606,250),(590,250),(572,230),(558,212))&rose(o);o[b_]=(66,16,30) # fond de gueule sombre
J=poly((556,210),(574,232),(592,250),(611,247),(611,258),(604,268),(585,268),(572,256),(560,238));o[nd.binary_dilation(J,iterations=1)&(np.mgrid[:H,:W][0]>236)]=(6,6,16)
I=nd.binary_erosion(J,iterations=3);o[I]=(22,34,84);o[I&~np.roll(nd.binary_erosion(J,iterations=3),(4,-3),(0,1))]=(52,84,150)
g_=np.random.RandomState(2).rand(H//3+1,W//3+1).repeat(3,0).repeat(3,1)[:H,:W];o[I&(g_>.72)]=(36,58,122);o[I&(g_<.2)]=(12,18,54) # grain d'écailles
for x,y in((566,224),(573,231),(580,238),(587,244),(602,244)):o[poly((x-3,y+2),(x+3,y+4),(x+2,y-7))]=(232,226,206)
# --- la langue du A, tournée et réduite pour suivre cette gueule
L=poly((556,196),(572,190),(600,205),(625,228),(642,242),(652,262),(684,258),(684,275),(645,275),(640,262),(641,295),(630,295),(628,262),(618,240),(600,236),(585,222))&(rose(a)|(a.max(2)<60))
l,n=nd.label(L&rose(a));L=nd.binary_dilation(l==1+np.argmax(nd.sum(L&rose(a),l,range(1,n+1))),iterations=2)|(nd.binary_dilation(L&rose(a),iterations=2)&poly((620,235),(690,235),(690,300),(620,300)))
def pose(o,src,m,p0,p1,ang,e,avant=None):
    k=cv2.getRotationMatrix2D(p0,-ang,e);k[:,2]+=(p1[0]-p0[0],p1[1]-p0[1]);w=cv2.warpAffine(src,k,(W,H),flags=cv2.INTER_NEAREST);q=cv2.warpAffine(m.astype(np.uint8),k,(W,H),flags=cv2.INTER_NEAREST)>0
    q=nd.binary_closing(q,iterations=1);bord=nd.binary_dilation(q,iterations=1)&~q
    if avant is not None:q&=avant;bord&=avant
    o[bord]=(14,6,14);o[q]=w[q];return q
at=a.copy();z=nd.binary_dilation(L)&(vide(a));at[z]=(14,6,14)
pose(o,at,L,(566,197),(561,197),11,.92)
# --- la queue du A, derrière la boucle de gauche ; l'ancienne pointe disparaît
o[poly((20,350),(70,350),(104,402),(98,408),(84,414),(74,424),(66,426),(20,426))&~fc]=FOND
Q=poly((20,165),(170,165),(172,300),(140,420),(110,470),(40,470),(20,300))&~dehors(a);l,n=nd.label(Q);Q=l==1+np.argmax(nd.sum(Q,l,range(1,n+1)))
libre=(np.abs(o.astype(int)-FOND).max(2)<4)
pose(o,a,Q,(95,440),(98,424),4,.62,libre)
# --- le sol revient entre les anneaux
n=(o.max(2)<16)&poly((136,476),(224,476),(224,516),(206,522),(140,490));n=nd.binary_erosion(n,iterations=2);l,k=nd.label(n);n=l==1+np.argmax(nd.sum(n,l,range(1,k+1)));o[n]=FOND;t_=poly((146,477),(214,477),(216,488),(150,488))&(o.max(2)<40);o[t_]=FOND
Image.fromarray(o).save('dan_base.png')
