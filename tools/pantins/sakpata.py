"""Sakpata, roi de la terre : découpage, gestes et effets. Écrit sakpata_planche.png."""
from marionnette import *
PEAU,OMBRE=(106,52,36),(66,28,24)
m=Marionnette('sakpata_base.png',(0,0),663,38.5,(290,740),dict(EP=(206,228),CP=(184,325),MP=(170,448),EL=(368,228),CL=(382,325),cou=(292,165),taille=(295,365),pP=(226,690),pL=(330,690)),(380,310))
P=m.poly;p=m.p
tete=P((206,42),(245,12),(285,8),(314,28),(316,72),(332,95),(338,120),(338,146),(333,166),(320,172),(300,166),(283,157),(269,151),(262,131),(250,127),(245,100),(253,88),(232,82))
p['tete']=m.morceau(tete)
cape=P((232,160),(267,156),(264,172),(280,193),(300,197),(317,190),(321,168),(345,178),(352,184),(388,200),(416,255),(402,278),(390,280),(355,291),(320,297),(290,297),(255,293),(222,286),(195,275),(172,277),(153,262),(156,245),(180,203),(230,180))&~tete
p['cape']=m.morceau(cape)
aP=P((150,322),(212,322),(211,352),(198,380),(199,412),(196,430),(193,465),(176,466),(171,452),(151,461),(143,440),(148,380));bP=P((172,262),(230,262),(224,300),(210,324),(208,334),(153,334),(160,315),(170,290))
p['avP']=m.morceau(aP);p['brasP']=m.sous(m.morceau(bP&~cape),m.os((206,228),(196,305),46,PEAU,OMBRE))
q=p['avP'];q[(y_:=np.arange(m.H)[:,None])*0+(np.arange(m.W)[None])>199]=0
balai=P((157,452),(178,446),(174,475),(152,560),(152,592),(148,660),(137,720),(102,748),(50,762),(30,742),(38,690),(50,658),(75,638),(92,600),(108,578),(108,560),(124,556),(138,500))
p['armeP']=m.sous(m.morceau(balai),m.os((172,436),(160,480),9,(110,64,40)))
aL=P((352,318),(410,316),(416,350),(420,372),(430,374),(436,405),(440,440),(434,466),(398,466),(392,450),(397,412),(386,396),(383,386),(372,368),(358,352));bL=P((352,280),(392,276),(400,305),(412,336),(358,346),(355,320))
p['avL']=m.morceau(aL);p['brasL']=m.sous(m.morceau(bL&~cape),m.os((368,228),(380,310),40,PEAU,OMBRE))
jambe=lambda a,b:m.os(a,b,26,OMBRE)
p['piedP']=m.sous(m.morceau(P((180,698),(250,698),(250,750),(180,750))),jambe((230,664),(228,704)));p['piedL']=m.sous(m.morceau(P((308,698),(356,696),(364,702),(408,710),(408,742),(308,742))),jambe((332,664),(330,704)))
p['buste']=m.morceau((P((224,280),(362,280),(358,345),(356,378),(230,378),(230,356),(207,353),(209,324),(222,302))&~aP&~bL)|(P((262,140),(330,140),(326,200),(258,200))&~tete))
m.peint(p['buste'],P((264,140),(326,140),(322,205),(262,205)),OMBRE)
p['robe']=m.morceau(P((230,343),(360,343),(364,362),(374,400),(389,460),(386,520),(397,600),(410,670),(396,684),(355,697),(300,702),(240,702),(180,684),(173,660),(184,600),(196,500),(198,455),(214,400),(230,360))&~aP&~aL)
Y_,X_=np.mgrid[0:m.H,0:m.W]
for n,z in(('brasP',Y_<372),('avP',Y_<376),('brasL',Y_<372),('avL',Y_<372),('buste',(Y_>292)&(Y_<342)&(X_>236)&(X_<356))):p[n]=m.points(p[n],z,6.2,24)
m.visages('sakpata',tete,(166,8,220))
Y_,X_=np.mgrid[0:m.H,0:m.W]
o=m.VIS['pouvoir']=m.VIS['pouvoir'].copy();o[np.minimum(((X_-306)/8)**2,((X_-326)/6)**2)+((Y_-127)/5.5)**2<1]=(255,244,226,1)
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=3.5*s,bP=1.4*s,bL=-1.6*s,aL=1.5*s,wP=-1.4*s,ond=2*s,ph=w,tete=.7*math.sin(w+.6))
    if M=='marche':
        pas=lambda f:(32*math.cos(f),-20*max(0,-math.sin(f)),-12*max(0,-math.sin(f)));a,b=pas(w),pas(w+math.pi)
        return dict(y=-6*abs(s),pen=3,ond=-10+6*s,ph=w*2,bP=11*co+4,aP=-8-4*co,wP=8-6*co,bL=-16*co,aL=-14+6*co,pP=(b[0]+26,b[1],b[2]),pL=(a[0]-26,a[1],a[2]),tete=-2)
    if M=='attaque': # un grand coup de balai qui soulève la terre
        g=lambda *L:cl(list(zip((0,4,5,6,8,11),L)),i)
        return dict(pen=g(0,-8,9,12,7,0),x=g(0,-14,22,28,14,0),bP=g(0,44,-34,-58,-30,0),aP=g(0,64,-30,-34,-20,0),wP=g(0,26,-18,-26,-6,0),bL=g(0,-22,24,28,14,0),aL=g(0,-40,-20,-16,-10,0),tete=g(0,4,-5,-6,-3,0),ond=g(0,14,-24,-22,12,0),ph=w,v='effort' if 2<=i<=8 else 'calme')
    if M=='pouvoir': # balai levé, main ouverte : la fièvre monte de la terre ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return dict(y=-12*L-4*s*(i>=4),bP=104*L+3*s,aP=62*math.sqrt(L)+2*s,wP=22*L+4*s,bL=-92*L-4*s,aL=-34*L-3*s,tete=-5*L,ond=9*s*L,ph=z,v='pouvoir' if i>=2 else 'effort',pP=(0,-12*L-4*s,6*L),pL=(0,-12*L-4*s,4*L),L=L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(pen=g(0,-13,-7,-1,0),x=g(0,-24,-20,-8,0),ty=g(0,8,8,3,0),tete=g(0,-8,8,4,0),bP=g(0,16,12,4,0),aP=g(0,10,8,2,0),wP=g(0,-20,-14,-4,0),bL=g(0,-34,-28,-8,0),aL=g(0,-130,-118,-10,0),avant=1 if 1<=i<=8 else 0,ond=g(0,24,10,-6,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0),pL=(g(0,2,1,0,0),0,0))
def effets(im,q,M,i,devant):
    if M=='pouvoir' and q.get('L',0)>0: # cercles de points blancs sur la terre rouge, comme ceux de sa peau
        k=q['L']
        if not devant:
            e=np.hypot((xx-PX)/(50*k+1),(yy-PY+2)/(17*k+1));z=e<1;im[z,:3]=(150,34,30);im[z,3]=(150*(1-e[z])**.5+40).astype(int)
            for r,n,v in((46,20,1),(32,14,-1),(18,8,1)):
                for j in range(n):a=2*math.pi*(j+v*(i%4)/4)/n;eclat(im,PX+r*k*math.cos(a)-1,PY-2+r*.34*k*math.sin(a)-1,(255,240,220))
        for j in range(18): # la fièvre monte
            if (j%2==0)==bool(devant):
                h=(j*23+(i-4)*11)%88;x=PX+38*math.sin(j*2.4+h*.05);y=PY-4-h
                if h<78*k:eclat(im,x,y,((226,64,44),(255,240,220),(250,150,70))[j%3],3 if j%3==0 else 2)
    if M=='attaque' and devant and 5<=i<=8: # la terre et les grains volent
        t=i-4
        for j in range(20):
            a=-.15-1.1*((j*7)%20)/20;v=9+(j*5)%8;x=PX+30+math.cos(a)*v*t;y=PY-8+math.sin(a)*v*t+1.7*t*t
            if y<PY+4:eclat(im,x,y,((178,74,40),(222,140,72),(255,240,220))[j%3],4-t//2 if j%3==0 else 2)
if __name__=='__main__':m.planche(pose,effets,'sakpata_planche.png')
