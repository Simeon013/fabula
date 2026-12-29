"""Heviosso : corps du dessin C (heviosso_dieu2.png), tête de bélier du dessin B (heviosso_dieu.png). Écrit heviosso_base.png."""
import numpy as np,cv2;from PIL import Image
from scipy import ndimage as nd
b,c=(np.array(Image.open(f).convert('RGB')) for f in('heviosso_dieu.png','heviosso_dieu2.png'));H,W=c.shape[:2]
P=lambda p,s:(lambda m:(cv2.fillPoly(m,[np.array(p,np.int32)],1),m>0)[1])(np.zeros(s[:2],np.uint8))
def fond(i):v=(np.abs(i.astype(int)-i[3,3]).max(2)<26)&(np.ptp(i.astype(int),2)<16);l,n=nd.label(v);t=nd.sum(v,l,range(n+1));return np.isin(l,[k for k in range(1,n+1) if t[k]>60])
fb,fc=fond(b),fond(c);o=c.copy();r,g_,bl=(c[...,k].astype(int) for k in range(3))
# tête du C retirée ; le collier et la cape restent devant
tc=P([(236,20),(460,20),(460,120),(424,172),(424,188),(398,200),(398,232),(330,238),(292,206),(278,168),(236,150)],c.shape);col=nd.binary_closing(((r>130)&(g_<90)|(np.minimum(np.minimum(r,g_),bl)>150))&P([(276,164),(300,164),(306,200),(330,226),(360,222),(384,196),(392,166),(424,166),(424,240),(320,262),(276,214)],c.shape)&~fc,iterations=2)&~fc;col&=~P([(384,150),(430,150),(430,182),(384,182)],c.shape)&(np.mgrid[:H,:W][0]>170)
cape=(bl>r+35)&(np.mgrid[:H,:W][0]>172)|((r>150)&(bl<110)&(g_>100)&(np.mgrid[:H,:W][0]>196));ote=tc&~nd.binary_dilation(col,iterations=2)&~cape;o[ote&(np.mgrid[:H,:W][0]<172)]=c[3,3]
cou=ote&(np.mgrid[:H,:W][0]>=172)&~fc;o[cou]=(34,33,37)
tb=P([(200,20),(400,20),(400,160),(340,160),(343,186),(330,200),(262,206),(262,170),(272,140),(200,140)],b.shape)&~fb;e=1.12;M=np.float32([[e,0,346-e*306],[0,e,206-e*182]])
t=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_NEAREST);m=cv2.warpAffine(tb.astype(np.uint8),M,(W,H),flags=cv2.INTER_NEAREST)>0;m&=~nd.binary_dilation(col,iterations=2)&~(cape&(np.mgrid[:H,:W][0]>186));o[m]=t[m]
yy,xx=np.mgrid[:H,:W];z=P([(366,170),(418,170),(418,206),(400,214),(366,214)],c.shape)&~m&~col&~cape;s_=o.astype(int);z&=(s_.max(2)-s_.min(2)<30)&~((yy<186)&fc)|((yy<184)&(s_[...,0]>120)&(s_[...,2]<140));o[z&(yy>=182)]=(12,14,84);o[z&(yy<182)]=c[3,3] # intérieur de la cape derrière le cou
z=(yy>150)&(yy<186)&(xx>366)&(xx<424)&~m&~cape&~col;o[z]=np.where((yy<176)[...,None],c[3,3],(12,14,84))[z];v=(np.abs(o.astype(int)-c[3,3]).max(2)>26);e_=v&nd.binary_dilation(~v)&(yy>150)&(yy<200)&(xx>280)&(xx<425)&~m;o[e_]=(8,8,14)
f=o.astype(float);k=(f[...,0]>f[...,2]-2)&(f[...,0]-f[...,2]<26)&(f[...,0]-f[...,1]<34)&(f[...,0]-f[...,1]>3)&(f.max(2)<150)&(yy>205);l=f.mean(2,keepdims=True);o[k]=np.clip(l*np.array((.90,.86,.92)),0,255)[k] # même peau charbon que la tête
Image.fromarray(o).save('heviosso_base.png')
