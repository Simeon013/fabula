"""Peigne d'or à manche, glissé dans la main baissée de Mami Wata : le manche passe derrière les doigts et le pouce, devant la paume."""
import numpy as np,cv2;from PIL import Image
NOIR=(14,8,12);OR=(236,176,52);CLAIR=(255,228,120);OMBRE=(168,104,28)
def peigne(): # manche à gauche, tête à droite, dents vers le bas ; 1 pixel = 2 px du dessin
    o=np.zeros((26,62,4),np.uint8)
    def r(x,y,w,h,c):o[y:y+h,x:x+w]=(*c,255)
    r(1,5,34,4,OR);r(1,5,34,1,CLAIR);r(1,8,34,1,OMBRE);r(0,4,4,6,OR);r(0,4,4,1,CLAIR);r(0,9,4,1,OMBRE)   # manche et pommeau
    r(33,3,27,7,OR);r(33,3,27,2,CLAIR);r(33,8,27,2,OMBRE);[r(x,6,2,1,(200,50,44)) for x in range(37,57,5)]  # dos, perles rouges
    r(33,10,3,12,OR);r(57,10,3,12,OR);[r(x,10,1,11,OR) for x in range(38,56,3)];return o
def pose(base,sortie):
    A=np.array(Image.open(base).convert('RGB'));H,W=A.shape[:2]
    M=np.zeros((H,W),bool);bg=A[5,5].astype(int);main=np.abs(A.astype(int)-bg).max(2)>34
    paume=np.zeros((H,W),np.uint8);cv2.fillPoly(paume,[np.array([(379,430),(386,429),(392,436),(392,447),(388,452),(382,440)])],1)
    p=np.pad(peigne(),((14,14),(14,14),(0,0)));p=np.kron(p,np.ones((2,2,1),np.uint8));a=14.;c,s=np.cos(np.radians(a)),np.sin(np.radians(a))
    prise=((14+18)*2,(14+7)*2);cible=(388,442) # point du manche tenu, place dans la main
    N=np.array([[c,-s,cible[0]-c*prise[0]+s*prise[1]],[s,c,cible[1]-s*prise[0]-c*prise[1]]]);q=cv2.warpAffine(p,N,(W,H),flags=cv2.INTER_NEAREST)
    f=q[...,3]>127;ct=cv2.dilate(f.astype(np.uint8),np.ones((5,5),np.uint8))>0;libre=~main|(paume>0)
    A[ct&libre]=NOIR;A[f&libre]=q[...,:3][f&libre];Image.fromarray(A).save(sortie)
if __name__=='__main__':
    # le dessin d'avant avait un peigne pendu au miroir : on prend le bas du miroir dans la version corrigée
    a=np.array(Image.open('mamiwata_essai2.png').convert('RGB'));b=np.array(Image.open('mamiwata_essai3.png').convert('RGB'));m=b.copy();m[375:548,350:470]=a[375:548,350:470]
    z=np.abs(m.astype(int)-a[5,5]).max(2)<22;m[z]=b[5,5];Image.fromarray(m).save('mamiwata_base.png') # pose('/tmp/mw.png',…) remettrait le peigne
