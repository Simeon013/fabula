"""Seth : la tête validée (seth_tete2.png) sur une toile plus haute (90 px), seules les oreilles changent : hautes, évasées, bout droit net, comme sur les reliefs.
sans argument : ébauche -> atelier/seth_oreilles_ref.png ; « monter » : recolle le gros plan (seth_oreilles.png) -> atelier/seth_tete3.png (384x474)"""
import sys,numpy as np,cv2
from PIL import Image
U=90;t=np.array(Image.open('atelier/seth_tete2.png').convert('RGB'));bg=t[4,60].copy();o=np.empty((384+U,384,3),np.uint8);o[:]=bg;o[U:]=t;N=(10,6,10);BX,BY,BN=70,0,256
def cr(q,n=16):
    q=np.array([q[0]]+q+[q[-1]],float);r=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for k in range(n+1):s=k/n;r.append(.5*((2*b)+(c-a)*s+(2*a-5*b+4*c-d)*s*s+(3*b-a-3*c+d)*s**3))
    return r
def oreille(g,d,f,creux):
    q=np.array(cr(g)+cr(d)[::-1],np.int32);cv2.fillPoly(o,[q],f);cv2.polylines(o,[q],True,N,5)
    G=np.array(cr(g));D_=np.array(cr(d));e=np.array(list(G*.72+D_*.28)+list((G*.3+D_*.7)[::-1]),np.int32)[2:-2];cv2.fillPoly(o,[e],creux)
def nu(q):m=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(q,np.int32)+[0,U]],1);return m>0
o[nu([(108,0),(250,0),(250,96),(236,92),(188,72),(180,74),(172,74),(124,76),(108,70)])]=bg
# mèche rousse derrière, puis oreille du fond, puis bandeau d'origine, puis oreille proche
A=lambda L:[(x,y+U) for x,y in L]
v=o.copy();oreille(A([(210,98),(208,60),(204,10),(196,-46)]),A([(242,100),(246,60),(252,10),(262,-52)]),(46,28,30),(26,14,18))
oreille(A([(150,146),(136,96),(122,30),(100,-36)]),A([(190,140),(186,96),(178,30),(168,-46)]),(62,40,38),(96,40,36))
z=nu([(184,96),(262,92),(262,128),(190,132)])&(v[...,0].astype(int)-v[...,2]>50);o[z]=v[z]
if 'monter' in sys.argv:
    q=np.array(Image.open('atelier/seth_oreilles.png').convert('RGB').resize((BN,BN),Image.LANCZOS)).astype(float);q+=bg-q[4,4].astype(float);y=np.arange(BN);x=np.arange(BN);s=(np.clip((U+128-y)/14,0,1)[:,None]*np.clip(np.minimum(x,BN-1-x)/6,0,1)[None])[...,None];p=o[BY:BY+BN,BX:BX+BN].astype(float);o[BY:BY+BN,BX:BX+BN]=np.clip(q*s+p*(1-s),0,255);Image.fromarray(o).save('atelier/seth_tete3.png')
else:Image.fromarray(o).save('/tmp/claude-0/s/798190100527/scratchpad/b.png');Image.fromarray(o[BY:BY+BN,BX:BX+BN]).resize((384,384),Image.LANCZOS).save('atelier/seth_oreilles_ref.png')
# NOTE : version refusée le 31/12, les oreilles d'origine (seth_tete2.png, seth_dieu_d.png) sont gardées.
