"""Legba, gardien des carrefours : découpage du dessin, gestes et effets. Écrit legba_planche.png."""
import math,numpy as np;from marionnette import *
PEAU,OMBRE,ROUGE=(196,84,48),(128,48,34),(120,18,28)
m=Marionnette('legba_base.png',(133,21),726,42.5,(152,716),dict(EP=(66,212),CP=(31,312),EL=(247,212),CL=(265,312),cou=(158,140),taille=(160,340),pP=(76,650),pL=(204,650)),(350,290),sol=668)
P=m.poly;p=m.p
tete=P((150,-4),(300,60),(276,82),(236,107),(206,110),(206,152),(198,162),(180,165),(163,160),(147,150),(135,133),(133,118),(126,119),(119,112),(80,116),(50,110),(24,90),(24,70))
p['tete']=m.morceau(tete)
bP=P((34,205),(42,184),(58,172),(80,171),(95,180),(100,198),(95,222),(90,240),(84,262),(78,276),(62,293),(59,320),(-4,320),(-4,290),(18,240))
aP=P((-4,308),(62,308),(59,338),(52,364),(50,392),(65,418),(67,438),(53,444),(54,464),(-10,464))
p['brasP']=m.morceau(bP);p['avP']=m.morceau(aP)
q=p['avP'];q[(q[...,0]>60)&(q[...,1]<45)&(q[...,2]<50)&(np.arange(m.W)[None]>133+58)]=0 # pas de drap au bout des doigts
bL=P((251,238),(262,246),(276,275),(290,300),(294,322),(238,326),(240,296),(240,270));aL=P((238,312),(296,308),(304,370),(312,420),(300,458),(252,458),(256,404),(258,372),(244,345))
p['brasL']=m.sous(m.morceau(bL),m.os((250,212),(263,306),40,PEAU,OMBRE));p['avL']=m.morceau(aL)
jambe=lambda a,b:m.os(a,b,34,OMBRE)
p['piedP']=m.sous(m.morceau(P((30,640),(105,640),(105,732),(26,732))),jambe((78,612),(78,646)))
p['piedL']=m.sous(m.morceau(P((178,640),(300,640),(300,724),(178,724))),jambe((208,612),(207,648)))
bu=P((60,120),(230,120),(262,195),(262,246),(250,262),(240,285),(242,348),(70,348),(98,318),(94,298),(94,240),(96,180),(82,165))
p['buste']=m.morceau(bu&~tete&~(bP&~P((92,150),(104,150),(104,240),(92,240)))&~(bL&P((240,262),(300,230),(300,330),(240,330))))
m.peint(p['buste'],P((122,100),(200,100),(200,185),(122,170)),OMBRE) # cou, sous la tête
m.peint(p['buste'],P((58,184),(100,176),(100,300),(94,298),(80,272),(66,240)),OMBRE) # flanc, sous l'épaule
p['robe']=m.morceau(P((92,318),(242,322),(246,350),(254,430),(262,500),(274,644),(180,650),(26,646),(26,600),(44,530),(54,480),(62,440),(70,400),(78,350))&~aP&~aL&~P((180,626),(262,638),(262,660),(180,660))&~P((56,643),(105,643),(105,660),(56,660)))
m.peint(p['robe'],P((72,390),(80,390),(80,450),(64,450)),ROUGE)
m.visages('legba',tete,(146,8,280))
# à la taille du jeu ses yeux blancs disparaissaient dans l'ombre du chapeau : on leur garde deux points nets
y_,x_=np.mgrid[0:m.H,0:m.W]
for v,k in(('calme',1.),('effort',.85),('pouvoir',1.12)):
    o=m.VIS[v]=m.VIS[v].copy();z=np.minimum(((x_-133-167)/9.5)**2,((x_-133-193)/8)**2)+((y_-21-90)/(6.5*k))**2<k;o[z]=(255,252,240,1)
def fonce(o,bas=.27):
    """peau brun très foncé, comme les autres Vodun ; le pagne rouge, la paille et les perles ne bougent pas"""
    r,g,b=(o[...,i_]/255 for i_ in range(3));k=g/np.maximum(r,.01);z=(o[...,3]>.5)&(r>.16)&(k>bas)&(k<.62)&(b<g*(.98 if bas>.2 else 1.25))&(b/np.maximum(r,.01)<.42);l=(r*.5+g*.4+b*.1)[...,None];c=np.clip(np.where(l<.35,l/.35*np.array((92,46,26)),np.array((92,46,26))+(l-.35)/.35*np.array((62,40,26))),0,255);o=o.copy();o[z,:3]=c[z];return o
if os.environ.get('PEAU')!='avant':
    for k_ in p:
        if k_ not in('robe','tete'):p[k_]=fonce(p[k_])
    fz=P((112,78),(206,82),(206,190),(112,190))
    for D_ in[m.VIS]:
        for k_ in list(D_):o=D_[k_].copy();q_=fonce(o,.1);o[fz]=q_[fz];D_[k_]=o
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3.5*s,bP=1.6*s,aP=-1.5*s,bL=-1.6*s,aL=1.5*s,ond=2*s,ph=w,tete=1.1*math.sin(w+.6))
    if M=='marche':
        a_,b_,d_=pieds(i,140,76,204,0.9)
        return dict(y=d_,pen=4,ond=-10+6*s,ph=w*2,bP=17*co,aP=-12-6*co,bL=-15*co,aL=-14+6*co,pP=a_,pL=b_,tete=-3+1.5*s)
    if M=='attaque': # il ferme le passage : paume lancée droit devant
        g=lambda *L:cl(list(zip((0,4,5,6,8,11),L)),i)
        return dict(pen=g(0,-9,11,13,7,0),x=g(0,-14,26,30,14,0),bL=g(0,34,-76,-80,-46,0),aL=g(0,-104,-10,-6,-26,0),bP=g(0,16,38,38,18,0),aP=g(0,-30,-34,-36,-16,0),tete=g(0,5,-7,-8,-3,0),ond=g(0,12,-26,-22,12,0),ph=w,v='effort' if 2<=i<=8 else 'calme',avant=0,
            pL=(g(0,-2,12,13,6,0),g(0,-8,0,0,0,0),0),pP=(g(0,2,-18,-20,-8,0),0,0))
    if M=='pouvoir': # il ouvre grand les bras au centre du carrefour ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-14*L-4*s*(i>=4),bL=-84*L-4*s,aL=-52*L-3*s,bP=84*L+4*s,aP=52*L+3*s,tete=-7*L,ond=9*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(0,-14*L-4*s,8*L),pL=(0,-14*L-4*s,5*L),L=L,z=z)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-13,-7,-1,0),x=g(0,-24,-20,-8,0),ty=g(0,8,8,3,0),tete=g(0,-5,8,4,0),bP=g(0,22,16,6,0),aP=g(0,-98,-84,-26,0),bL=g(0,-34,-28,-8,0),aL=g(0,-134,-122,-10,0),avant=1 if 1<=i<=8 else 0,ond=g(0,26,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,4,3,1,0),0,0),pL=(g(0,2,1,0,0),0,0))
yy,xx=np.mgrid[0:C,0:C]
def effets(im,q,M,i,devant):
    if M=='pouvoir' and not devant and q['L']>0: # le carrefour : quatre chemins de lumière au sol
        X,Y=(xx-PX)/2.,(yy-PY+2)/1.;k=q['L'];u,v=np.abs(X+Y),np.abs(X-Y);d=np.hypot(X,Y);L=31*k;f=np.clip((L-d)/12,0,1)
        ch=(u<4)|(v<4);bo=((u<6.2)|(v<6.2))&~ch;al=np.where(bo,255,np.where(ch,120,0))*f
        im[...,:3]=np.where(bo[...,None],(255,222,130),(226,70,48));im[...,3]=al
        for n in range(3): # des lueurs partent du centre vers les quatre routes
            z=(np.abs(d-((i-4)*31/8+n*10.3)%31)<1.5)&((u<2.4)|(v<2.4))&(f>.15);im[z]=(255,250,224,255)
        for j in range(12):
            h=(j*31+i*8)%80;x=PX+(-1)**j*(20+(j*17)%28);y=PY-4-h
            if h<66*k:im[y:y+2,x:x+2]=(255,232,160,255) if j%3 else (230,84,60,255)
    if M=='attaque' and devant and i in(5,6,7,8): # une porte de lumière claque devant sa paume
        h,al=((9,255),(23,255),(27,190),(29,90))[i-5];x0,y0=PX+53,PY-50;X,Y=xx-x0,yy-y0;b=(X>=0)&(X<8)&(np.abs(Y)<h);c=b&((X<2)|(X>5)|(np.abs(Y)>h-3)|(np.abs(Y)<1.5))
        im[b]=(196,40,40,al*.7);im[c]=(255,232,150,al)
if __name__=='__main__':m.planche(pose,effets,'legba_planche.png')
