"""Mami Wata : posée sur une nappe d'eau, la nageoire derrière elle ; cheveux qui flottent, queue en treize vertèbres. Écrit mamiwata_planche.png."""
from marionnette import *
HA,WA=768,660;NV=13;PEAU,PEAU2=(146,80,44),(106,54,30);CHEV=(16,13,30)
ECH=[(300,352),(309,400),(322,450),(327,500),(320,550),(296,596),(255,624),(205,628),(160,610),(125,598),(80,592),(0,588)]
Y,X=np.mgrid[0:HA,0:WA].astype(np.float32)
def poly(*p):m=np.zeros((HA,WA),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
class Sirene(Marionnette):
    def __init__(s,h=43.5):
        lit=lambda f:np.array(Image.open(D+'/'+f)).astype(np.float32);a,q=lit('mamiwata_haut.png'),lit('mamiwata_queue.png');s.H,s.W,s.o=HA,WA,(0,0)
        for o in(a,q):o[...,3]=o[...,3]>127;o[...,:3]*=o[...,3:]
        E=h*2*K/658;s.B=np.array([[E,0,PX*K-E*272],[0,E,PY*K-E*676],[0,0,1]]);f=lambda m,o=a:o*m[...,None].astype(np.float32);P=s.p={}
        tete=poly((222,112),(222,18),(362,18),(356,96),(344,112),(342,150),(334,180),(312,182),(308,196),(268,194),(262,178),(262,140),(246,120))
        bP=poly((230,196),(262,200),(264,236),(240,238),(224,258),(202,274),(184,288),(150,286),(148,274),(196,220));aP=poly((148,272),(184,266),(204,290),(224,318),(242,334),(262,328),(282,330),(296,350),(294,362),(286,376),(254,372),(204,356),(160,312))
        bL=poly((344,194),(364,208),(380,246),(396,258),(406,290),(400,308),(372,296),(358,272),(368,238),(348,216));aL=poly((382,262),(402,254),(416,236),(418,222),(426,195),(444,182),(442,164),(422,128),(432,62),(480,54),(512,90),(508,150),(474,172),(470,200),(470,228),(456,252),(438,254),(428,272),(402,312),(382,302),(378,282))
        bu=poly((262,176),(314,176),(346,194),(366,212),(374,250),(370,274),(352,282),(350,330),(360,340),(358,364),(334,380),(300,374),(282,378),(256,372),(262,330),(278,306),(262,286),(246,266),(262,244),(240,216),(234,198))
        P['tete'],P['brasP'],P['avP'],P['brasL'],P['avL']=f(tete),f(bP),f(aP),f(bL),f(aL);P['buste']=f(bu&~aP);m=bu&(P['buste'][...,3]<.5);z=m&poly((256,320),(300,320),(300,366),(256,372));P['buste'][z]=(*PEAU2,1);z=m&poly((264,170),(312,170),(312,200),(264,200));P['buste'][z]=(*PEAU2,1)
        gl=((X-467)/27)**2+((Y-118)/43)**2<1;g=P['avL'];z=gl&(g[...,3]<.5);g[z]=np.dstack([170+(Y-80)*.5,214-(X-467)*.4,236+0*X,1+0*X])[z];s.verre=gl
        ch=f(~tete&~aL&~(aP&(a.max(2)>70))&~(bP&(a.max(2)>62))&~(bu)&~(bL&(a.max(2)>62)));cx=(ch[...,:3].max(2)>84)&(ch[...,3]>.5)&(ch[...,0]>ch[...,2]);ch[cx]=(*CHEV,1)
        z=poly((262,112),(340,112),(372,190),(400,226),(424,262),(404,330),(372,344),(236,352),(186,330),(150,300),(150,270),(200,210),(232,190))&(ch[...,3]<.5);ch[z]=(*CHEV,1);P['chev']=ch
        for k,A_,B_,e in(('brasP',(245,215),(171,276),30),('brasL',(352,214),(390,282),26)):P[k]=s.sous(P[k],s.os(A_,B_,e,PEAU,PEAU2))
        s.J=dict(EP=(246,214),CP=(170,280),EL=(352,214),CL=(391,284),cou=(290,180),taille=(300,356))
        pts=np.array(ECH,float);sg=np.hypot(*np.diff(pts,axis=0).T);cu=np.r_[0,np.cumsum(sg)];U=np.zeros((HA,WA));best=np.full((HA,WA),1e9)
        for i in range(len(pts)-1):d=pts[i+1]-pts[i];t=np.clip(((X-pts[i][0])*d[0]+(Y-pts[i][1])*d[1])/(d@d),0,1);e=np.hypot(X-pts[i][0]-t*d[0],Y-pts[i][1]-t*d[1]);z=e<best;best[z]=e[z];U[z]=(cu[i]+t*sg[i])[z]
        ep=cu[-1]/NV;s.V=[];s.JV=[]
        for i in range(NV):u=i*ep;s.JV.append((np.interp(u,cu,pts[:,0]),np.interp(u,cu,pts[:,1])));s.V.append(f((U>=u-10)&(U<=u+ep+12),q))
        c=P['tete'];d,p_,ef=c.copy(),c.copy(),c.copy()
        def ov(o,cx,cy,rx,ry,c):o[((X-cx)/rx)**2+((Y-cy)/ry)**2<1]=(*c,1)
        def tr(o,L,c,w=5):m=np.zeros((HA,WA),np.uint8);cv2.polylines(m,[np.array(L,np.int32)],False,1,w);o[m>0]=(*c,1)
        for cx,w in((304,17),(335,10)):
            ov(d,cx,127,w,11,PEAU);tr(d,[(cx-w,124),(cx,131),(cx+w,125)],(20,10,14),6);tr(d,[(cx-w,112 if cx<320 else 117),(cx+w-3,117 if cx<320 else 111)],(24,12,16),5)
            ov(p_,cx,127,w-2,9,(120,236,255));ov(p_,cx,127,(w-2)*.55,6,(255,255,255));tr(ef,[(cx-w,113 if cx<320 else 119),(cx+w-2,119 if cx<320 else 113)],(24,12,16),6)
        ov(d,325,159,11,8,(60,14,20));ov(p_,325,160,12,8,(92,18,26));s.VIS=dict(calme=c,douleur=d,pouvoir=p_,effort=ef)
    def flotte(s,o,k,ph):
        """les cheveux ondulent comme sous l'eau, de plus en plus loin du visage"""
        r=np.clip(np.hypot(X-300,Y-150)-55,0,260)/200;dx=k*np.sin(ph-r*3.2)*r*1.3;dy=k*np.cos(ph-r*2.6+X/90)*r;return cv2.remap(o,(X-dx).astype(np.float32),(Y-dy).astype(np.float32),cv2.INTER_LINEAR)
    def corps(s,q):
        p={**dict(x=0,y=0,pen=0,ty=0,tete=0,bP=0,aP=0,bL=0,aL=0,q0=0,q1=0,q2=0,wa=1.,ph=0,ch=9,v='calme',cx=0),**q};J=s.J;c=np.zeros((C*K,C*K,4),np.float32);G=s.B@R(0,(0,0),p['x'],p['y']);U=G@R(p['pen'],J['taille'],0,p['ty'])
        def pose(o,M):
            nonlocal c;w=cv2.warpAffine(o,M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
        N=U@R(p['tete'],J['cou']);pose(s.flotte(s.p['chev'],p['ch'],p['ph']),U@R(p['tete']*.5+p['cx'],J['cou']))
        bl=U@R(p['bL'],J['EL']);al=bl@R(p['aL'],J['CL']);M=G;T=[]
        for i in range(NV):M=M@R((p['q0'] if i<4 else p['q1'] if i<8 else p['q2'])+p['wa']*(i/NV)**1.3*math.sin(p['ph']-i*.55),s.JV[i]);T.append(M)
        for i in range(NV-1,-1,-1):pose(s.V[i],T[i])
        pose(s.p['brasL'],bl);pose(s.p['buste'],U);pose(s.VIS[p['v']],N);bp=U@R(p['bP'],J['EP']);pose(s.p['brasP'],bp);pose(s.p['avP'],bp@R(p['aP'],J['CP']));pose(s.p['avL'],al)
        g=al@np.array([467,118,1]);s.miroir=(g[0]/K,g[1]/K);return c
m=Sirene()
def pose(M,i):
    w=2*math.pi*i/12;S,co=math.sin(w),math.cos(w)
    if M=='repos':return dict(y=3*S,ty=3*S,pen=.8*math.sin(w-.5),tete=1.6*math.sin(w-1),bL=-2*S,aL=3*math.sin(w-.8),bP=1.2*S,aP=-1.2*S,ph=w,wa=5.5,ch=11)
    if M=='marche':return dict(y=5*math.sin(2*w),x=4*S,pen=5+1.6*S,tete=-3+1.4*math.sin(w-1),bL=-3*S,aL=4*math.sin(w-1),bP=1.5*S,aP=-1.5*S,q0=.8*S,wa=11,ph=w,ch=17,cx=7+3*S)
    g=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # elle ramène le miroir, puis le tend : une lame d'eau en jaillit
        return dict(x=g(0,-16,-4,22,14,0),pen=g(0,-8,-2,10,7,0),tete=g(0,4,0,-6,-4,0),bL=g(0,26,0,-34,-22,0),aL=g(0,-40,-10,62,40,0),bP=g(0,-6,2,14,8,0),aP=g(0,6,-2,-14,-8,0),q0=g(0,-1.2,0,1.6,1,0),q2=g(0,3,0,-5,-3,0),wa=6,ph=w,ch=14,cx=g(0,-6,4,14,8,0),v='effort' if 2<=i<=8 else 'calme')
    if M=='pouvoir': # elle lève le miroir au ciel, l'eau monte autour d'elle ; 4-11 en boucle
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;S=math.sin(z)
        return dict(y=-20*L-6*S*L,pen=-3*L,tete=-7*L+1.5*S,bL=-44*L-3*S,aL=22*L+3*S,bP=78*L+4*S,aP=-10*L*0+64*L+4*S,wa=5+3*L,q2=2.5*L,ph=w,ch=11+13*L,v='pouvoir' if i>=2 else 'calme',L=L,z=z,cx=2*L)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(x=g(0,-24,-18,-6,0),pen=g(0,-15,-8,-2,0),tete=g(0,-9,9,4,0),bL=g(0,24,16,5,0),aL=g(0,30,22,6,0),bP=g(0,10,6,2,0),aP=g(0,-12,-8,-2,0),q0=g(0,1.5,1,.3,0),q2=g(0,-6,3,1,0),wa=7,ph=w,ch=20,cx=g(0,18,-8,3,0),v='douleur' if 1<=i<=8 else 'calme')
EAU,CLAIR,ECUME=(38,112,178),(104,196,228),(226,248,255)
def effets(im,q,M,i,devant):
    w=2*math.pi*i/12;k=q.get('L',0) if M=='pouvoir' else 0;x,y=(xx-PX+1)/1.,(yy-PY+2)*3.1;r=np.hypot(x,y)
    if not devant: # la nappe d'eau qui la porte
        Rn=33+24*k;z=r<Rn;im[z]=(*EAU,215);on=z&(np.abs(((r-i*(2 if M!='marche' else 3))%12)-6)<1.3);im[on]=(*CLAIR,235);b=(r<Rn)&(r>Rn-2.6);im[b]=(*ECUME,245)
        if k>0:
            for s in range(3): # rubans d'eau qui tournent autour d'elle
                for j in range(44):
                    a=q['z']+s*2.094+j*.07;h=(j*1.55+s*7)*k
                    if math.sin(a)<0:eclat(im,PX+(42-j*.2)*math.cos(a),PY-8-h+9*math.sin(a),(CLAIR if j%4 else ECUME),4)
    else:
        for j in range(9): # clapotis devant la queue
            a=math.pi*(j+.5)/9;u=(26+3*math.sin(w+j))*(1+.7*k);eclat(im,PX+u*math.cos(a),PY-1+u*.31*math.sin(a)-(1 if (i+j)%4==0 else 0),ECUME if (i+j)%3 else CLAIR)
        if k>0:
            for s in range(3):
                for j in range(44):
                    a=q['z']+s*2.094+j*.07;h=(j*1.55+s*7)*k
                    if math.sin(a)>=0:eclat(im,PX+(42-j*.2)*math.cos(a),PY-8-h+9*math.sin(a),(CLAIR if j%4 else ECUME),4)
            gx,gy=q['g'];n=8+3*math.sin(q['z']);d=(np.abs(xx-gx)<1.2)&(np.abs(yy-gy)<n*1.7)|(np.abs(yy-gy)<1.2)&(np.abs(xx-gx)<n*1.7)|(np.abs(xx-gx)+np.abs(yy-gy)<n*.55);im[d]=(*ECUME,255)
        if M=='attaque' and i in(5,6,7): # la lame d'eau
            gx,gy=q['g'];n=i-5;R_=(12,17,20)[n];X_,Y_=xx-gx+4,yy-gy-6;r2=np.hypot(X_,Y_*.62);th=np.abs(np.degrees(np.arctan2(Y_*.62,X_)));e=np.clip((78-th)/60,0,1)*(6,5,2.6)[n];z=(th<78)&(np.abs(r2-R_)<e);im[z]=(*EAU,255);z=(th<78)&(np.abs(r2-R_-1)<e*.62);im[z]=(*CLAIR,255);z=(th<70)&(np.abs(r2-R_-2)<e*.28);im[z]=(*ECUME,255)
            for j in range(7):eclat(im,gx+6+n*5+(j*7)%9,gy-14+j*6,CLAIR if j%2 else ECUME)
if __name__=='__main__':
    _p=pose
    def pose(M,i):
        q=_p(M,i)
        if M in('attaque','pouvoir'):m.corps(q);q['g']=m.miroir
        return q
    m.planche(pose,effets,'mamiwata_planche.png',couleurs=64)
