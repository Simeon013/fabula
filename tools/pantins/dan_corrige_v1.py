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
from dan_corps import croc_bas
croc_bas(o)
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
# --- la boucle de gauche et l'ancienne queue laissent place à une queue qui prolonge vraiment le corps
from dan_corps import *
ANNEAU=poly((330,597),(290,572),(262,550),(236,522),(218,498),(216,486),(228,470),(250,457),(278,447),(300,380),(236,340),(236,0),(704,0),(704,700),(340,700))
ga=~ANNEAU;o[ga]=FOND;bord=nd.binary_dilation(ga,iterations=3)&ANNEAU&(np.mgrid[:H,:W][0]>446)&(np.mgrid[:H,:W][1]<335);o[bord&(np.abs(o.astype(int)-FOND).max(2)>6)]=NOIR
o=o.astype(np.float32);crocs(o);oeil(o);Image.fromarray(np.dstack([o,(np.abs(o-FOND).max(2)>3)*255.]).astype(np.uint8)).save('dan_sans_queue.png')
q=queue();m=(np.abs(o-FOND).max(2)<=3)&(q[...,3]>0);o[m]=q[m][:,:3];Image.fromarray(o.astype(np.uint8)).save('dan_base.png')
