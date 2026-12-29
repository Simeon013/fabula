"""Dan, le grand serpent arc-en-ciel : corps du dessin A (son propre repère, décalé de (-87,20)), tête et cou du C ; anneaux qui ondulent, cou en quatorze vertèbres, gueule et langue articulées. Écrit dan_planche.png."""
from marionnette import *;import dan_corps as dc
DEC=np.array([[1,0,-87.],[0,1,20],[0,0,1]])
HA,WA=700,704;NV=14
ECH=[(445,540),(444,490),(436,440),(424,395),(400,350),(368,305),(340,262),(324,215),(330,168),(358,130),(400,112),(446,116),(492,150)]
ARC=[(226,40,48),(246,132,36),(252,216,64),(66,190,84),(56,130,232),(140,72,206)]
def poly(*p):m=np.zeros((HA,WA),np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],1);return m>0
Y,X=np.mgrid[0:HA,0:WA].astype(np.float32)
class Serpent(Marionnette):
    def __init__(s,h=45):
        a=np.array(Image.open(D+'/dan_sans_queue.png').convert('RGB')).astype(np.float32);bg=a[2,2];v=np.abs(a-bg).max(2)>=6;s.H,s.W=HA,WA;s.a=a
        E=h*2*K/588;s.B=np.array([[E,0,PX*K-E*322],[0,E,PY*K-E*610],[0,0,1]]);f=lambda m:np.dstack([a*(m&v)[...,None],(m&v)*1.]).astype(np.float32);P=s.p={}
        tete=poly((398,56),(418,30),(450,14),(560,34),(606,70),(612,118),(652,180),(652,212),(640,224),(612,232),(590,226),(566,196),(545,186),(536,194),(496,186),(480,184),(468,140),(478,112),(440,112),(398,74))
        rose=(a[...,0]-a[...,2]>8)&(a[...,0]>84)&(a[...,1]<150)
        lang=nd.binary_dilation(rose&poly((556,192),(575,192),(604,228),(618,246),(656,268),(656,286),(628,284),(612,292),(602,292),(604,262),(588,240)),iterations=2)&poly((553,190),(580,190),(610,228),(660,264),(660,300),(600,300),(600,262),(586,244),(562,212))
        mach=poly((490,186),(536,192),(550,188),(575,226),(594,248),(616,242),(616,274),(580,274),(556,246),(536,226),(490,210))&~lang
        queue=poly((55,250),(160,250),(160,360),(118,404),(104,404),(84,414),(74,430),(55,430))
        cou=poly((398,523),(478,523),(490,500),(496,470),(505,420),(480,350),(420,290),(396,250),(396,190),(440,170),(500,184),(482,110),(440,60),(300,50),(230,180),(270,345),(316,338),(330,380),(344,412),(344,440),(344,470),(360,500))&~tete&~mach&~lang
        P['tete'],P['langue'],P['mach']=f(tete&~lang),f(lang),f(mach);P['mach'][lang&poly((552,192),(575,196),(612,246),(600,262),(575,240))]=(66,16,30,1)
        b=np.zeros((HA,WA,4),np.float32);A_=np.array(Image.open(D+'/dan_bas.png')).astype(np.float32);b[:640]=A_;b[...,3]=b[...,3]>127;b[...,:3]*=b[...,3:]
        g_=lambda z:b*z[...,None].astype(np.float32);qa=poly((0,150),(200,150),(200,340),(150,400),(136,446),(128,462),(112,474),(98,496),(74,496),(0,480));P['queue']=g_(qa)
        dv=poly((0,440),(100,498),(130,455),(200,432),(196,470),(262,474),(330,488),(380,496),(470,506),(540,498),(560,492),(578,470),(590,436),(704,420),(704,640),(0,640));P['fond'],P['devant']=g_(~qa),g_(~qa&dv)
        z=poly((74,440),(140,440),(140,500),(80,520))&(P['fond'][...,3]<.5);P['fond'][z&(b[...,3]>.5)]=(20,28,80,1)
        # vertèbres : chaque point du cou suit la portion d'échine la plus proche
        pts=np.array(ECH,float);sg=np.hypot(*np.diff(pts,axis=0).T);cu=np.r_[0,np.cumsum(sg)];s.L=cu[-1];U=np.zeros((HA,WA));best=np.full((HA,WA),1e9)
        for i in range(len(pts)-1):
            d=pts[i+1]-pts[i];t=np.clip(((X-pts[i][0])*d[0]+(Y-pts[i][1])*d[1])/(d@d),0,1);e=np.hypot(X-pts[i][0]-t*d[0],Y-pts[i][1]-t*d[1]);z=e<best;best[z]=e[z];U[z]=(cu[i]+t*sg[i])[z]
        ep=s.L/NV;s.V=[];s.JV=[]
        for i in range(NV):
            u=i*ep;s.JV.append((np.interp(u,cu,pts[:,0]),np.interp(u,cu,pts[:,1])));z=cou&(U>=u-9)&(U<=u+ep+11);s.V.append(f(z))
        s.VIS={}
        for v in('calme','douleur','pouvoir'):s.VIS[v]=P['tete'].copy();dc.oeil(s.VIS[v],v)
        s.VIS['effort']=s.VIS['calme']
    def onde(s,o,k,ph,e=0):
        """vague qui court le long des anneaux ; les taches de lumière bougent avec elle"""
        dy=k*np.sin(X/62-ph)*np.clip((Y-380)/80,0,1);sx=1+e;return cv2.remap(o,X,(590-(590-Y)*sx+dy).astype(np.float32),cv2.INTER_LINEAR)
    def fouet(s,o,ph,k,lever=0):
        """la grande queue ondule : rien ne bouge à sa base, tout le mouvement est vers la pointe"""
        h=np.clip((462-Y)/290,0,1);dx=(6+abs(k))*np.sin(ph-2.6*h)*h**1.5;return cv2.remap(o,(X-dx).astype(np.float32),(Y+lever*h*h*(1-.25*h)).astype(np.float32),cv2.INTER_LINEAR)
    def corps(s,q):
        p={**dict(x=0,y=0,c0=0,c1=0,c2=0,c3=0,tete=0,mach=0,lx=1,la=0,queue=0,lever=0,ond=0,ph=0,e=0,v='calme'),**q};c=np.zeros((C*K,C*K,4),np.float32);G=s.B@R(0,(0,0),p['x'],p['y'])
        def pose(o,M):
            nonlocal c;w=cv2.warpAffine(o,M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
        F=G@DEC;pose(s.fouet(s.p['queue'],p['ph'],p['queue'],p['lever']),F);pose(s.onde(s.p['fond'],p['ond'],p['ph'],p['e']),F)
        A=[p['c0']]*3+[p['c1']]*4+[p['c2']]*4+[p['c3']]*3;M=G@R(0,(0,0),0,-p['ond']*math.sin(8.5-p['ph'])*.7);T=[]
        for i in range(NV):M=M@R(A[i],s.JV[i]);T.append(M)
        for i in range(NV):pose(s.V[i],T[i])
        N=M@R(p['tete'],(486,150));Jm=N@R(p['mach'],(540,190));a=np.radians(46);q_=(561,197);k=p['lx']
        gu=np.zeros((HA,WA,4),np.float32);b=[(540,184),(572,196),(592,222)]+[tuple((R(p['mach'],(540,190))@np.array([x,y,1]))[:2]) for x,y in((600,250),(576,236),(548,200))] # fond sombre de la gueule
        z=np.zeros((HA,WA),np.uint8);cv2.fillPoly(z,[np.array(b[:2]+b[4:],np.int32)],1);gu[z>0]=(62,14,28,1);pose(gu,N)
        pose(s.p['mach'],Jm)
        if k>.05:
            d=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]);m=np.eye(3);m[:2,:2]=d@np.diag([k,1])@d.T;m[:2,2]=np.array(q_)-m[:2,:2]@np.array(q_);pose(s.p['langue'],N@R(p['mach']*.75+p['la'],q_)@m)
        pose(s.VIS[p['v']],N);pose(s.onde(s.p['devant'],p['ond'],p['ph'],p['e']),F)
        g=N@np.array([600,225,1]);s.gueule=(g[0]/K,g[1]/K);return c
m=Serpent()
def pose(M,i):
    w=2*math.pi*i/12;S,co=math.sin(w),math.cos(w)
    if M=='repos': # il respire, la gueule entrouverte ; la langue sort deux fois
        l=(0,.35,.9,1.1,1.0,1.12,.9,.3,0,0,0,0)[i];return dict(c0=.5*S,c1=.7*S,c2=-.8*S,c3=.5*math.sin(w-1),tete=2*math.sin(w-1.4),mach=-24+(9 if l>.2 else 0)*min(1,l),lx=l,la=8*math.sin(i*2.1),queue=6*math.sin(w-.8),ond=3,ph=w,e=.012*S)
    if M=='marche':
        l=(0,0,0,.5,1,1.1,.9,.4,0,0,0,0)[i];return dict(x=3*S,c0=1.4+.9*S,c1=.8+1.2*math.sin(w-.8),c2=-1.2-1.4*math.sin(w-1.6),c3=-.6+1.*math.sin(w-2.2),tete=1+3*math.sin(w-2.6),mach=-22+6*l,lx=l,la=6*math.sin(i*2),queue=13*math.sin(w-1),ond=10,ph=w)
    g=lambda *L:cl(list(zip((0,3,4,6,8,11),L)),i)
    if M=='attaque': # il se ramasse, se détend comme un ressort et mord
        return dict(x=g(0,-18,-8,18,14,0),c0=g(0,-3.5,-2,6.5,5,0),c1=g(0,-4,-2,6,5,0),c2=g(0,4,1,-8,-6.5,0),c3=g(0,3,1,-6,-5,0),tete=g(0,-6,-8,6,8,0),mach=g(-24,0,8,4,-18,-24),lx=g(0,.7,1.1,1.15,.3,0),la=g(0,0,-8,-10,0,0),queue=g(0,16,8,-20,-12,0),ond=g(3,5,6,6,4,3),ph=w,v='effort')
    if M=='pouvoir': # il se dresse vers le ciel, gueule ouverte : l'arc-en-ciel sort de lui
        L=min(1,i/4);L=L*L*(3-2*L);z=2*math.pi*(i-4)/8 if i>=4 else 0;S=math.sin(z)
        return dict(c0=-2.2*L+.4*S,c1=-1.8*L+.5*S,c2=-3.6*L-.6*S,c3=-3.4*L-.5*S,tete=-9*L+2*S,mach=-24+34*L+3*S,lx=L*1.05,la=7*math.sin(z*2)*L-10*L,queue=10*L,lever=14*L,ond=3+4*L,ph=w,v='pouvoir' if i>=2 else 'calme',L=L,z=z)
    g=lambda *L:cl(list(zip((0,2,5,8,11),L)),i)
    return dict(x=g(0,-22,-16,-6,0),c0=g(0,-4,-2.5,-1,0),c1=g(0,-4.5,-3,-1,0),c2=g(0,3.5,5,1.5,0),c3=g(0,-5,2.5,1,0),tete=g(0,-16,8,3,0),mach=g(-24,8,-6,-20,-24),lx=g(0,.8,.5,0,0),la=g(0,14,20,0,0),queue=g(0,26,-14,6,0),ond=g(3,9,7,4,3),ph=w,v='douleur' if 1<=i<=8 else 'calme')
def effets(im,q,M,i,devant):
    if M=='pouvoir' and q.get('L',0)>0:
        k=q['L'];X_,Y_=xx-PX,yy-PY
        if not devant: # un arc-en-ciel se lève derrière lui et tourne
            r=np.hypot(X_,(Y_+34)*1.0);n=((r-52)/3.2);z=(n>=0)&(n<6)&(Y_<0);an=(np.degrees(np.arctan2(-(Y_+34),X_))+360)%360;on=(np.abs(((an-90+180)%360)-180)<112*k);z&=on
            t=np.clip(n,0,5).astype(int);im[z]=np.dstack([np.array(ARC,np.uint8)[t],np.full(t.shape,225)])[z];b=z&(((an+i*11.25)%90)<16);im[b,:3]=(im[b,:3]*.55+np.array((255,250,226))*.45).astype(np.uint8)
            e=np.hypot(X_,Y_*2.9);s=(np.abs(e-58*k)<2.2);im[s]=np.dstack([np.array(ARC,np.uint8)[((np.degrees(np.arctan2(Y_*2.9,X_))+360+i*30)//60%6).astype(int)],np.full(e.shape,255)])[s]
        else:
            for j in range(16):
                h=(j*29+i*8)%96;a=j*2.4+i*.26;eclat(im,PX+(26+22*(h/96))*math.cos(a),PY-6-h,ARC[j%6] if j%3 else (255,250,226)) if h<96*k else None
    if devant and M in('repos','marche'): # les étoiles de ses écailles clignotent
        for j,(x,y) in enumerate(((26,-12),(-8,-9),(18,-7),(-34,-13),(6,-6))):
            if (i+j*5)%12<2:eclat(im,PX+x,PY+y,(255,246,226));eclat(im,PX+x+1,PY+y-3,(200,220,255),1)
    if M=='attaque' and devant and i in(5,6,7): # les crocs claquent
        gx,gy=q['g'];n=i-5;R_=(10,14,16)[n]
        for s in(1,-1):
            th=np.degrees(np.arctan2(yy-gy,xx-gx+6))*s;r=np.hypot(xx-gx+6,yy-gy);z=(np.abs(r-R_)<(3.4,2.6,1.4)[n]*np.clip((72-th)/60,0,1))&(th>6)&(th<72);im[z]=(*((255,255,255) if n<2 else (255,214,120)),255)
if __name__=='__main__':
    _p=pose
    def pose(M,i):
        q=_p(M,i)
        if M=='attaque':m.corps(q);q['g']=m.gueule
        return q
    m.planche(pose,effets,'dan_planche.png',couleurs=64)
