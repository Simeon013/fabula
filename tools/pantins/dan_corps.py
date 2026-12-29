"""Morceaux redessinés de Dan : la queue (suite du corps, qui s'affine jusqu'à la pointe), les crocs et l'œil."""
import numpy as np,cv2
from scipy import ndimage as nd
from scipy.interpolate import splprep,splev
HA,WA=700,704;NOIR=(8,6,18)
CENTRE=np.array([(330,556),(250,560),(170,548),(108,512),(84,455),(100,398),(130,350),(136,300),(108,268),(76,282),(74,312)],float)
RAYON=np.array([46,46,45,41,35,29,23,18,13,9,3.])
ARC=np.array([(196,40,150),(222,36,44),(246,140,36),(250,214,60),(44,170,70),(60,130,226)],float)
def queue(ph=0,amp=0,lever=0):
    """le corps sort de l'anneau, file à gauche puis se redresse ; amp : ampleur du fouet, qui grandit vers la pointe"""
    P=CENTRE.copy();n=len(P);k=np.linspace(0,1,n)**1.6
    P[:,0]+=amp*k*np.sin(ph-3*k)*1.6;P[:,1]+=amp*k*np.cos(ph-3*k)*.5-lever*k
    tck,u=splprep(P.T,s=0);t=np.linspace(0,1,150);x,y=splev(t,tck);R=np.interp(t,u,RAYON);L=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]
    x0,y0=max(0,int(min(x)-50)),max(0,int(min(y)-50));Yg,Xg=np.mgrid[y0:640,x0:380].astype(np.float32);D=np.full(Xg.shape,9.);U=np.zeros(Xg.shape);V=np.zeros(Xg.shape);RR=np.ones(Xg.shape)
    for i in range(150): # du bout vers l'anneau, la partie la plus proche gagne
        j=min(i+1,149);h=j-1;tx,ty=x[j]-x[h],y[j]-y[h];q=np.hypot(tx,ty)+1e-6;dx,dy=Xg-x[i],Yg-y[i];d=np.hypot(dx,dy)/R[i];z=d<D;D[z]=d[z];U[z]=(L[i]+(dx*tx+dy*ty)/q)[z];V[z]=((dx*ty-dy*tx)/q/R[i])[z];RR[z]=R[i]
    v=V;a=U/12.;b=v*RR/12.;l1,l2=(a+b)%1,(a-b)%1;ligne=(l1<.17)|(l2<.17)
    ton=np.clip(.62+.5*np.sqrt(np.clip(1-v*v,0,1))-.35*np.maximum(0,-v),0,1.15);c=np.array((34,52,128.))*ton[...,None];w=((np.floor(a+b)*7+np.floor(a-b)*13)%5==0);c[w]*=1.35
    q=(v+.35)/.8*6;arc=(q>=0)&(q<6);k=np.clip(q,0,5).astype(int);c[arc]=(ARC[k]*np.clip(ton+.06,0,1)[...,None])[arc]
    ve=(v<-.80)&(U<230);c[ve]=(116,76,40);c[ligne&~ve]*=np.where(arc,.62,.42)[ligne&~ve][:,None] # ventre, joints des écailles
    s=((np.floor(a+b)*31+np.floor(a-b)*17)%43==0)&(l1>.4)&(l1<.75)&(l2>.4)&(l2<.75);c[s]=(255,246,236)
    m=D<1;bo=(D<1)&(RR*(1-D)<4.2);c[bo]=NOIR;o=np.zeros((HA,WA,4),np.float32);o[y0:640,x0:380,:3]=np.clip(c,0,255)*m[...,None];o[y0:640,x0:380,3]=m;return o
def tri(o,pts,c,al=1):
    m=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(pts,np.int32)],1);b=nd.binary_dilation(m>0,iterations=3)&(m==0);v=(*c,al) if o.shape[2]==4 else c;n=(*NOIR,al) if o.shape[2]==4 else NOIR;o[b]=n;o[m>0]=v
def crocs(o): # deux grands crocs qui dépassent de la lèvre
    for x,y,h,l in((594,205,30,7),(627,212,42,9)):
        tri(o,[(x-l,y),(x+l,y+2),(x+l*.5,y+h*.55),(x-l*.5,y+h),(x-l*.8,y+h*.5)],(255,250,232));m=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(x-l,y),(x-l+4,y),(x-l*.5+1,y+h),(x-l*.8,y+h*.5)],np.int32)],1);o[m>0,:3]=(206,182,140)
def croc_bas(o):tri(o,[(596,250),(608,250),(606,240),(602,229),(597,240)],(255,250,232))
def oeil(o,etat='calme'):
    H,W=o.shape[:2];Y,X=np.mgrid[0:H,0:W];a=np.radians(14);dx,dy=X-566,Y-158;x,y=dx*np.cos(a)+dy*np.sin(a),-dx*np.sin(a)+dy*np.cos(a)
    def met(m,c):o[m,:3]=c;o.shape[2]==4 and o.__setitem__((m,3),1)
    f=lambda k:(np.abs(x)<21*k)&(y>-10*k*(1-(x/(21*k))**2)-1)&(y<11*k*(1-(x/(21*k))**2))
    if etat=='douleur':met(f(1.25),(26,38,90));met((np.abs(x)<21)&(np.abs(y-4+6*(x/21)**2)<3.2),NOIR);met((np.abs(x)<22)&(np.abs(y+9-.3*x)<3),NOIR);return
    met(f(1.32),NOIR)
    if etat=='pouvoir':met(f(1.2),(255,196,60));met(f(.82),(255,255,236));return
    met(f(1),(255,150,24));met(f(1)&(np.hypot(x,y-1)<12),(255,214,56));met(f(1)&(np.hypot(x+4,y+3)<4.5),(255,255,220));met(f(.92)&(np.abs(x-2)<2.6),(30,10,10))
    met((np.abs(x)<25)&(np.abs(y+12-.10*x)<3.2),NOIR) # arcade sévère
