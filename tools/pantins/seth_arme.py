"""Seth : épée courbe (d'après celle du Met, 322443) dans la main proche du corps seth_dieu_d.png.
sans argument : ébauche du gros plan -> atelier/seth_arme_ref.png ; « monter » -> atelier/seth_dieu_e.png"""
import sys,numpy as np,cv2
from PIL import Image
X,Y,N=150,340,256;K=(12,8,12);a=np.array(Image.open('atelier/seth_dieu_d.png').convert('RGB'));bg=a[20,20].copy();s0=a.copy()
main=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(main,[np.array([(188,384),(214,382),(232,390),(239,404),(236,420),(226,432),(206,434),(192,420)],np.int32)],1)
p=np.array([(166,376),(176,362),(200,392),(196,410)],np.int32);cv2.fillPoly(a,[p],(74,44,28));cv2.polylines(a,[p],True,K,3);p=np.array([(158,372),(172,354),(180,362),(168,380)],np.int32);cv2.fillPoly(a,[p],(206,152,52));cv2.polylines(a,[p],True,K,3)
l=np.array([(228,404),(250,418),(270,428),(290,436),(312,450),(330,470),(342,494),(350,522),(352,548),(344,544),(334,526),(318,508),(298,494),(278,480),(264,462),(252,446),(236,434),(222,424)],np.int32)
cv2.fillPoly(a,[l],(122,82,44));cv2.polylines(a,[l],True,K,3)
cv2.polylines(a,[np.array([(238,420),(258,436),(280,452),(304,468),(324,490),(340,520)],np.int32)],False,(76,48,30),3);cv2.polylines(a,[np.array([(262,456),(280,475),(300,489),(320,503),(336,523),(346,540)],np.int32)],False,(244,214,140),3)
a[main>0]=s0[main>0]
if 'monter' in sys.argv:
    q=np.array(Image.open('atelier/seth_arme.png').convert('RGB').resize((N,N),Image.LANCZOS)).astype(float);q+=bg-q[4,-5].astype(float)
    r=a[Y:Y+N,X:X+N].astype(float);m=(np.abs(r-bg).max(2)>40)&(r.max(2)>30);m[:,95:215]=False # accorder la lumière au corps, hors de l'épée
    g=np.median(r[m]/np.maximum(q[m],6),0);print('gain',g);e=np.abs(q-bg).max(2)>26;q[e]*=np.clip(g,.8,1.5)
    x=np.arange(N);w=np.clip(np.minimum(x,N-1-x)/8,0,1);s=(w[:,None]*w[None])[...,None];p=a[Y:Y+N,X:X+N].astype(float);a[Y:Y+N,X:X+N]=np.clip(q*s+p*(1-s),0,255);Image.fromarray(a).save('atelier/seth_dieu_e.png')
else:Image.fromarray(a[Y:Y+N,X:X+N]).resize((384,384),Image.LANCZOS).save('atelier/seth_arme_ref.png')
