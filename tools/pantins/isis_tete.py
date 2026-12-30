"""Ébauche de la coiffe d'Isis en gros plan (x 150-342, y 0-192 du dessin après descente de 40 px, agrandie) : disque solaire entre deux longues cornes de vache, posé sur la perruque"""
import numpy as np,cv2
from PIL import Image
from scipy.interpolate import splprep,splev
a=np.array(Image.open('atelier/isis_dieu.png').convert('RGB'));bg=a[20,20];k=3
b=np.full((256,256,3),bg,np.uint8);b[60:256]=a[0:196,130:386];b[:60]=bg # le corps descend de 60 px pour laisser la place à la coiffe
im=cv2.resize(b,(768,768),interpolation=cv2.INTER_LANCZOS4);Y,X=np.mgrid[0:768,0:768];N=(18,14,22)
im[(Y<(60+92)*k)&(X>50*k)]=bg
def forme(P,c,ep=8):
    P=[(x*k,y*k) for x,y in P];t,_=splprep(np.array(P+[P[0]],float).T,s=0,per=1);q=np.array(splev(np.linspace(0,1,240),t)).T.astype(np.int32);cv2.fillPoly(im,[q],c,cv2.LINE_AA);cv2.polylines(im,[q],True,N,ep,cv2.LINE_AA)
# calotte de la perruque tressée
forme([(74,176),(76,150),(90,130),(118,122),(146,128),(162,142),(168,158),(168,172),(120,176)],(34,28,38))
for i in range(8):cv2.ellipse(im,(120*k,176*k),((14+i*5)*k,50*k),0,180,360,(66,56,70),3,cv2.LINE_AA)
# bandeau d'or, puis petit socle rond, cornes et disque
forme([(76,164),(120,160),(168,154),(171,166),(120,173),(77,176)],(222,172,64),7)
forme([(98,122),(120,118),(144,122),(144,136),(120,132),(98,136)],(222,172,64),7)
cv2.circle(im,(121*k,76*k),31*k,N,-1,cv2.LINE_AA);cv2.circle(im,(121*k,76*k),29*k,(232,170,52),-1,cv2.LINE_AA);cv2.circle(im,(114*k,68*k),14*k,(248,206,104),-1,cv2.LINE_AA)
for s in(-1,1):forme([(121+s*x,y) for x,y in((2,124),(26,116),(40,96),(46,66),(44,34),(38,14),(37,36),(36,64),(30,90),(18,106),(2,112))],(230,214,184),7)
Image.fromarray(im).resize((384,384),Image.LANCZOS).save('atelier/isis_tete_ref.png')
