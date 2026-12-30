"""Heviosso, dieu du tonnerre : tête de bélier sur un corps puissant, cape, grande hache double. Écrit heviosso_planche.png."""
from marionnette import *
HA,WA=704,576;PEAU,OMB=(70,65,69),(46,42,48);BLEU=(12,12,104);Y,X=np.mgrid[0:HA,0:WA].astype(np.float32)
def poly(*p):m=np.zeros((HA,WA),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
class Belier(Marionnette):
    def __init__(s,h=47):
        super().__init__('heviosso_base2.png',(0,0),648,h,(286,668),dict(EP=(230,246),CP=(214,308),EL=(360,238),CL=(412,246),ML=(508,236),cou=(300,190),taille=(300,350),HP=(264,430),GP=(236,532),HL=(344,430),GL=(372,520),mach=(334,148)),(360,170),sol=628)
        P,f=s.p,s.morceau
        hache=poly((472,24),(570,24),(570,150),(531,150),(526,212),(518,300),(515,350),(486,350),(488,326),(498,256),(504,206),(504,150),(472,146));poing=poly((478,214),(498,204),(518,208),(536,210),(537,250),(527,264),(500,264),(478,258))
        aL=poing|poly((404,212),(430,213),(462,218),(482,216),(482,264),(462,268),(430,282),(406,278));bL=poly((358,203),(386,204),(410,214),(412,280),(380,272),(362,266))
        aP=poly((186,288),(214,288),(240,302),(246,330),(244,352),(250,372),(264,398),(267,428),(258,442),(238,444),(212,440),(206,410),(204,388),(200,372),(202,356),(186,326));bP=poly((188,250),(196,236),(218,226),(264,240),(269,262),(258,288),(238,302),(230,312),(186,308))
        mante=poly((186,264),(188,236),(194,200),(218,163),(232,156),(260,156),(260,148),(274,150),(286,170),(302,178),(318,192),(332,200),(330,168),(342,172),(362,178),(378,206),(358,212),(354,224),(348,233),(334,229),(322,218),(304,212),(296,204),(258,208),(222,222),(204,236),(196,244))
        tete=poly((224,28),(362,28),(374,100),(398,125),(394,164),(362,166),(336,160),(334,206),(300,196),(284,176),(268,150),(274,133),(224,133))&~mante
        jupe=poly((242,320),(320,336),(358,332),(362,372),(378,406),(392,440),(392,452),(357,464),(355,536),(332,546),(303,546),(306,481),(250,479),(220,468),(222,440),(242,352))
        buste=poly((205,232),(240,206),(300,198),(356,203),(374,206),(380,240),(368,266),(362,285),(356,310),(356,338),(244,330),(238,300),(262,262))
        jP=poly((226,468),(300,474),(294,510),(262,545),(242,577),(208,614),(214,640),(234,652),(254,668),(252,683),(178,684),(148,656),(148,630),(172,595),(178,535),(200,508),(226,496));jL=poly((354,460),(388,449),(404,484),(396,520),(396,595),(404,614),(442,630),(470,645),(466,664),(348,662),(346,640),(352,600),(322,560),(324,540),(354,538))
        P['hache']=s.sous(f(hache&~poing),s.os((516,206),(507,262),13,(112,54,26)));P['hache']=s.epaissit(P['hache'],Y>150,3)
        P['aL'],P['aP']=f(aL),f(aP);u=P['aP'];z=(u[...,:3].min(2)>120)&(Y>380)&(u[...,3]>.5);u[nd.binary_dilation(z,iterations=1)&(Y>380)]=0;P['bL']=s.sous(f(bL&~mante&~buste|bL&(X>376)),s.os((358,238),(408,246),52,PEAU));P['bP']=s.sous(f(bP&~mante),s.os((230,246),(214,304),46,PEAU,OMB))
        P['mante']=f(mante);P['buste']=f(buste&~mante&~bP&~aP);s.peint(P['buste'],poly((208,226),(240,206),(300,190),(350,200),(366,210),(366,262),(352,320),(352,338),(248,330),(240,300),(214,290)),PEAU)
        P['jupe']=f(jupe&~aP);s.peint(P['jupe'],poly((244,356),(270,362),(270,470),(224,466),(226,440)),(226,222,238))
        for k,j_,H_,G_ in(('P',jP,'HP','GP'),('L',jL,'HL','GL')):
            u=j_&~nd.binary_dilation(jupe,iterations=2)&~(np.ptp(s.src,2)>45);P['cu'+k]=s.sous(f(u&(Y<548)),s.os(s.J[H_],s.J[G_],60,PEAU,OMB));P['ti'+k]=s.sous(f(u&(Y>=522)),s.os(s.J[G_],(s.J[G_][0],s.J[G_][1]+6),46,PEAU))
        tour=poly((196,200),(250,212),(262,330),(300,340),(306,522),(290,526),(272,542),(240,540),(212,534),(187,532),(165,525),(140,534),(122,534),(104,522),(82,486),(72,486),(46,516),(42,462),(60,418),(100,366),(140,318),(180,258));autre=aP|bP|jupe|jP|mante|tete|buste
        c=f(tour&~nd.binary_dilation(autre,iterations=3));z=tour&(c[...,3]<.5);bas=np.interp(X[0],[180,212,240,272,290,306],[530,534,540,542,526,522]);c[z]=(*BLEU,1);o=z&(Y>bas-24)&(X>178);c[o]=(176,130,44,1);o&=(Y<bas-20)|(Y>bas-4)|(X%11<2);c[o]=(60,38,20,1);P['cape']=c
        T=f(tete);mach=poly((354,144),(372,151),(392,153),(388,168),(360,168),(334,161),(322,157))&tete;oe=((X-345)/11)**2+((Y-105)/8)**2<1
        def vis(ouv,oeil):
            o=T.copy()
            if ouv:
                b=T*mach[...,None];o[mach]=0;w=cv2.warpAffine(b,R(ouv,s.J['mach'])[:2],(WA,HA),flags=cv2.INTER_NEAREST);q=[(350,145),(388,150)]+[tuple((R(ouv,s.J['mach'])@np.array([x,y,1]))[:2]) for x,y in((384,157),(344,154))]
                g=np.zeros_like(T);z=np.zeros((HA,WA),np.uint8);cv2.fillPoly(z,[np.array(q,np.int32)],1);g[z>0]=(104,26,32,1);g[(z>0)&(Y<155)&(X>362)]=(236,226,206,1);o=s.sous(o,g);o=w+o*(1-w[...,3:])
            if oeil=='ferme':o[oe]=(*PEAU,1);z=np.zeros((HA,WA),np.uint8);cv2.polylines(z,[np.array([(334,101),(346,109),(357,106)],np.int32)],False,1,5);o[z>0]=(12,8,12,1)
            if oeil=='feu':o[((X-345)/15)**2+((Y-104)/9)**2<1]=(255,206,84,1);o[((X-346)/9)**2+((Y-104)/5)**2<1]=(255,252,226,1)
            return o
        s.VIS=dict(calme=T,effort=vis(12,None),pouvoir=vis(22,'feu'),douleur=vis(18,'ferme'))
    def vole(s,k,ph):
        """la cape ondule derrière lui, de plus en plus fort vers l'ourlet"""
        q=np.clip((Y-220)/300,0,1)*np.clip((330-X)/160,0,1)**.6;dx=k*q**1.4+7*np.sin(ph+q*3.4)*q;dy=k*.35*q+5*np.sin(ph+X/50)*q;return cv2.remap(s.p['cape'],X-dx.astype(np.float32),Y-dy.astype(np.float32),cv2.INTER_LINEAR)
    def corps(s,q):
        p={**dict(x=0,y=0,ty=0,pen=0,tete=0,bP=0,aP=0,wL=0,bL=0,aL=0,cP=0,tP=0,cL=0,tL=0,yP=0,yL=0,xP=0,xL=0,cape=0,ph=0,v='calme'),**q};J=s.J;c=np.zeros((C*K,C*K,4),np.float32);G=s.B@R(0,(0,0),p['x'],p['y']);U=G@R(p['pen'],J['taille'],0,p['ty'])
        def pose(o,M):
            nonlocal c;w=cv2.warpAffine(o,M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
        bp=U@R(p['bP'],J['EP']);ap=bp@R(p['aP'],J['CP']);bl=U@R(p['bL'],J['EL']);al=bl@R(p['aL'],J['CL']);w=al@R(p['wL'],J['ML'])
        pose(s.vole(p['cape'],p['ph']),U);pose(s.p['bL'],bl);pose(s.p['hache'],w);pose(s.p['aL'],al)
        for k in 'LP':h=G@R(p['c'+k],J['H'+k],p['x'+k],p['y'+k]);pose(s.p['ti'+k],h@R(p['t'+k],J['G'+k]));pose(s.p['cu'+k],h)
        pose(s.p['buste'],U);pose(s.ondule(s.p['jupe'],p['cape']*.4,p['ph']),G@R(p['pen']*.5,J['taille'],0,p['ty']*.6))
        pose(s.VIS[p['v']],U@R(p['tete'],J['cou']));pose(s.p['bP'],bp);pose(s.p['aP'],ap);pose(s.p['mante'],U)
        g=w@np.array([519,92,1]);s.fer=(g[0]/K,g[1]/K);return c
m=Belier()
def pose(M,i):
    w=2*math.pi*i/12;S,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(ty=4*S,bP=1.6*S,aP=-1.2*S,bL=-1.6*S,aL=1.4*S,wL=.8*S,tete=1.2*math.sin(w-.7),cape=-4+4*S,ph=w)
    if M=='marche': # un vrai pas de profil : la jambe qui avance plie le genou
        d,*Q=foulee(i,106,119,1.05,38,20,62);o=dict(y=d-18,pen=4,tete=-3,cape=-20+6*S,ph=w,bP=18*co,aP=-10-8*co,bL=3*co,aL=-3*co,wL=2*S,xP=34,xL=-34)
        for k,a0,v0,(G,A,an) in zip('PL',(-15.4,17.3),(-25,-1),Q):a=math.degrees(math.atan2(*G));v=math.degrees(math.atan2(A[0]-G[0],A[1]-G[1]));v=v*.35 if v>0 else v*.9;o['c'+k]=a0-a;o['t'+k]=(v0-v)-(a0-a)
        return o
    g=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # la hache part derrière la tête puis s'abat droit devant
        return dict(x=g(0,-20,0,30,20,0),pen=g(0,-12,0,14,9,0),ty=g(0,-4,-2,8,4,0),bL=g(0,-88,-62,16,12,0),aL=g(0,-42,-24,4,2,0),wL=g(0,66,56,72,44,0),bP=g(0,-24,-6,36,20,0),aP=g(0,-30,-20,-16,-8,0),tete=g(0,6,0,-9,-5,0),cape=g(0,20,-8,-44,-18,0),cL=g(0,3,-6,-12,-8,0),tL=g(0,2,8,8,5,0),cP=g(0,-4,0,8,5,0),ph=w,v='effort' if 2<=i<=8 else 'calme')
    if M=='pouvoir': # hache dressée vers le ciel, la foudre répond ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;S=math.sin(z)
        return dict(ty=-5*L-3*S,pen=-3*L,tete=-9*L+1.5*S,bL=-54*L-2*S,aL=-22*L,wL=74*L+3*S,bP=26*L+3*S,aP=-34*L,cape=-22*L+10*S*L,ph=w,v='pouvoir' if i>=2 else 'calme',L=L,z=z)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(x=g(0,-26,-20,-7,0),pen=g(0,-14,-8,-2,0),ty=g(0,7,8,3,0),tete=g(0,-11,10,3,0),bL=g(0,20,12,4,0),aL=g(0,-34,-22,-6,0),wL=g(0,-12,-6,-2,0),bP=g(0,-30,-18,-5,0),aP=g(0,-34,-22,-6,0),cape=g(0,30,8,-6,0),cP=g(0,-3,-2,0,0),cL=g(0,-7,-4,0,0),ph=w,v='douleur' if 1<=i<=8 else 'calme')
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
            gx,gy=q['g'];eclair(im,gx+(-8,6,-3,9)[i%4],0,gx,gy-9,i*7+1,2,4,10)
            if i%2==0:
                for s in(-1,1):x=PX+s*(44+(i*5)%9);eclair(im,x+s*4,PY-34,x,PY+2+(i%3),i*11+s,1.4,4,9)
            for j in range(9):h=(j*17+i*8)%60;eclat(im,PX+(-1)**j*(26+(j*13)%24),PY-6-h,(ORC,ORB,OR)[j%3])
    if M=='attaque' and i in(5,6,7) and not devant:
        cx,cy=PX+6+(i-5)*5,PY-50+(i-5)*5;d=np.hypot(xx-cx,yy-cy);a=np.degrees(np.arctan2(yy-cy,xx-cx));lo,hi=((-100,-12),(-70,34),(-16,44))[i-5];f=np.clip((a-lo)/(hi-lo),0,1);z=(a>lo)&(a<hi)&(d<60)&(d>60-15*f);im[z]=((255,246,206,240),(255,224,130,210),(236,160,60,130))[i-5]
    if M=='attaque' and i in(6,7) and devant:
        gx,gy=q['g'];eclair(im,gx,gy+4,min(154,gx+3),PY,i,1.6,4,8)
        for j in range(7):eclat(im,gx-8+j*4,gy+14+(j*7+i*5)%16,(ORB,ORC)[j%2])
if __name__=='__main__':
    _p=pose
    def pose(M,i):
        q=_p(M,i)
        if M in('attaque','pouvoir'):m.corps(q);q['g']=m.fer
        return q
    m.planche(pose,effets,'heviosso_planche.png',couleurs=64)
