"""Illustrations peintes, lumière des anciennes : retouches et cadrage buste (480x640, comme img/legendes). Écrit atelier/fin_<clé>.webp"""
import os,sys,numpy as np,cv2
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/atelier/'
CAD=dict(ogun=(40,60,850),oya=(30,40,860),yemoja=(60,90,840),mamiwata=(95,30,810),shango=(0,60,880),oshun=(110,50,850)) # coin et largeur, hauteur = 4/3
def pose(a,k,x,y,m,f=10): # recolle la retouche k, seulement là où m vaut 1, bords fondus
    p=D+f'or_{k}_ret.png'
    if not os.path.exists(p):return a
    r=np.array(Image.open(p).convert('RGB')).astype(float);h,w=r.shape[:2];M=np.zeros((h,w),np.float32)
    for q in m:cv2.fillPoly(M,[np.array(q,np.int32)],1)
    M=cv2.GaussianBlur(M,(0,0),f)[...,None];z=a[y:y+h,x:x+w].astype(float);a[y:y+h,x:x+w]=(r*M+z*(1-M)).astype(np.uint8);return a
def gomme(a,q,r=7):m=np.zeros(a.shape[:2],np.uint8);cv2.polylines(m,[np.array(q,np.int32)],False,255,r[0]);return cv2.inpaint(a,m,r[1],cv2.INPAINT_TELEA)
for k,(x,y,w) in CAD.items():
    a=np.array(Image.open(D+f'or_{k}.webp').convert('RGB')).copy()
    if k=='yemoja':a=gomme(a,[(277,146),(233,296)],(17,7))
    if k=='mamiwata':a=gomme(a,[(554,276),(554,300)],(34,7))
    if k=='ogun':a=pose(a,k,0,560,[[(150,305),(290,305),(290,640),(150,640)]])
    if k=='oya':a=pose(a,k,0,680,[[(66,90),(240,90),(240,250),(66,250)]],8)
    h=w*4//3;Image.fromarray(a[y:y+h,x:x+w]).resize((480,640),Image.LANCZOS).save(D+f'fin_{k}.webp',quality=90)
W=Image.new('RGB',(6*326,2*440),(24,20,26))
for i,k in enumerate(CAD):
    for j,p in enumerate((os.path.dirname(D[:-1])+f'/../../img/legendes/{k}.webp',D+f'fin_{k}.webp')):W.paste(Image.open(p).convert('RGB').resize((320,427),Image.LANCZOS),(i*326+3,j*440+6))
W.save(sys.argv[1] if len(sys.argv)>1 else '/tmp/comparaison.png')
