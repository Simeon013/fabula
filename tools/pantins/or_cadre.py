"""Illustrations peintes, lumière des anciennes : retouches et cadrage buste (480x640, comme img/legendes). Écrit atelier/fin_<clé>.webp"""
import os,sys,numpy as np,cv2
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/atelier/'
CAD=dict(ogun=(40,60,850),oya=(30,40,860),yemoja=(60,90,840),mamiwata=(95,30,810),shango=(0,60,880),oshun=(110,50,850),
 esu=(50,80,850),ochosi=(85,80,900),mawulisa=(32,70,1040),legba=(95,65,920),heviosso=(0,110,980),gu=(30,20,890),sakpata=(30,30,840)) # coin et largeur, hauteur = 4/3
def pose(a,k,x,y,m,f=10): # recolle la retouche k, seulement là où m vaut 1, bords fondus
    p=D+f'or_{k}_ret.png'
    if not os.path.exists(p):return a
    r=np.array(Image.open(p).convert('RGB')).astype(float);h,w=r.shape[:2];M=np.zeros((h,w),np.float32)
    for q in m:cv2.fillPoly(M,[np.array(q,np.int32)],1)
    M=cv2.GaussianBlur(M,(0,0),f)[...,None];z=a[y:y+h,x:x+w].astype(float);a[y:y+h,x:x+w]=(r*M+z*(1-M)).astype(np.uint8);return a
def gomme(a,q,r=7):m=np.zeros(a.shape[:2],np.uint8);cv2.polylines(m,[np.array(q,np.int32)],False,255,r[0]);return cv2.inpaint(a,m,r[1],cv2.INPAINT_TELEA)
def lame(o,a,y0=560,y1=800,y2=892): # Oya : sans garde, la lame (image d'origine o) est allongée jusque dans le poing
    w=cv2.resize(o[y0:y1],None,fx=1,fy=(y2-y0)/(y1-y0),interpolation=cv2.INTER_CUBIC);b=a.copy();b[y0:y2]=w
    M=np.zeros(a.shape[:2],np.float32);cv2.fillPoly(M,[np.array([(60,y0),(230,y0),(230,866),(188,878),(164,880),(120,880),(100,872),(60,850)],np.int32)],1)
    x=np.arange(a.shape[1]);C=np.clip(np.minimum((x-70)/24,(224-x)/38),0,1);C=(C*C*(3-2*C)).astype(np.float32) # côtés très fondus dans le ciel
    M=(cv2.GaussianBlur(M,(0,0),2.2)*C)[...,None];return (b*M+a*(1-M)).astype(np.uint8)
def clone(a,q,dx,dy,f=2.5): # recopie dans la zone q la peinture voisine décalée de (dx,dy), bords fondus
    M=np.zeros(a.shape[:2],np.float32);cv2.fillPoly(M,[np.array(q,np.int32)],1);M=cv2.GaussianBlur(M,(0,0),f)[...,None]
    return (np.roll(a,(-dy,-dx),(0,1))*M+a*(1-M)).astype(np.uint8)
def corde(a,p,q,cache): # corde d'arc fine, tendue de p à q, cachée derrière l'avant-bras entre deux hauteurs
    L=np.zeros(a.shape[:2],np.uint8);cv2.line(L,p,q,255,3,cv2.LINE_AA);L[cache[0]:cache[1]]=0
    M=(L/255*.8)[...,None];return (np.array([168,140,98])*M+a*(1-M)).astype(np.uint8)
for k,(x,y,w) in CAD.items():
    a=np.array(Image.open(D+f'or_{k}.webp').convert('RGB')).copy()
    if k=='yemoja':a=gomme(a,[(277,146),(233,296)],(17,7))
    if k=='mamiwata':a=gomme(a,[(554,276),(554,300)],(34,7))
    if k=='ogun':a=pose(a,k,0,560,[[(150,305),(290,305),(290,640),(150,640)]])
    if k=='oya':a=lame(a,pose(a.copy(),k,0,680,[[(66,90),(240,90),(240,250),(66,250)]],8))
    if k=='ochosi': # la tige et la flèche qui traversaient l'arc n'avaient pas de sens
        a=gomme(a,[(290,212),(192,925)],(9,5));a=gomme(a,[(16,932),(112,932)],(36,6));a=gomme(a,[(182,959),(330,979),(484,1003)],(15,5))
        a=clone(a,[(119,914),(194,914),(194,953),(119,953)],-3,-42,2);a=corde(a,(287,196),(222,1471),(1118,1290))
    if k=='sakpata':a=clone(a,[(222,962),(268,962),(272,1471),(224,1471)],-52,0,3) # manche court du balai rituel
    h=w*4//3;Image.fromarray(a[y:y+h,x:x+w]).resize((480,640),Image.LANCZOS).save(D+f'fin_{k}.webp',quality=90)
L=sys.argv[2].split(',') if len(sys.argv)>2 else list(CAD)
W=Image.new('RGB',(len(L)*326,2*440),(24,20,26))
for i,k in enumerate(L):
    for j,p in enumerate((os.path.dirname(D[:-1])+f'/../../img/legendes/{k}.webp',D+f'fin_{k}.webp')):W.paste(Image.open(p).convert('RGB').resize((320,427),Image.LANCZOS),(i*326+3,j*440+6))
W.save(sys.argv[1] if len(sys.argv)>1 else '/tmp/comparaison.png')
