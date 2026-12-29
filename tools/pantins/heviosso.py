from pantin import *
from collections import deque
A=np.array(Image.open('heviosso_base.png').convert('RGB')).astype(float);HH,WW=A.shape[:2];T=(WW,HH)
from scipy import ndimage as nd
fond=nd.label(np.abs(A-A[5,5]).max(2)<26);fond=fond[0]==fond[0][5,5]
noir=A.max(2)<34;sat=A.max(2)-A.min(2);corps=(A.max(2)<112)&(sat<45)&~noir&~fond
gris=(A.max(2)>=100)&(sat<24)
def bouche(rgb,garde): # remplit ce qui n'est pas gardé par la couleur gardée la plus proche
    i=nd.distance_transform_edt(~garde,return_distances=False,return_indices=True);return rgb[i[0],i[1]]
peau_=bouche(A,corps&(A[:,:,2]<110))
P={};L=lambda k,pts,piv,caps=(),**o:P.__setitem__(k,Piece(peau_,(polygone(T,pts)&~fond&~nd.binary_dilation(fond,iterations=7))|np.any([capsule(T,*c) for c in caps] or [np.zeros((HH,WW),bool)],0),1,piv,**o))
N=dict(hanche=V(440,640),cou=V(432,392),epB=V(290,440),coB=V(252,568),maB=V(252,722),epF=V(556,440),coF=V(582,556),maF=V(618,716),haB=V(385,690),geB=V(352,880),piB=V(330,982),haF=V(498,690),geF=V(500,880),piF=V(506,982))
# membres : le dessin, plus une articulation ronde pour qu'aucun trou ne s'ouvre
L('brasB',[(256,392),(335,385),(345,440),(328,505),(298,575),(210,590),(205,555),(240,510),(250,440)],N['epB'],[(N['epB'],N['coB'],44,36),(N['coB'],N['coB']+.1,40,40)])
L('avantB',[(214,545),(290,545),(288,690),(300,745),(255,768),(196,745),(203,680)],N['coB'],[(N['coB'],N['coB']+V(0,100),36,30)])
L('brasF',[(530,392),(590,398),(600,470),(606,545),(610,580),(556,585),(540,500)],N['epF'],[(N['epF'],N['coF'],42,33),(N['coF'],N['coF']+.1,36,36)])
L('avantF',[(548,535),(612,535),(645,660),(660,745),(596,757),(568,690),(575,672),(545,600)],N['coF'],[(N['coF'],N['coF']+V(18,90),35,29)])
L('cuisseB',[(290,800),(420,800),(400,890),(300,890)],N['haB'],[(N['haB'],N['geB'],60,42)])
L('jambeB',[(296,870),(395,870),(372,985),(290,985),(296,930)],N['geB'],[(N['geB'],N['piB'],42,34)])
L('cuisseF',[(462,800),(555,800),(552,890),(462,890)],N['haF'],[(N['haF'],N['geF'],60,43)])
L('jambeF',[(464,870),(552,870),(548,985),(466,985)],N['geF'],[(N['geF'],N['piF'],43,34)])
L('pied',[(464,955),(552,955),(618,985),(622,1032),(464,1032)],N['piF'],[(N['piF'],N['piF']+.1,35,35)],trait=0)
L('torse',[(300,385),(560,385),(575,440),(545,520),(540,610),(345,610),(340,540),(300,470)],N['hanche'],[(V(300,436),V(548,436),52,50),(V(400,470),V(438,585),80,84),(V(505,470),V(450,585),62,80)],sigma=26)
L('cou',[(365,340),(505,340),(505,440),(365,440)],N['cou'],[(V(425,340),V(432,440),64,78)],trait=0)
# tête : telle quelle, cornes comprises ; on enlève seulement le contour noir extérieur
zt=polygone(T,[(240,130),(620,130),(620,335),(505,345),(495,385),(365,385),(365,350),(240,345)])&~fond;br=noir&nd.binary_dilation(fond|~zt,iterations=16);mt=zt&~br
xx0=np.mgrid[:HH,:WW][1];tete=A.copy();bl=(A.min(2)>200)&(np.mgrid[:HH,:WW][1]<430)&(np.mgrid[:HH,:WW][0]>230)&(np.mgrid[:HH,:WW][0]<275)&(np.mgrid[:HH,:WW][1]>395);tete[bl]=(255,190,60)
mt&=~nd.binary_dilation((A.min(2)>205)&(sat<14)&(xx0<395),iterations=9)&~((A.min(2)>90)&(sat<30)&(xx0<370));mt=nd.binary_opening(mt,iterations=4);lb,nb=nd.label(mt);mt=lb==1+np.argmax(nd.sum(mt,lb,range(1,nb+1)))
tc=corps|noir;v_=np.clip((A@V(.3,.59,.11)-48)*.9+46,20,74);tete[corps]=v_[corps][:,None]*V(1.,.95,1.08);tete[noir]=(24,20,30)
P['tete']=Piece(tete,mt,(corps|noir).astype(float),N['cou'],sigma=12,force=.8)
for k,x0,x1 in(('oeil',398,424),('pupille',412,430)):P[k]=Piece(np.full((HH,WW,3),(255,206,90.) if k=='oeil' else (18,12,24.)),polygone(T,[(x0,238),(x1,238),(x1,262),(x0,262)]),2,N['cou'],trait=0)
# collier : perles rouges, reflets changés en cauris
rg=(A[:,:,0]>150)&(A[:,:,1]<150)&(np.mgrid[:HH,:WW][0]>345)&(np.mgrid[:HH,:WW][0]<480)&(np.mgrid[:HH,:WW][1]>325)&(np.mgrid[:HH,:WW][1]<530);co=nd.binary_closing(rg,iterations=12);cl=A.copy();cl[(A[:,:,1]>75)&rg]=(244,232,206);cl=bouche(cl,rg)
P['collier']=Piece(cl,nd.binary_dilation(co,iterations=3),0,N['hanche'],sigma=8)
# bracelets : l'or du dessin, porté par l'avant-bras
for k,(x0,x1),piv in(('orB',(195,290),'coB'),('orF',(545,660),'coF')):
    z=np.zeros((HH,WW),bool);z[635:700,x0:x1]=1;o=z&(A[:,:,0]>150)&(A[:,:,0]-A[:,:,2]>15);o=nd.binary_closing(o,iterations=8);P[k]=Piece(bouche(A,o&~noir),o,0,N[piv],sigma=10)
for k,a,b,ep in(('annB','epB','coB',46),('annF','epF','coF',42)): # anneaux d'or aux bras
    d=(N[b]-N[a])/np.hypot(*(N[b]-N[a]));c=N[a]+d*66;n_=V(-d[1],d[0]);m=polygone(T,[c+n_*ep-d*11,c-n_*ep-d*11,c-n_*ep+d*11,c+n_*ep+d*11]);P[k]=Piece(np.full((HH,WW,3),(238,178,66.)),m,0,N[a],sigma=9)
# pagne : blanc plissé, bord bleu et or, ceinture du dessin
yy,xx=np.mgrid[:HH,:WW];m=polygone(T,[(352,640),(538,640),(572,806),(312,806)]);pg=np.full((HH,WW,3),(236,236,240.));pl=np.sin((xx-440)/(1+.0028*(yy-640))/7.4);pg[pl<-.45]=(176,184,208);pg[(yy>764)&(yy<790)]=(46,92,190);pg[(yy>=790)]=(236,180,64)
P['pagne']=Piece(pg,m,0,N['hanche'],sigma=20)
m=polygone(T,[(425,655),(505,655),(511,862),(424,862)]);pn=np.full((HH,WW,3),(46,92,190.));pn[(xx<440)|(xx>493)]=(236,180,64);pn[yy>838]=(236,180,64);P['pan']=Piece(pn,m,0,V(465,650),sigma=16)
z=np.zeros((HH,WW),bool);z[590:662,345:540]=1;ce=z&~fond&~corps&~noir;ce=nd.binary_closing(ce,iterations=6);P['ceinture']=Piece(bouche(A,ce&~noir),ce,0,N['hanche'],sigma=9)
# grand drap bleu : de l'épaule à la hanche, puis il retombe derrière lui
m=polygone(T,[(508,372),(590,392),(585,440),(470,560),(400,630),(345,630),(345,590),(430,500)]);dr=np.full((HH,WW,3),(46,92,190.));u=(xx-345)*.62+(yy-600)*.78;dr[np.sin((xx*.72+yy*.7)/11)<-.35]=(28,58,140);s=nd.distance_transform_edt(m);dr[(s<9)]=(236,180,64);P['drape']=Piece(dr,m,0,N['hanche'],sigma=14)
m=polygone(T,[(300,385),(570,385),(560,700),(500,985),(160,985),(210,700)]);cp=np.full((HH,WW,3),(38,76,166.));w=(xx-430)/(1+.0009*(yy-385));cp[np.sin(w/15)<-.2]=(24,48,120);cp[yy>958]=(236,180,64);P['cape']=Piece(cp,m,0,V(430,400),sigma=30)
# hache à deux lames, symbole de Heviosso
h=Image.new('RGB',(400,700));d=ImageDraw.Draw(h);k=Image.new('L',(400,700));e=ImageDraw.Draw(k)
def f(pts,c):d.polygon(pts,fill=c);e.polygon(pts,fill=255)
f([(190,60),(210,60),(210,680),(190,680)],(116,70,44));f([(202,60),(210,60),(210,680),(202,680)],(82,46,32))
for s in(1,-1):
    X=lambda x:200+s*x
    f([(X(10),128),(X(40),116),(X(78),74),(X(104),44)]+[(X(104+38*np.cos(t)),150+108*np.sin(t)) for t in np.linspace(-1.35,1.35,20)]+[(X(104),256),(X(78),226),(X(40),184),(X(10),172)],(176,188,206))
    f([(X(10),130),(X(42),120),(X(80),82),(X(96),64)]+[(X(92+26*np.cos(t)),150+92*np.sin(t)) for t in np.linspace(-1.3,1.3,20)]+[(X(96),236),(X(80),218),(X(42),180),(X(10),170)],(78,92,114))
f([(178,112),(222,112),(222,188),(178,188)],(236,180,64));f([(184,30),(216,30),(216,66),(184,66)],(236,180,64));f([(184,216),(216,216),(216,236),(184,236)],(236,180,64));f([(184,655),(216,655),(216,690),(184,690)],(236,180,64))
P['hache']=Piece(np.array(h),np.array(k)>0,0,V(200,415),sigma=9)
GAM=[hx('171019 2d2431 453947 63545f 877680 b7a7a8'),hx('4a2a14 8a5420 c08a34 ecb440 fbdc7c fff6cc'),hx('101a44 1c3a8c 2e5cbe 5a8ce0 a4c4f4'),hx('50587c 8a94b4 b0b8d0 dcdee8 f6f4f0 ffffff'),hx('4a0c18 8a1a22 c8282c ea5a48 f8a488'),hx('1e222e 3c4456 56627a 96a2b4 ccd6e0 f4f8fc'),hx('2e1a18 522e20 74462c 9a6a40'),hx('8a7a62 c8b898 f4e8ce fffaf0'),hx('ffb93c ffce5a')]
PEAU=(np.median(peau_[corps]@V(.3,.59,.11)),22.)
O=lambda a,b:np.hypot(*(N[b]-N[a]))
REPOS=dict(x=0.,y=0.,buste=0.,tete=0.,bF=-28.,aF=-98.,hache=14.,bB=6.,aB=-6.,pB=300.,pF=520.,hB=0.,hF=0.,iB=0.,iF=0.,cape=0.,drap=0.,souffle=0.)
def calques(p):
    ha=N['hanche']+V(p['x'],p['y']);rel=lambda k,o,pos,a:pos+R(a)@(N[k]-N[o]);b=p['buste'];su=V(0,-p['souffle'])
    cou=rel('cou','hanche',ha,b)+su;eB=rel('epB','hanche',ha,b)+su;eF=rel('epF','hanche',ha,b)+su
    a0=lambda i,j:angle(N[j]-N[i])
    def bras(e,u,v,c,m):k=e+R(u)@V(0,O(*c));h=k+R(v)@V(0,O(*m));return k,h,u-a0(*c),v-a0(*m)
    cB,mB,uB,vB=bras(eB,b+p['bB']+a0('epB','coB'),b+p['aB'],('epB','coB'),('coB','maB'));cF,mF,uF,vF=bras(eF,b+p['bF'],b+p['aF'],('epF','coF'),('coF','maF'))
    def jambe(h,g,pi,x,dy,inc):
        H=rel(h,'hanche',ha,0);t=V(x,N[pi][1]-dy);k=ik(H,t,O(h,g),O(g,pi),-1);d=t-k;e=k+R(angle(d))@V(0,O(g,pi));return H,k,angle(k-H)-a0(h,g),angle(d)-a0(g,pi),e,inc
    HB,KB,q1,q2,EB,iB=jambe('haB','geB','piB',p['pB'],p['hB'],p['iB']);HF,KF,q3,q4,EF,iF=jambe('haF','geF','piF',p['pF'],p['hF'],p['iF'])
    ec=max(0,(KF[0]-KB[0]-150))/150.;cx=((KF[0]+KB[0])/2-426-p['x'])*.55
    def jupe(x,y):h=np.clip((y-640)/200,0,1.3);return 440+(x-440-cx*h)/(1+.55*ec*h),y
    def pan(x,y):h=np.clip((y-650)/250,0,1.2);return x-(cx*.9+p['drap']*26)*h*h**.3,y
    def cape(x,y):h=np.clip((y-400)/580,0,1.2);return x+(p['cape']*150*h*h+10*np.sin(y/70+p['drap']*2)*h),y
    W=lambda k,pos,a,d=None:(P[k],pos,a,d)
    dv=[W('hache',mF,p['hache']),W('brasF',eF,uF),W('annF',eF,uF),W('avantF',cF,vF),W('orF',cF,vF)]
    return [W('cape',cou+R(b)@V(-2,8),b*.5,cape),W('cuisseF',HF,q3),W('pied',EF,iF),W('jambeF',KF,q4),W('cuisseB',HB,q1),W('pied',EB,iB),W('jambeB',KB,q2),W('torse',ha+su*.5,b),W('pagne',ha,b*.2,jupe),W('pan',ha+V(25,10),0,pan),W('ceinture',ha,b*.3),W('drape',ha+su,b)]+dv+[W('cou',cou,b),W('tete',cou,b+p['tete']),W('oeil',cou,b+p['tete']),W('pupille',cou,b+p['tete']),W('collier',ha+su,b),W('brasB',eB,uB),W('annB',eB,uB),W('avantB',cB,vB),W('orB',cB,vB)]
PX=(50,98);SZ=116 # cellule plus grande : la hache levée ou abattue tient toute entière
def pose(m,t):
    f=2*np.pi*t;s,c=np.sin(f),np.cos(f);r=REPOS
    if m=='repos':return dict(r,souffle=7+7*s,bF=r['bF']-1.5*s,aF=r['aF']-2*s,hache=r['hache']+1.5*s,bB=r['bB']+1.5*s,cape=.05*np.sin(f-1),drap=.25*np.sin(f-1.4),tete=1.2*np.sin(f-.6),y=3-3*s)
    if m=='marche':
        P=dict(r,x=6.,y=-2+8*np.cos(2*f),buste=4+1.5*np.cos(2*f),tete=-2.,cape=-.22+.08*np.sin(2*f),drap=.5*c)
        for k,ph,cx in(('B',f,410),('F',f+np.pi,430)):
            a,b=np.cos(ph),np.sin(ph);P['p'+k]=cx+100*a;P['h'+k]=50*max(0,-b)+16*max(0,-a)**2;P['i'+k]=17*max(0,-a)*(.35 if b>.3 else 1)-12*max(0,a)
        P['bB']=4-26*c;P['aB']=P['bB']-22-10*max(0,-c);P['bF']=r['bF']+7*c;P['aF']=r['aF']+4*c;P['hache']=r['hache']+3*c;return P
    a=dict(r,x=-34.,y=26.,buste=-9.,tete=5.,bF=-158.,aF=-212.,hache=-62.,bB=-34.,aB=-78.,pB=275.,pF=520.,cape=.06,drap=-.2)
    a2=dict(a,x=-38.,y=30.,hache=-70.,buste=-11.)
    b=dict(r,x=34.,y=52.,buste=13.,tete=-6.,bF=-46.,aF=-66.,hache=128.,bB=48.,aB=22.,pB=250.,pF=600.,iB=26.,hB=16.,cape=-.34,drap=.8)
    b2=dict(b,x=38.,y=58.,hache=134.,cape=-.1,drap=.1)
    return cles([(0,r),(.2,a),(.32,a2),(.5,b),(.66,b2),(1,r)],t)
def lame(p): # bout de la hache, en repère monde
    for P_,pos,a,_ in calques(p):
        if P_ is P['hache']:return pos+R(a)@V(0,-375),pos+R(a)@V(0,-215)
def cadre(m,i,n=12,sz=SZ,ech=14.4,pied=PX):
    t=i/n if m in('repos','marche') else i/(n-1);im,ID=rendu(calques(pose(m,t)),sz,ech,pied,(420,1032),GAM,PEAU)
    if m=='attaque' and .36<t<.62: # la traînée suit exactement le chemin de la lame
        q=lambda v:((v[0]-420)/ech+pied[0],(v[1]-1032)/ech+pied[1]);t0=max(.33,t-.13);U=np.linspace(t0,min(t,.5),14);E=[lame(pose(m,u)) for u in U];z=Image.new('L',(sz*4,sz*4));d=ImageDraw.Draw(z)
        for j in range(13):
            k=(j+1)/13;pts=[E[j][0],E[j+1][0],E[j+1][0]*(1-k*.8)+E[j+1][1]*k*.8,E[j][0]*(1-k*.8)+E[j][1]*k*.8];d.polygon([tuple(4*w for w in q(v)) for v in pts],fill=60+int(180*k))
        z=np.array(z.resize((sz,sz),Image.BOX))
        for y,x in zip(*np.where((z>45)&(im[:,:,3]==0))):im[y,x]=(*((255,255,255) if z[y,x]>190 else (190,214,250) if z[y,x]>110 else (110,150,226)),255)
    return im
if __name__=='__main__':
    import sys;S='/tmp/claude-0/-home-user/f271d71d-ffb3-5636-ab5e-6a676164a6fb/scratchpad/';M=['repos','marche','attaque'];F={m:[Image.fromarray(cadre(m,i)) for i in range(12)] for m in M}
    W=Image.new('RGBA',(SZ*12,SZ*3));Z=Image.new('RGB',(6*348,6*348),(96,128,84))
    for j,m in enumerate(M):
        for i,q in enumerate(F[m]):W.paste(q,(i*SZ,j*SZ));q=q.resize((348,348),0);Z.paste(q,(i%6*348,(j*2+i//6)*348),q)
    W.save('heviosso_planche.png');Z.save(S+'pantin_tout.png')
    for m in M:
        for q in F[m]:
            if np.array(q)[:,[0,-1],3].any() or np.array(q)[[0,-1],:,3].any():print('touche le bord',m,F[m].index(q))
    G=[]
    for m,n in(('repos',2),('marche',3),('attaque',2)): # aperçu animé
        for _ in range(n):
            for q in F[m]:b=Image.new('RGB',(464,464),(96,128,84));q=q.resize((464,464),0);b.paste(q,(0,0),q);G.append(b)
    G[0].save(S+'heviosso_pantin.gif',save_all=True,append_images=G[1:],duration=85,loop=0)
