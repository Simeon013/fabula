"""Sobek : corps sobek_dieu_c.png, coiffe remplacée par sa vraie couronne (cornes de bélier, disque solaire, deux hautes plumes). Toile 512x800 (96 px ajoutés en haut).
sans argument : ébauche du gros plan -> atelier/sobek_tete2_ref.png ; « monter » -> atelier/sobek_dieu_e.png"""
import sys,numpy as np,cv2
from PIL import Image
a=np.array(Image.open('atelier/sobek_dieu_c.png').convert('RGB'));H,W=a.shape[:2];bg=a[20,20].copy();D=96;o=np.empty((H+D,W,3),np.uint8);o[:]=bg;o[D:]=a;K=(14,12,14)
P=lambda *q:np.array([(x,y+D) for x,y in q],np.int32)
def f(q,c,e=3):cv2.fillPoly(o,[q],c);cv2.polylines(o,[q],True,K,e)
cv2.fillPoly(o,[P((205,-5),(315,-5),(315,60),(302,80),(262,92),(216,96),(205,92))],tuple(int(v) for v in bg));o[D-6:D+62,200:320]=bg
# la perruque continue jusqu'au front
f(P((206,104),(210,82),(224,66),(246,58),(270,58),(286,68),(296,82),(298,92),(262,98),(222,104)),(26,58,34))
for x in(222,236,250,264,278):cv2.line(o,(x,64+D+abs(x-255)//4),(x-6,98+D),(150,120,40),3)
f(P((212,92),(256,86),(300,84),(301,94),(258,97),(213,103)),(214,156,44))
# deux plumes droites, dorées, dos au disque
for x in(239,267):
    f(P((x-11,30),(x-13,-20),(x-11,-58),(x-4,-76),(x+5,-78),(x+11,-62),(x+12,-20),(x+10,30)),(226,176,62));cv2.line(o,(x,28+D),(x,-70+D),(120,72,24),2)
    for y in range(-60,24,9):
        for s in(-1,1):cv2.line(o,(x,y+D),(x+s*9,y-7+D),(160,104,34),1)
# cornes de bélier torsadées, à l'horizontale
f(P((206,48),(214,58),(238,62),(253,56),(268,62),(292,58),(302,46),(300,56),(290,68),(266,72),(253,68),(240,72),(214,68)),(196,168,104))
cv2.circle(o,(253,32+D),22,(206,58,30),-1);cv2.circle(o,(253,32+D),22,K,3);cv2.circle(o,(247,26+D),8,(240,116,52),-1)
# arcade plus sévère
cv2.polylines(o,[P((288,84),(304,90),(322,97))],False,K,5)
X,Y,N=150,0,256
if 'monter' in sys.argv:
    q=np.array(Image.open('atelier/sobek_tete2.png').convert('RGB').resize((N,N),Image.LANCZOS)).astype(float);q+=bg-q[4,4].astype(float);p=o[Y:Y+N,X:X+N].astype(float)
    v=(np.abs(p-bg).max(2)<12).astype(np.uint8);v[:,82:]=0;v[158:]=0;q[cv2.erode(v,np.ones((3,3)))>0]=bg # un bouquet de plumes en trop
    m=(p.max(2)<150)&(p.max(2)>30)&(q.max(2)>30)&(np.mgrid[0:N,0:N][0]>150);g=np.clip(np.median(p[m]/np.maximum(q[m],6),0),.75,1.35);print('gain',g)
    x=np.arange(N);w=np.clip(np.minimum(x,N-1-x)/8,0,1);h=np.clip((N-1-x)/14,0,1);s=(h[:,None]*w[None])[...,None];o[Y:Y+N,X:X+N]=np.clip(q*s+p*(1-s),0,255);Image.fromarray(o).save('atelier/sobek_dieu_e.png')
else:Image.fromarray(o[Y:Y+N,X:X+N]).resize((384,384),Image.LANCZOS).save('atelier/sobek_tete2_ref.png')
