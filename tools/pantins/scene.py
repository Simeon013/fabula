"""Outils communs des maquettes de pouvoir : personnage, étiquette, écriture du gif."""
import cv2;from pouvoir_mawu import *
def palette(m,Q):m.pal=Image.fromarray(np.clip(np.concatenate([(lambda r:r[0][r[1]])(m.reduit(m.corps(q))) for q in Q]),0,255).astype(np.uint8)[None]).quantize(56,Image.MEDIANCUT,kmeans=3)
def perso(im,m,q,dx=0):
    c,a=m.reduit(m.corps(q));o,a=m.finit(c,a);o=o[...,:3].astype(float)
    if dx:o=np.roll(o,dx,1);a=np.roll(a,dx,1)
    coller(im,o,a)
def entre(A,B,k):
    """mélange deux poses"""
    f=lambda a,b:tuple(x+(y-x)*k for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*k
    r={}
    for n in set(A)|set(B):
        a,b=A.get(n),B.get(n);z=(0,0,0) if isinstance(a if a is not None else b,tuple) else 0
        r[n]=(a if k<.5 else b) or 'calme' if n=='v' else f(z if a is None else a,z if b is None else b)
    return r
def carre(im,x,y,k,c):
    x,y=int(x),int(y)
    if 0<=x<W-k and 0<=y<H-k:im[y:y+k,x:x+k]=c
def ecrit(image,N,titre,couleur,sortie,controle,K,Kp):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex:R_=list(ex.map(image,range(N),chunksize=6))
    P=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);O=[]
    for r in R_:q=Image.fromarray(r).resize((W*2,H*2),0);d=ImageDraw.Draw(q);d.rectangle((0,0,W*2,36),fill=(26,20,18));d.text((12,5),titre,font=P,fill=couleur);O.append(q)
    B=Image.new('RGB',(W*4,H*3));[B.paste(O[k].resize((W,H)),(n%4*W,n//4*H)) for n,k in enumerate(K)];B.save(controle)
    p=Image.new('RGB',(W*2,H*2*len(Kp)));[p.paste(O[k],(0,H*2*n)) for n,k in enumerate(Kp)];p=p.quantize(255);Q=[o.quantize(palette=p,dither=0) for o in O]
    Q[0].save(sortie,save_all=True,append_images=Q[1:],duration=[50]*(N-1)+[700],loop=0)
