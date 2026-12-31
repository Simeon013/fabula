"""Seth : l'épée illogique est retirée, une épée courbe dessinée d'après celle du Met (322443) -> guide à redessiner en gros plan (seth_epee_guide_ref.png), puis « monter » recolle le gros plan."""
import sys,numpy as np,cv2
from PIL import Image
X,Y,N=134,340,256;K=(12,10,14)
a=np.array(Image.open('atelier/seth_dieu.png').convert('RGB'));bg=a[20,20].copy()
if 'monter' not in sys.argv:
    yy,xx=np.mgrid[0:704,0:512];z=np.zeros(a.shape[:2],np.uint8);main=np.zeros_like(z)
    cv2.fillPoly(main,[np.array([(170,378),(204,376),(210,392),(211,414),(204,427),(190,428),(181,421),(172,402)],np.int32)],1)
    cv2.fillPoly(z,[np.array([(76,588),(76,560),(166,392),(172,424),(184,430),(92,590)],np.int32)],1);a[(z>0)&(main==0)]=bg
    z[:]=0;cv2.fillPoly(z,[np.array([(205,372),(222,358),(234,364),(232,380),(218,400),(236,424),(240,452),(232,472),(222,456),(210,436),(196,430)],np.int32)],1);z=(z>0)&(main==0);a[z]=(26,24,28)
    for k in range(3):cv2.line(a,(214+k*8,384),(208+k*9,458),(12,10,14),2)
    cv2.line(a,(182,464),(240,472),(110,26,30),5)
    main_=a.copy()
    lame=np.array([(200,408),(226,424),(244,438),(256,456),(270,476),(290,496),(314,512),(340,522),(352,522),(350,512),(330,502),(312,486),(298,466),(284,446),(268,430),(248,416),(208,396)],np.int32)
    cv2.fillPoly(a,[lame],(168,128,66));cv2.polylines(a,[lame],True,K,3);cv2.polylines(a,[np.array([(214,407),(248,424),(270,450),(294,480),(322,504),(344,516)],np.int32)],False,(226,196,120),3)
    p=np.array([(150,374),(158,362),(180,388),(176,404),(160,390)],np.int32);cv2.fillPoly(a,[p],(92,56,30));cv2.polylines(a,[p],True,K,3)
    a[main>0]=main_[main>0];Image.fromarray(a).save('atelier/seth_dieu_a.png');Image.fromarray(a[Y:Y+N,X:X+N]).resize((384,384),Image.LANCZOS).save('atelier/seth_epee_guide_ref.png')
