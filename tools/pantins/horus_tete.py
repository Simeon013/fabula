"""Ébauche de la tête d'Horus en gros plan (x 150-406, y 0-256 du dessin, agrandie 3 fois) : pschent aux courbes justes, œil dégagé, marque du faucon sur la joue"""
import numpy as np,cv2
from PIL import Image,ImageFilter
from scipy.interpolate import splprep,splev
a=Image.open('atelier/horus_dieu_b.png').convert('RGB');bg=a.getpixel((450,20));k=3
im=np.array(a.crop((150,0,406,256)).resize((768,768),Image.LANCZOS));Y,X=np.mgrid[0:768,0:768]
z=(Y<585)&(X<560);im[z&(Y<540)]=bg;N=(18,14,22)
# on remet la perruque et la joue depuis le dessin, sous la couronne
o=np.array(a.crop((150,0,406,256)).resize((768,768),Image.LANCZOS));im[540:]=o[540:]
def forme(P,c,fer=1,lisse=1,ep=9):
    P=[((x-150)*k,y*k) for x,y in P]
    if lisse:t,_=splprep(np.array(P+[P[0]],float).T,s=0,per=1);P=np.array(splev(np.linspace(0,1,200),t)).T
    q=np.array(P,np.int32);cv2.fillPoly(im,[q],c,cv2.LINE_AA);cv2.polylines(im,[q],True,N,ep,cv2.LINE_AA)
# tête de faucon, plus haute : calotte sombre, joue blanche, œil rond, larmier
forme([(232,186),(240,166),(262,158),(288,164),(306,180),(320,190),(312,206),(300,214),(292,232),(262,236),(240,220)],(238,232,220))
forme([(230,190),(238,166),(262,156),(290,162),(308,182),(296,184),(276,178),(256,182),(246,200)],(70,58,62))
im[Y>640]=np.where((o[Y>640].astype(int).sum(-1)<2000)[:,None],o[Y>640],im[Y>640])
c=lambda x,y:(int((x-150)*k),int(y*k))
cv2.fillPoly(im,[np.array([c(280,192),c(290,192),c(286,216),c(276,224),c(278,206)],np.int32)],(58,46,54),cv2.LINE_AA)
cv2.circle(im,c(285,186),25,N,-1,cv2.LINE_AA);cv2.circle(im,c(285,186),18,(222,150,40),-1,cv2.LINE_AA);cv2.circle(im,c(286,186),11,(10,8,12),-1,cv2.LINE_AA);cv2.circle(im,c(287.5,184),4,(255,255,255),-1,cv2.LINE_AA)
forme([(304,180),(316,180),(332,188),(338,202),(335,214),(330,204),(318,202),(306,202)],(226,176,60))
# perruque : bord qui rejoint la couronne
forme([(216,162),(248,158),(252,182),(246,230),(252,262),(196,262),(190,236),(200,200)],(34,44,84),lisse=0)
for i in range(5):cv2.line(im,c(222+i*7,164),c(202+i*10,256),(12,16,34),4,cv2.LINE_AA)
for y in range(176,256,15):cv2.line(im,c(204,y+6),c(246,y),(206,158,60),7,cv2.LINE_AA)
# couronne blanche, bulbe allongé, puis la rouge devant, avec son dossier et sa boucle
forme([(234,140),(232,100),(228,60),(236,30),(249,12),(260,14),(266,30),(276,62),(292,100),(300,140)],(240,237,228))
im[(Y>126*3)&(Y<160*3)&(X>(216-150)*3)&(X<(302-150)*3)]=(176,30,32)
forme([(212,162),(209,110),(200,52),(196,22),(206,18),(214,24),(222,70),(236,106),(262,114),(300,112),(302,160)],(176,30,32),lisse=0)
forme([(210,152),(303,150),(305,162),(211,165)],(222,172,64),lisse=0,ep=7)
P=np.array([c(290,112),c(300,92),c(316,74),c(330,72),c(334,82),c(326,88),c(321,82)],float);t,_=splprep(P.T,s=0);Q=np.array(splev(np.linspace(0,1,80),t)).T.astype(np.int32)
cv2.polylines(im,[Q],False,N,17,cv2.LINE_AA);cv2.polylines(im,[Q],False,(222,172,64),9,cv2.LINE_AA)
im[c(0,214)[1]:c(0,246)[1],c(312,0)[0]:c(350,0)[0]]=bg # l'ancien bec disparaît
forme([(262,206),(290,200),(312,205),(320,210),(308,218),(300,232),(292,250),(262,250)],(236,230,218),ep=7);forme([(304,203),(322,203),(330,208),(318,212),(304,210)],(176,128,46),ep=5)
cv2.fillPoly(im,[np.array([c(280,196),c(290,196),c(287,220),c(276,232),c(278,208)],np.int32)],(58,46,54),cv2.LINE_AA)
Image.fromarray(im).resize((384,384),Image.LANCZOS).save('atelier/horus_tete_ref.png')
