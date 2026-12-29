"""Le gubasa de Gu : large lame de fer sans garde, dos droit à crochet, tranchant bombé, croix ajourée. Écrit gubasa.png (main en 60,70)."""
import numpy as np,cv2;from PIL import Image
H,W=190,60;Z=2;L=lambda p:np.array([[round(x*8),round(y*8)] for x,y in p],np.int32)
def rempli(p):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[L(p)],1,shift=3);return m>0
im=np.zeros((H,W,4),np.uint8)
def pose(m,c):im[m]=(*c,255)
# lame : dos à gauche, tranchant à droite, plus large vers le bout
bord=[(24,58),(27,54),(35,56),(42,74),(47,96),(50,118),(50,136),(46,152),(38,166),(27,177),(20,170),(17,158),(11,153),(14,147),(19,146),(20,120),(21,90)]
lame=rempli(bord);Y,X=np.mgrid[0:H,0:W]
d=cv2.distanceTransform(lame.astype(np.uint8),cv2.DIST_L2,5);droite=np.array([np.where(l)[0].max() if l.any() else 0 for l in lame])[:,None]-X
pose(lame,(112,118,134));pose(lame&(X>27),(140,147,163));pose(lame&(droite<11),(176,183,198));pose(lame&(droite<6),(232,236,244)) # biseau clair du tranchant
pose(lame&(X<24)&(Y>60),(74,78,94))
pose(lame&((X+2*Y)%23<2)&(droite>=11)&(X>27),(158,165,181)) # traces de forge
z=lame&(np.abs((Y%8)-4)+24==X)&(Y>66)&(Y<150);pose(z,(60,62,78)) # zigzag gravé le long du dos
croix=((np.abs(X-33)<=2)&(np.abs(Y-120)<=10))|((np.abs(Y-120)<=2)&(np.abs(X-33)<=7));pose(cv2.dilate(croix.astype(np.uint8),np.ones((3,3)))>0,(52,54,70));im[croix]=0
# poignée de bois gainée de cuir et pommeau
m=rempli([(25,20),(33,20),(34,60),(25,60)]);pose(m,(104,58,38));pose(m&((Y-X//2)%7<2),(62,32,26));pose(m&(X>30),(134,80,50))
m=(X-29)**2+(Y-15)**2<36;pose(m,(120,126,142));pose(m&(X+Y<42),(190,196,210))
m=rempli([(22,56),(37,56),(37,61),(22,61)]);pose(m,(92,96,112)) # virole
p=im[...,3]>0;v=(cv2.dilate(p.astype(np.uint8),np.ones((3,3)),iterations=1)>0)&~p&~croix;pose(v,(14,8,12))
Image.fromarray(im).resize((W*Z,H*Z),0).save('gubasa.png')
