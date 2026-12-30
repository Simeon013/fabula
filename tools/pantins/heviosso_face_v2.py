"""Heviosso, dieu du tonnerre : tête de bélier sur un corps puissant, cape, grande hache double. Écrit heviosso_planche.png."""
from marionnette import *
HA,WA=768,640;PEAU,OMB=(70,65,69),(46,42,48);BLEU=(12,12,104);Y,X=np.mgrid[0:HA,0:WA].astype(np.float32)
def poly(*p):m=np.zeros((HA,WA),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
class Belier(Marionnette):
    def __init__(s,h=47):
        super().__init__('heviosso_base.png',(0,0),714,h,(320,742),dict(EP=(230,264),CP=(206,326),MP=(135,303),EL=(466,266),CL=(494,336),cou=(345,215),taille=(340,385),HP=(262,425),GP=(238,560),HL=(405,425),GL=(436,560),mach=(344,158)),(410,190),sol=684)
        P,f=s.p,s.morceau
        hache=poly((12,20),(158,14),(160,166),(124,178),(152,262),(168,332),(212,480),(208,508),(190,508),(138,344),(98,196),(60,200),(12,130));poing=poly((98,284),(104,272),(138,268),(142,256),(166,258),(167,284),(178,300),(176,334),(160,336),(140,348),(116,338))
        aP=poing|poly((166,284),(196,286),(214,318),(224,344),(200,360),(172,360),(160,334));bP=poly((206,250),(212,226),(252,236),(264,300),(238,336),(216,352),(204,322),(192,290),(196,268))
        bL=poly((428,246),(502,240),(516,302),(500,350),(474,346),(432,306));aL=poly((468,334),(500,302),(540,324),(550,384),(564,404),(564,464),(530,484),(498,474),(498,430),(504,396),(478,376))
        mante=poly((206,258),(204,226),(240,184),(280,170),(302,166),(306,196),(330,226),(362,222),(374,190),(400,206),(414,184),(430,170),(466,184),(494,214),(506,262),(488,248),(440,230),(396,226),(372,240),(334,256),(300,246),(282,226),(226,218),(214,244))
        fondcape=poly((372,176),(426,176),(424,200),(380,212))
        tete=poly((230,30),(420,30),(448,90),(440,130),(434,178),(410,184),(372,176),(374,200),(362,224),(330,228),(304,200),(300,150),(236,152))&~mante
        jupe=poly((262,364),(424,362),(424,400),(446,430),(470,506),(446,490),(410,494),(384,512),(372,534),(362,530),(366,602),(348,618),(274,612),(274,520),(250,496),(206,490),(250,404));buste=poly((244,214),(300,196),(420,196),(434,262),(442,300),(426,350),(424,370),(262,370),(264,320),(256,300),(244,262))
        jP=poly((198,484),(238,484),(282,512),(276,560),(276,620),(264,650),(274,690),(270,716),(170,732),(126,722),(130,698),(206,654),(186,530));jL=poly((370,534),(410,484),(470,484),(474,550),(498,590),(492,650),(504,682),(556,720),(552,748),(466,752),(442,722),(448,680),(438,650),(408,622),(400,582))
        P['hache']=s.sous(f(hache&~poing),s.os((124,250),(156,356),13,(122,70,36)));P['hache']=s.epaissit(P['hache'],(Y>190),3)
        P['aP'],P['bP'],P['aL']=f(aP),s.sous(f(bP&~hache),s.os((232,262),(212,322),52,PEAU,OMB)),f(aL);P['bL']=s.sous(f(bL&~mante),s.os((466,266),(490,328),50,PEAU,OMB))
        P['mante']=f(mante&~tete);P['buste']=f(buste&~mante&~bP&~bL);s.peint(P['buste'],poly((216,236),(300,200),(420,200),(490,240),(470,310),(424,340),(268,340),(222,300)),PEAU);P['jupe']=f(jupe)
        for k,j,H_,G_ in(('P',jP,'HP','GP'),('L',jL,'HL','GL')):
            u=j&~jupe;P['cu'+k]=s.sous(f(u&(Y<576)),s.os(s.J[H_],s.J[G_],64,PEAU,OMB));P['ti'+k]=s.sous(f(u&(Y>=548)),s.os(s.J[G_],(s.J[G_][0],s.J[G_][1]+6),52,PEAU))
        # la cape entière, avec ce que le corps cachait
        tour=poly((214,220),(250,300),(200,356),(165,404),(100,452),(62,516),(48,566),(76,536),(100,528),(126,538),(150,566),(194,594),(280,600),(400,602),(492,592),(556,554),(562,576),(600,612),(606,560),(586,490),(562,436),(530,320),(500,230));autre=hache|aP|bP|bL|aL|jupe|buste|jP|jL|mante|tete
        c=f(tour&~nd.binary_dilation(autre,iterations=3));z=tour&(c[...,3]<.5);bas=np.interp(X[0],[190,280,400,495],[592,600,602,590]);c[z]=(*BLEU,1);o=z&(Y>bas-30)&(X>190)&(X<495);c[o]=(186,140,48,1);o&=(Y<bas-26)|(Y>bas-3)|(X%13<2);c[o]=(60,38,20,1);P['cape']=c;P['col']=np.zeros((HA,WA,4),np.float32);P['col'][fondcape&~mante]=(*BLEU,1)
        # visages : œil et mâchoire
        T=f(tete);mach=poly((338,158),(376,156),(394,165),(428,166),(434,184),(368,184),(334,176))&tete;oe=((X-362)/15)**2+((Y-113)/9)**2<1
        def vis(ouv,oeil):
            o=T.copy()
            if ouv:
                b=T*mach[...,None];o[mach]=0;g=np.zeros_like(T);w=cv2.warpAffine(b,R(ouv,s.J['mach'])[:2],(WA,HA),flags=cv2.INTER_NEAREST);q=[(346,156),(428,163)]+[tuple((R(ouv,s.J['mach'])@np.array([x,y,1]))[:2]) for x,y in((424,170),(346,164))]
                z=np.zeros((HA,WA),np.uint8);cv2.fillPoly(z,[np.array(q,np.int32)],1);g[z>0]=(96,24,30,1);l=(z>0)&(Y<169);g[l&(X>372)]=(236,226,206,1);o=s.sous(o,g);o=w+o*(1-w[...,3:])
            if oeil=='ferme':o[oe]=(*PEAU,1);z=np.zeros((HA,WA),np.uint8);cv2.polylines(z,[np.array([(346,108),(362,117),(378,113)],np.int32)],False,1,5);o[z>0]=(12,8,12,1)
            if oeil=='feu':o[((X-362)/17)**2+((Y-112)/10)**2<1]=(255,206,84,1);o[((X-363)/10)**2+((Y-112)/6)**2<1]=(255,252,226,1)
            return o
        s.VIS=dict(calme=T,effort=vis(9,None),pouvoir=vis(17,'feu'),douleur=vis(14,'ferme'))
    def vole(s,k,ph):
        """la cape ondule : de plus en plus fort vers l'ourlet"""
        q=np.clip((Y-250)/330,0,1);dx=k*q**1.5+7*np.sin(ph+q*3.4+X/150)*q;dy=5*np.sin(ph*1.+X/70)*q;return cv2.remap(s.p['cape'],X-dx.astype(np.float32),Y-dy.astype(np.float32),cv2.INTER_LINEAR)
    def corps(s,q):
        p={**dict(x=0,y=0,ty=0,pen=0,tete=0,bP=0,aP=0,wP=0,bL=0,aL=0,cP=0,tP=0,cL=0,tL=0,yP=0,yL=0,cape=0,ph=0,v='calme',dev=0),**q};J=s.J;c=np.zeros((C*K,C*K,4),np.float32);G=s.B@R(0,(0,0),p['x'],p['y']);U=G@R(p['pen'],J['taille'],0,p['ty'])
        def pose(o,M):
            nonlocal c;w=cv2.warpAffine(o,M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
        pose(s.vole(p['cape'],p['ph']),U);bp=U@R(p['bP'],J['EP']);ap=bp@R(p['aP'],J['CP']);bl=U@R(p['bL'],J['EL']);al=bl@R(p['aL'],J['CL']);w=ap@R(p['wP'],J['MP'])
        def bras():pose(s.p['bP'],bp);pose(s.p['hache'],w);pose(s.p['aP'],ap)
        for k in 'LP':h=G@R(p['c'+k],J['H'+k],0,p['y'+k]);pose(s.p['ti'+k],h@R(p['t'+k],J['G'+k]));pose(s.p['cu'+k],h)
        pose(s.p['col'],U);pose(s.p['buste'],U);pose(s.p['bL'],bl);pose(s.p['aL'],al);pose(s.ondule(s.p['jupe'],p['cape']*.35,p['ph']),G@R(p['pen']*.5,J['taille'],0,p['ty']*.6))
        if not p['dev']:bras()
        pose(s.VIS[p['v']],U@R(p['tete'],J['cou']))
        if p['dev']:bras()
        pose(s.p['mante'],U)
        g=w@np.array([88,100,1]);s.fer=(g[0]/K,g[1]/K);return c
m=Belier()
def pose(M,i):
    w=2*math.pi*i/12;S,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=4*S,bP=1.5*S,aP=-1.2*S,bL=-1.8*S,aL=1.4*S,tete=1.2*math.sin(w-.7),cape=3*S,ph=w)
    if M=='marche':
        def pas(f):return 15*math.cos(f),max(0,-math.sin(f))
        (a,u),(b,v)=pas(w),pas(w+math.pi);return dict(y=-7*abs(S),pen=5,tete=-3,cape=-16+5*S,ph=w,bP=7*co,aP=-4*co,bL=-14*co,aL=-8-6*co,cP=-b-6,tP=26*v,yP=-16*v,cL=-a+6,tL=26*u,yL=-16*u)
    g=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # la hache passe derrière la tête puis s'abat devant lui
        return dict(x=g(0,-16,0,24,16,0),pen=g(0,-11,2,15,9,0),ty=g(0,-4,-2,10,5,0),bP=g(0,62,104,-196+360,60,0),aP=g(0,34,48,34,20,0),wP=g(0,-22,-10,18,10,0),bL=g(0,-20,-6,16,8,0),aL=g(0,-26,-16,-6,-3,0),tete=g(0,-4,-4,-10,-5,0),cape=g(0,18,-14,-34,-14,0),cP=g(0,-3,2,9,5,0),cL=g(0,3,-6,-11,-6,0),tL=g(0,0,6,10,5,0),ph=w,v='effort' if 2<=i<=8 else 'calme',dev=int(i>=4 and i<=7))
    if M=='pouvoir': # hache dressée vers le ciel, la foudre répond ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;S=math.sin(z)
        return dict(y=-4*L,ty=-6*L-3*S,pen=-3*L,tete=-9*L+1.5*S,bP=74*L+2*S,aP=20*L,wP=-76*L+3*S,bL=-34*L-3*S,aL=-52*L,cape=16*L+9*S*L,ph=w,v='pouvoir' if i>=2 else 'calme',L=L,z=z)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(x=g(0,-22,-17,-6,0),pen=g(0,-13,-7,-2,0),ty=g(0,7,8,3,0),tete=g(0,-10,9,3,0),bP=g(0,-14,-8,-3,0),aP=g(0,10,6,2,0),bL=g(0,-26,-16,-5,0),aL=g(0,-40,-28,-8,0),cape=g(0,28,10,-5,0),cP=g(0,4,2,0,0),cL=g(0,5,3,0,0),ph=w,v='douleur' if 1<=i<=8 else 'calme')
ORB,ORC,OR=(255,252,228),(255,220,110),(236,150,40)
def eclair(im,x0,y0,x1,y1,g,l=2,n=6,amp=9):
    r=np.random.RandomState(g);L=[(x0+(x1-x0)*k/n+(r.rand()-.5)*amp*(0<k<n),y0+(y1-y0)*k/n) for k in range(n+1)];q=np.zeros((C,C),np.uint8);cv2.polylines(q,[np.array(L,np.int32)],False,1,1);d=nd.distance_transform_edt(q==0)
    for w,c in((l+1.2,OR),(l,ORC),(l*.5,ORB)):im[d<w]=(*c,255)
def effets(im,q,M,i,devant):
    k=q.get('L',0) if M=='pouvoir' else 0
    if k>0:
        z=q['z']
        if not devant:
            e=np.hypot((xx-PX)/(54*k+1),(yy-PY+2)/(18*k+1));a=np.arctan2((yy-PY+2)*3,xx-PX);b=(e<1)&(e>.92)|(e<.8)&(e>.75)|(e<.92)&(e>.8)&(np.cos(10*a+z)>.75);im[b]=(*ORC,255);b=e<.75;im[b,:3]=(250,190,70);im[b,3]=(70*e[b]**2).astype(int)
        elif i>=4:
            gx,gy=q['g'];eclair(im,gx+(-8,6,-3,9)[i%4],0,gx,gy,i*7+1,2,4,10)
            if i%2==0:
                for s in(-1,1):x=PX+s*(44+(i*5)%9);eclair(im,x+s*4,PY-34,x,PY+2+(i%3),i*11+s,1.4,4,9)
            for j in range(9):h=(j*17+i*8)%60;eclat(im,PX+(-1)**j*(26+(j*13)%24),PY-6-h,(ORC,ORB,OR)[j%3])
    if M=='attaque' and i in(5,6,7) and not devant:
        cx,cy=PX+4,PY-56;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-100,-12),(-70,34),(-16,44))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<60)&(d>60-15*f);im[z]=((255,246,206,240),(255,224,130,210),(236,160,60,130))[i-5]
    if M=='attaque' and i in(6,7) and devant:
        gx,gy=q['g'];eclair(im,gx,gy+4,min(156,gx+16),PY,i,1.6,4,8)
        for j in range(7):eclat(im,gx-8+j*4,gy+14+(j*7+i*5)%16,(ORB,ORC)[j%2])
if __name__=='__main__':
    _p=pose
    def pose(M,i):
        q=_p(M,i)
        if M in('attaque','pouvoir'):m.corps(q);q['g']=m.fer
        return q
    m.planche(pose,effets,'heviosso_planche.png',couleurs=64)
