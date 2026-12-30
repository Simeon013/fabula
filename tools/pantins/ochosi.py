"""Ochosi, orisha de la chasse : découpage et gestes. Le corps sans le bras avant est redessiné par l'outil (ochosi_sans.png),
l'arc aussi (ochosi_arc.png, d'après un arc du musée national de Sierra Leone). La corde et la flèche suivent la main. Écrit ochosi_planche.png."""
import copy
from marionnette import *
from scipy.interpolate import CubicSpline
Y0,X0=220,90
b0=np.array(Image.open(f'{D}/atelier/ochosi_dieu.png').convert('RGB'));g0=np.array(Image.open(f'{D}/atelier/ochosi_sans_guide.png').convert('RGB'));sans=f'{D}/atelier/ochosi_sans.png'
if os.path.exists(sans):
    # l'outil avait changé le cadrage : recalé sur l'original
    n=cv2.warpAffine(np.array(Image.open(sans).convert('RGB')),np.float32([[.88235533,.00578752,17.413],[-.01743973,.8012457,68.974]]),(384,384),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);n=np.array(Image.fromarray(n).resize((260,260),Image.LANCZOS));f=np.ones((260,260,1),np.float32);f[:12]=np.linspace(0,1,12)[:,None,None];f[-14:]=np.minimum(f[-14:],np.linspace(1,0,14)[:,None,None]);g0[Y0:Y0+260,X0:X0+260]=n*f+g0[Y0:Y0+260,X0:X0+260]*(1-f)
Image.fromarray(g0).save(f'{D}/ochosi_corps.png')
J=dict(EP=(206,214),CP=(172,318),MP=(180,430),EL=(292,214),CL=(312,318),ML=(347,392),cou=(262,158),taille=(262,335),pP=(262,440),pL=(300,440))
A=((0,0),620,41,(262,680),J,(350,190),900)
m=Marionnette('atelier/ochosi_dieu.png',*A);m2=Marionnette('ochosi_corps.png',*A);P=m.poly;p=m.p;Y_,X_=np.mgrid[0:m.H,0:m.W]
PEAU,OMBRE,CORDE,BOIS=(94,42,36),(56,24,26),(236,224,192),(124,76,42)
def eclaire(a):
    r,v,b=a[...,0],a[...,1],a[...,2];z=(r>38)&(r>v*1.35)&(r<150)&(v<76)&(np.abs(v-b)<26);o=a.copy()
    for c in range(3):o[...,c]=np.where(z,a[...,c]*(1.16,1.2,1.1)[c],a[...,c])
    return o
m.src=eclaire(m.src);m2.src=eclaire(m2.src);S0=m.src
tete=P((160,15),(235,15),(305,40),(314,158),(280,158),(276,170),(240,170),(222,152),(212,160),(196,152),(196,100),(160,50));p['tete']=m.morceau(tete)
p['tete'][((X_-294)/6)**2+((Y_-101)/4.6)**2<1]=(240,234,224,1);p['tete'][((X_-297.5)/3)**2+((Y_-101)/4.6)**2<1]=(16,10,12,1)
p['brasP']=m.sous(m.morceau(P((150,246),(220,250),(208,284),(192,304),(194,334),(146,334),(146,300),(156,262))),m.os((206,220),(173,312),42,PEAU,OMBRE))
p['avP']=m.sous(m.morceau(P((144,316),(194,320),(196,400),(207,412),(206,452),(194,457),(172,456),(150,442),(152,414),(148,360))),m.os((172,320),(172,345),34,PEAU,OMBRE))
avL=P((302,322),(322,316),(352,366),(374,378),(374,402),(360,421),(332,419),(320,396),(308,372),(298,345));S1=S0.copy();z=avL&(S0.min(2)>105)&(np.ptp(S0,2)<30);S1[z]=PEAU
p['avL']=m.sous(m.morceau(avL,S1),m.os((312,320),(326,350),26,PEAU,OMBRE));p['brasL']=m.os((294,218),(312,318),34,PEAU,OMBRE)
p['buste']=m2.morceau(P((106,112),(200,112),(206,176),(240,152),(300,150),(314,200),(312,346),(214,346),(180,250),(140,240),(150,206))&~P((222,60),(320,60),(320,158),(282,158),(276,168),(240,168),(222,152)))
m.peint(p['buste'],P((236,150),(278,150),(280,200),(240,190)),OMBRE)
p['robe']=m2.morceau(P((212,304),(306,336),(318,385),(323,420),(331,460),(342,500),(342,530),(312,534),(300,546),(222,546),(186,524),(166,512),(180,470),(182,400)))
p['cape']=m2.morceau(P((142,228),(176,206),(180,184),(200,172),(238,172),(258,196),(256,216),(224,254),(214,262),(196,256),(150,250)))
def jambe(mo,pi,H,G,A_,l,c):return m.os(H,(int(G[0]*.8+H[0]*.2),int(G[1]*.8+H[1]*.2)),l-8,c),m.sous(m.morceau(mo),m.os(G,A_,l//2,c)),m.morceau(pi),H,G,A_
JP=jambe(P((174,512),(236,536),(226,552),(168,612),(162,640),(130,640),(104,612),(112,598),(150,578),(165,545)),P((98,598),(135,594),(168,604),(162,642),(194,656),(194,686),(140,686),(98,625)),(262,440),(208,535),(140,615),48,PEAU)
JL=jambe(P((274,520),(330,520),(332,600),(344,640),(318,656),(300,650),(302,600),(274,562)),P((298,632),(342,632),(414,648),(414,686),(296,686)),(300,440),(305,550),(322,645),48,PEAU)
JA=tuple(o*np.array((.84,.84,.84,1),np.float32) for o in JL[:3])+JL[3:]
def plie(J,H,A,an):
    """la jambe va de la hanche H à la cheville A, le genou vers l'avant"""
    cu,mo,pi,H0,G0,A0=J;l1=math.dist(H0,G0);l2=math.dist(G0,A0);dx,dy=A[0]-H[0],A[1]-H[1];d=min(math.hypot(dx,dy),l1+l2-.5);t=math.atan2(dy,dx);k=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))
    G=(H[0]+l1*math.cos(t-k),H[1]+l1*math.sin(t-k));A=(H[0]+d*math.cos(t),H[1]+d*math.sin(t));o=np.zeros((m.H,m.W,4),np.float32)
    ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    for q,M in((cu,R(ang(H,G)-ang(H0,G0),H0,H[0]-H0[0],H[1]-H0[1])),(pi,R(an,A0,A[0]-A0[0],A[1]-A0[1])),(mo,R(ang(G,A)-ang(G0,A0),G0,G[0]-G0[0],G[1]-G0[1]))):
        w=cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR);o=w+o*(1-w[...,3:])
    return o
p['piedP']=plie(JP,JP[3],JP[5],0);p['piedL']=plie(JL,JL[3],JL[5],0)
PAS=np.array([(0,72,-3,-14),(1,50,0,-3),(3,8,0,0),(5,-34,-3,5),(6,-56,-15,18),(7,-66,-34,30),(9,-20,-44,22),(11,54,-16,-8),(12,72,-3,-14)],float);SPL=CubicSpline(PAS[:,0],PAS[:,1:],bc_type='periodic')
def debout(e):
    """jambes de repos (e=0 : pieds rapprochés, à plat) qui s'écartent jusqu'au pas du dessin (e=1)"""
    return dict(piedP=plie(JL,(268-6*e,444),(238-98*e,643-24*e),30*e),piedL=plie(JA,(288+12*e,444),(292+30*e,645),0))
def marche(i,amp=1.12):
    """vrai pas humain ; rend les jambes et la descente du bassin"""
    l=[(math.dist(J[3],J[4]),math.dist(J[4],J[5])) for J in(JL,JA)];d,*Q=foulee(i,sum(q[0] for q in l)/2,sum(q[1] for q in l)/2,amp);o=[]
    for J,cx,(g,a,an),(l1,l2) in zip((JL,JA),(276,284),Q,l):y=645-(l1+l2)+d;o.append(plie(J,(cx,y),(cx+a[0],y+a[1]),an))
    return dict(piedP=o[0],piedL=o[1]),d
VX,VY,VN=165,10,160;m.VIS={k:p['tete'] for k in('calme','douleur','pouvoir','effort')}
def propre(a):l,_=nd.label((a.min(2)>135)&(np.ptp(a,2)<40));b=set(np.unique(np.concatenate([l[0],l[:,-1],l[:,0]])))-{0};o=a.copy();o[np.isin(l,list(b))]=(18,12,20);return o
for v_ in('douleur','pouvoir','effort'):
    f_=f'{D}/atelier/ochosi_{v_}.png'
    if os.path.exists(f_):
        b_=S0.copy();b_[VY:VY+VN,VX:VX+VN]=propre(eclaire(np.array(Image.open(f_).convert('RGB').resize((VN,VN),Image.LANCZOS)).astype(np.float32)));garde=(Y_<np.interp(X_,(200,298,304),(110,76,74)))|((X_<228)&(Y_>85));b_[garde]=S0[garde] # bonnet, plumes et nattes d'origine ; seul le visage change
        fl_=(X_>304)&(Y_>120)&(Y_<133)&(b_[...,0]>120)&(b_[...,2]<110)&(v_=='effort');b_[fl_]=(18,12,20)
        if v_=='pouvoir': # moustache inventée effacée, œil qui brille encore en petit
            Q=np.zeros(b_.shape[:2],np.uint8);cv2.fillPoly(Q,[np.array([[165+(x-900)/2.781,10+y/2.781] for x,y in((1226,372),(1224,338),(1250,308),(1296,304),(1298,319),(1264,328),(1246,344),(1241,372))]).round().astype(np.int32)],1);q_=cv2.dilate((Q*(b_.max(2)<95)).astype(np.uint8),np.ones((3,3)));b_=cv2.inpaint(b_.clip(0,255).astype(np.uint8),q_*Q,4,cv2.INPAINT_TELEA).astype(np.float32)
            for a1,a2,c_ in((8,5,(40,190,60)),(6,3.6,(120,255,110)),(3.6,2,(240,255,215))):b_[((X_-283)/a1)**2+((Y_-103)/a2)**2<1]=c_
        m.VIS[v_]=m.morceau(tete,b_)
# l'arc : le bois se courbe quand la corde est tirée, la poignée reste dans la main
a_=np.array(Image.open(f"{D}/atelier/ochosi_arc{'' if os.path.exists(f'{D}/atelier/ochosi_arc.png') else '_ref'}.png").convert('RGB')).astype(np.float32);d_=np.abs(a_-np.median(a_[:4].reshape(-1,3),0)).max(2)
l_,n_=nd.label(nd.binary_opening(d_>40,np.ones((5,5))));t_=nd.sum(np.ones_like(l_),l_,range(n_+1)) if n_ else [0];b_=l_==(1+int(np.argmax(t_[1:])));k_=int(b_[240:272].any(0).nonzero()[0].mean());E_=.86;PE=1.35
def arc(t):
    u=(Y_-J['ML'][1])/E_+256;q=np.clip((u-256)/236,-1.1,1.1);fl=30*t*np.abs(q)**2;x=((X_-J['ML'][0]+fl)/(E_*PE)+k_).astype(np.float32);u=(256+(u-256)*(1+.05*t)).astype(np.float32)
    al=cv2.remap(b_.astype(np.float32),x,u,cv2.INTER_LINEAR);c=cv2.remap(np.where(b_[...,None],a_,0).astype(np.float32),x,u,cv2.INTER_LINEAR);return np.dstack([c,al])
a_=np.where((a_.max(2)>60)[...,None],a_*(1.3,1.5,1.35),a_).clip(0,235) # bois un peu plus clair, lisible en petit
ARC=[arc(t/6) for t in range(7)];ys=np.nonzero(b_)[0].min()+16,np.nonzero(b_)[0].max()-16;xs=[b_[y].nonzero()[0].mean() for y in ys]
def reperes(q):
    """bouts de l'arc, main qui tire et poignée, dans la case"""
    p={**POSE,**q};G=m.B@R(0,(0,0),p['x'],p['y']);U=G@R(p['pen'],J['taille'],0,p['ty']);al=U@R(p['bL'],J['EL'])@R(p['aL'],J['CL']);ap=U@R(p['bP'],J['EP'])@R(p['aP'],J['CP']);L=al@R(p['wL'],J['ML']);t=p.get('tir',0)
    f=lambda M,x,y:(M@np.array([x,y,1]))[:2]/K;T=[f(L,(x-k_)*E_*PE+J['ML'][0]-30*t*(abs(y-256)/236)**2,(y-256)/(1+.05*t)*E_+J['ML'][1]) for x,y in zip(xs,ys)];return T,f(ap,J['MP'][0],J['MP'][1]),f(L,*J['ML'])
base=m.corps
def corps(q):
    n=copy.copy(m);n.p={**m.p,'armeL':ARC[int(round(6*max(0,min(1,q.get('tir',0)))))]}
    c=Marionnette.corps(n,q)
    if q.get('tir',0)>.3: # la main qui tire passe devant la peau de léopard
        t={**POSE,**q};M=m.B@R(0,(0,0),t['x'],t['y'])@R(t['pen'],J['taille'],0,t['ty'])@R(t['bP'],J['EP'])@R(t['aP'],J['CP']);w=cv2.warpAffine(p['avP'],M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
    return c
m.corps=corps
def ligne(im,a,b,c,e=1):
    n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))*2)+1
    for i in range(n+1):
        x,y=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n;x,y=int(x),int(y)
        if 0<=x<C-e and 0<=y<C-e:im[y:y+e,x:x+e]=(*c,255)
def fleche(im,n,d):
    d=np.array(d)/max(1e-6,math.hypot(*d));b=np.array(n)+d*46;o=np.array((-d[1],d[0]))
    ligne(im,n+d*3-(1,1),b-(1,1),CONTOUR,3);ligne(im,n,b,(176,120,70),1)
    for k in range(8):ligne(im,b+d*k-o*(4-k*.5),b+d*k+o*(4-k*.5),CONTOUR if k<1 else (206,212,216),1)
    for k in(1,3,5):ligne(im,n+d*k,n+d*(k-2)-o*2,(232,214,180));ligne(im,n+d*k,n+d*(k-2)+o*2,(178,140,96))
droit=lambda q,W=0:(q.__setitem__('wL',W-q.get('pen',0)-q['bL']-q['aL']),q)[1] # W : angle de l'arc par rapport au sol
LACHE=False
def pose(M,i):
    w=2*math.pi*i/12;s,co=math.sin(w),math.cos(w)
    if M=='repos':return droit(dict(ty=3*s,bP=1.5*s,aP=-3-2*s,bL=-14-1.5*s,aL=-8+1.5*s,ond=2.5*s,ph=w,tete=1.6*math.sin(w+.7),pieces=debout(0)),4)
    if M=='marche':J_,d_=marche(i);return droit(dict(y=d_,pen=4,ond=-4+7*co,ph=w*2,bP=22*co,aP=-14+8*co,bL=-20+7*co,aL=-14+4*co,pieces=J_,tete=-2+1.5*s),10+4*co)
    g=lambda *L:cl(list(zip((0,2,4,5,6,8,11),L)),i)
    if M=='attaque': # il lève l'arc, tire la corde jusqu'à la poitrine, lâche
        return droit(dict(pieces=debout(g(0,.8,1,1,1,.7,0)),pen=g(0,-2,-4,-4,3,2,0),x=g(0,-5,-12,-12,-4,-2,0),bL=g(-14,-74,-86,-86,-84,-60,-14),aL=g(-8,14,20,20,18,6,-8),bP=g(0,-50,64,68,84,40,0),aP=g(-3,-34,-160,-164,-120,-70,-3),tir=g(0,.1,1,1,0,0,0),tete=g(0,0,1,1,-3,-2,0),ond=g(0,5,9,9,-10,-6,0),ph=w,v='effort' if 1<=i<=7 else 'calme',fl=2<=i<=5,pL=(g(0,2,3,3,2,1,0),0,0),pP=(g(0,-3,-8,-8,-6,-3,0),0,0)),g(4,0,0,0,-10,-6,4))
    if M=='pouvoir' and LACHE: # flèche partie : la corde est revenue, la main reste ouverte en arrière
        z=2*math.pi*(i-4)/8;s=math.sin(z);return droit(dict(pieces=debout(.9),y=-5-2*s,pen=-3,bL=-92+2*s,aL=18-s,bP=84-3*s,aP=-120+3*s,tir=0,tete=-1+s,ond=9*s,ph=z,v='pouvoir',pL=(4,0,0),pP=(-10,0,0)),-14)
    if M=='pouvoir': # l'arc bandé vers le ciel de la forêt ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;s=math.sin(z)
        return droit(dict(pieces=debout(.9*L),y=-6*L-2*s*L,pen=-6*L,bL=-14-80*L+2*s,aL=-8+26*L-s,bP=70*L-2*s,aP=-3-164*L+2*s,tir=L,tete=-2*L+s,ond=(7+9*s)*L,ph=z,v='pouvoir' if i>=2 else 'calme',L=L,fl=i>=2,pL=(4*L,0,0),pP=(-10*L,0,0)),4-14*L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return droit(dict(pieces=debout(g(0,.6,.5,.2,0)),pen=g(0,-13,-7,-1,0),x=g(0,-23,-18,-7,0),ty=g(0,8,8,3,0),tete=g(0,-9,8,4,0),bP=g(0,30,20,7,0),aP=g(-3,-46,-32,-10,-3),bL=g(-14,-44,-34,-20,-14),aL=g(-8,-24,-18,-10,-8),ond=g(0,15,7,-5,0),ph=w,v='douleur' if 1<=i<=8 else 'calme',pP=(g(0,3,2,0,0),0,0)),g(4,-14,-8,2,4))
def effets(im,q,M,i,devant):
    T,h,g=reperes(q);t=q.get('tir',0)
    n=np.array(h) if t>.15 else (T[0]+T[1])/2
    if not devant:ligne(im,T[0],n,CORDE) # le haut de la corde passe derrière le visage
    if devant==(1 if t>.15 else 0):ligne(im,n,T[1],CORDE)
    if devant and q.get('fl') and t>.6:fleche(im,n,g-n)
def planche(sortie='ochosi_planche.png'): # sixième rangée : après le tir
    global LACHE
    LACHE=False;m.planche(pose,effets,sortie,64);a=Image.open(f'{D}/{sortie}');a.load();LACHE=True;m.planche(pose,effets,sortie,64);b=Image.open(f'{D}/{sortie}').crop((0,3*C,12*C,4*C));LACHE=False;q=Image.new('RGBA',(12*C,6*C));q.paste(a,(0,0));q.paste(b,(0,5*C));q.save(f'{D}/{sortie}',optimize=True)
if __name__=='__main__':planche()
