"""Shango, orisha du tonnerre, roi d'Oyo : découpage, gestes et effets. Écrit shango_planche_v1.png."""
from marionnette import *
m=Marionnette('shango_base_v1.png',(0,0),667,42,(258,672),dict(EP=(170,208),CP=(130,302),MP=(126,222),EL=(350,212),CL=(362,308),cou=(258,172),taille=(256,335),pP=(205,590),pL=(312,590)),(360,215))
P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W]
def brunit(a): # la peau tirait sur l'orange : un brun plus profond, comme sur sa peinture
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>60)&(r>v*1.2)&(r<v*2.1)&(v>b*1.15)&(v<b*2.3)&~P((190,316),(320,316),(320,362),(190,362))&~((X_<150)&(Y_<197));o=a.copy()
    for k,t in enumerate((.82,.72,.70)):o[...,k]=np.where(z,a[...,k]*t,a[...,k])
    return o
m.src=brunit(m.src);PEAU,OMBRE,ROUGE,BOIS=(136,80,46),(92,52,32),(150,16,22),(120,62,36)
tete=P((180,174),(213,172),(218,160),(228,150),(238,146),(240,162),(262,170),(280,178),(300,176),(312,172),(322,168),(322,150),(310,130),(300,128),(298,95),(297,58),(285,48),(285,28),(265,15),(235,15),(213,33),(217,52),(209,70),(209,102),(199,113),(197,128),(184,138))
p['tete']=m.morceau(tete)
poing=P((102,199),(118,196),(140,196),(141,193),(152,195),(151,213),(142,215),(141,243),(125,249),(108,249),(101,230))
manche=P((122,192),(142,192),(140,260),(133,326),(140,335),(136,360),(106,360),(106,335),(114,326),(118,260))
hache=P((70,38),(184,38),(184,132),(146,132),(141,197),(118,197),(118,132),(70,132))
avant=P((102,236),(140,236),(138,268),(146,277),(151,296),(148,313),(140,325),(110,325),(95,302),(95,280),(100,262))
bras=P((146,206),(152,198),(165,190),(184,184),(196,194),(190,215),(184,230),(184,266),(178,282),(160,306),(140,325),(126,325),(130,290),(142,276),(139,256),(141,236))
src2=cv2.inpaint(np.clip(m.src,0,255).astype(np.uint8),((manche&P((95,247),(151,247),(151,322),(95,322)))*255).astype(np.uint8),5,cv2.INPAINT_TELEA).astype(np.float32)
p['avP']=m.morceau(avant,src2);p['mainP']=m.morceau(poing)
p['armeP']=m.sous(m.sous(m.morceau(hache),m.morceau(manche&(Y_>247))),m.os((131,190),(127,260),13,BOIS))
p['brasP']=m.sous(m.morceau(bras&~avant&~poing),m.os((164,232),(133,298),34,PEAU,OMBRE))
bL=P((352,192),(368,206),(367,238),(375,243),(374,262),(377,282),(386,302),(386,318),(336,316),(330,280),(330,262),(341,228));aL=P((336,300),(387,300),(393,325),(391,380),(390,395),(383,422),(366,446),(343,446),(335,425),(338,402),(350,388),(351,366),(340,340))
p['brasL']=m.sous(m.morceau(bL),m.os((346,212),(360,302),34,PEAU,OMBRE));p['avL']=m.sous(m.morceau(aL),m.os((362,306),(366,330),36,PEAU))
g=m.morceau(P((134,560),(207,577),(236,554),(238,600),(228,692),(134,692)))[:,::-1];d=int(2*204-(m.W-1));g=np.roll(g,d,1) # les deux pieds regardent l'ennemi
p['piedP']=m.sous(g,m.os((206,540),(204,610),34,OMBRE))
p['piedL']=m.sous(m.morceau(P((279,512),(293,533),(310,557),(333,570),(340,578),(340,625),(384,664),(382,692),(290,692),(294,600),(279,560))),m.os((310,540),(314,600),36,OMBRE))
robe=P((197,319),(318,319),(318,343),(331,363),(339,400),(341,440),(349,487),(345,560),(339,574),(333,570),(310,557),(293,533),(281,513),(279,547),(247,576),(237,562),(232,557),(207,577),(180,593),(172,597),(166,513),(164,487),(172,440),(182,367),(194,343))
p['robe']=m.morceau(robe&~aL&~bras)
bu=(P((184,184),(210,160),(320,160),(368,190),(364,204),(342,228),(330,262),(337,300),(337,382),(318,382),(318,345),(196,345),(196,318),(182,302),(195,290),(184,262),(184,230),(196,194)))
p['buste']=m.morceau(bu&~tete);m.peint(p['buste'],P((186,190),(214,166),(232,140),(292,140),(300,190),(230,210)),OMBRE);m.peint(p['buste'],P((290,165),(325,165),(330,190),(290,200)),ROUGE);m.peint(p['buste'],P((186,190),(200,186),(196,240),(186,250)),OMBRE)
m.visages('shango',tete,(165,0,180))
yeux=np.minimum(((X_-268)/8)**2,((X_-292)/5)**2)+((Y_-105)/5)**2<1
o=m.VIS['pouvoir']=m.VIS['pouvoir'].copy();o[yeux]=(255,250,225,1)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3.5*s,bP=-1.5*s,aP=1.5*s,bL=-1.8*s,aL=-1.2*s,ond=2*s,ph=w,tete=.6*math.sin(w+.6))
    if M=='marche':
        pas=lambda f:(38*math.cos(f),-24*max(0,-math.sin(f)),-14*max(0,-math.sin(f)));a,b=pas(w),pas(w+math.pi)
        return dict(y=-7*abs(s),pen=4,ond=-9+6*s,ph=w*2,bP=7*co,aP=-6*co,wP=4,bL=-20*co,aL=-14-6*co,pP=(b[0]+20,b[1],b[2]),pL=(a[0]-20,a[1],a[2]),tete=-2)
    if M=='attaque': # la hache passe derrière la tête puis s'abat devant lui
        g=lambda *L:cl(list(zip((0,3,4,5,6,8,11),L)),i)
        return dict(pen=g(0,-11,-10,9,16,14,0),x=g(0,-16,-14,24,34,28,0),bP=g(0,96,104,214,248,256,360),aP=g(0,-104,-104,-138,-146,-138,0),wP=g(0,-26,-34,-4,12,6,-360),bL=g(0,-34,-36,22,34,26,0),aL=g(0,-30,-30,-26,-20,-14,0),tete=g(0,5,5,-5,-8,-6,0),ond=g(0,13,14,-22,-26,-16,0),ph=w,v='effort' if 2<=i<=8 else 'calme',pL=(g(0,-2,-2,16,20,16,0),0,0),pP=(g(0,2,2,-16,-20,-14,0),0,0))
    if M=='pouvoir': # hache tendue vers le ciel, la foudre y descend ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-8*L-3*s*(i>=4),bP=140*L+2*s,aP=-134*L-2*s,wP=6*L,bL=-42*L+3*s,aL=-34*L,tete=-7*L,ond=10*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(-14*L,0,0),pL=(14*L,0,0),L=L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-13,-7,-1,0),x=g(0,-24,-20,-8,0),ty=g(0,8,8,3,0),tete=g(0,-8,8,4,0),bP=g(0,-14,-10,-4,0),aP=g(0,24,16,6,0),wP=g(0,-20,-12,-4,0),bL=g(0,-34,-24,-8,0),aL=g(0,-56,-44,-14,0),ond=g(0,22,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0),pL=(g(0,2,1,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='attaque' and not devant and i in(5,6,7): # la trace de la hache
        cx,cy=PX+2,PY-54;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-120,-30),(-70,12),(-24,24))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<60)&(d>60-14*f)
        im[z]=((255,240,200,235),(255,214,130,200),(236,150,70,120))[i-5]
if __name__=='__main__':m.planche(pose,effets,'shango_planche_v1.png')
