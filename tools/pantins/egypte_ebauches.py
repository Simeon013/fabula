"""Ébauches corrigées, à faire redessiner d'un seul trait : Osiris (couronne atef, peau verte partout, crosse), Sobek (deux bras, sans sceptre, disque, plumes et cornes de bélier)."""
import numpy as np,cv2
from PIL import Image
N=(12,10,16)
L=lambda n:np.array(Image.open(f'atelier/{n}_dieu.png').convert('RGB'))
def P(a,q,c,bord=3):
    q=np.array(q,np.int32);cv2.fillPoly(a,[q],c)
    if bord:cv2.polylines(a,[q],True,N,bord)
def ligne(a,q,c,w,bord=3):
    q=np.array(q,np.int32);cv2.polylines(a,[q],False,N,w+2*bord);cv2.polylines(a,[q],False,c,w)
def plume(a,q,c,axe):P(a,q,c);cv2.polylines(a,[np.array(axe,np.int32)],False,(150,120,60),2)
# --- Osiris
a=L('osiris');bg=tuple(int(v) for v in a[20,20])
P(a,[(140,0),(330,0),(330,99),(302,122),(302,128),(210,150),(205,166),(140,166)],bg,0)
m=np.zeros(a.shape[:2],np.uint8)
for q in([(236,136),(262,136),(262,196),(282,200),(282,222),(236,204)],[(224,398),(275,398),(275,460),(224,460)],[(298,385),(326,385),(326,452),(298,452)],[(204,605),(300,605),(300,645),(204,645)]):cv2.fillPoly(m,[np.array(q,np.int32)],1)
f=a.astype(int);z=(m>0)&(f[...,0]-f[...,2]>16)&(f[...,0]>f[...,1]*1.25)&(f[...,0]<190)&(np.abs(f[...,1]-f[...,0])<90)
g=np.clip(f[...,0]/130,0,1.25)[...,None]*np.array([92,170,72]);a[z]=np.clip(g[z],0,255).astype(np.uint8)
plume(a,[(216,122),(202,92),(200,60),(206,34),(196,22),(210,14),(224,24),(230,50),(230,118)],(236,240,236),[(222,120),(214,84),(214,44),(208,24)])
plume(a,[(294,108),(306,80),(308,52),(304,30),(314,18),(300,10),(286,20),(280,46),(280,110)],(236,240,236),[(290,106),(296,76),(296,40),(302,20)])
P(a,[(222,128),(222,96),(228,66),(238,42),(246,30),(245,20),(249,13),(256,10),(263,13),(267,20),(266,30),(274,42),(284,66),(290,92),(292,112)],(246,244,238));P(a,[(226,122),(226,96),(232,68),(240,46),(244,48),(238,70),(236,96),(238,120)],(204,204,216),0)
P(a,[(208,132),(300,108),(302,124),(212,148)],(226,176,54))
P(a,[(292,214),(324,214),(324,250),(300,250)],tuple(int(v) for v in bg),0);ligne(a,[(304,258),(306,240),(308,224),(314,213),(324,209),(334,213),(338,223),(334,232)],(226,176,54),7)
for x,y in((305,248),(309,221),(324,209),(337,222)):cv2.circle(a,(x,y),4,(40,90,190),-1)
Image.fromarray(a).save('atelier/osiris_guide_ref.png')
# --- Sobek
a=L('sobek');bg=a[20,20].astype(float);f=a.astype(float)
for y in range(66,690):
    x0,x1=(96,140) if y<205 else(110,133);c0=bg if y<365 and x0<100 else f[y,x0-2];c1=f[y,x1+2] if y>205 else bg
    for x in range(x0,x1):k=(x-x0)/(x1-x0);a[y,x]=c0 if k<.5 else c1
B=tuple(int(v) for v in bg);P(a,[(98,312),(150,306),(182,296),(196,298),(204,342),(150,358),(98,366)],B,0);P(a,[(140,290),(184,288),(176,320),(166,352),(158,362),(142,362)],(16,56,34));ligne(a,[(146,300),(152,356)],(150,120,40),4,0)
ligne(a,[(214,296),(216,336),(222,372)],(84,44,26),32);ligne(a,[(206,300),(209,340)],(112,64,38),7,0);cv2.fillPoly(a,[np.array([(199,262),(231,268),(231,306),(197,306)],np.int32)],(88,48,28))
P(a,[(215,0),(330,0),(330,60),(300,86),(262,86),(225,86)],B,0)
for q in([(262,64),(252,40),(254,8),(262,4),(268,12),(270,60)],[(282,64),(290,40),(288,8),(280,4),(274,12),(272,60)]):P(a,q,(226,190,90))
ligne(a,[(222,78),(234,86),(250,80),(272,84),(294,80),(308,86),(322,76)],(214,196,150),7);cv2.circle(a,(272,64),17,N,-1);cv2.circle(a,(272,64),14,(232,96,40),-1)
Image.fromarray(a).save('atelier/sobek_guide_ref.png')
W=Image.new('RGB',(1040,704));W.paste(Image.open('atelier/osiris_guide_ref.png'),(0,0));W.paste(Image.open('atelier/sobek_guide_ref.png'),(526,0));W.save('/tmp/claude-0/s/798190100527/scratchpad/b.png')
