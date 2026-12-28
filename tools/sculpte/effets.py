from poses import *
from PIL import Image,ImageDraw
CR,OR,AM=(255,250,214),(255,220,98),(238,172,41);NO=(14,10,26)
R3=lambda m,*i:[tuple(int(v) for v in PAL[MI[m]][j]) for j in i]
COUL=dict(horus=(CR,OR,AM),anubis=(CR,OR,AM),osiris=R3('vert',5,4,3),seth=((255,255,255),(255,214,170),(233,106,74)),sekhmet=((255,250,214),(255,180,84),(233,90,50)),sobek=((255,255,255),(200,240,170),(144,205,98)),isis=R3('azur',5,4,3))
SZ,PIED,ECH=80,(36,68),.84;GR=(132,(60,112),1.4)
def oeil(im,X,C,pj,k,m,t,ech):
    sz=len(im);x,y=pj(X.oeil);big=ech>1.2
    def v(a,b,c):
        if 0<=a<sz and 0<=b<sz and im[b,a,3]:im[b,a,:3]=c
    ferme=(m=='repos' and .55<t<.62) or(m=='touche' and .05<t<.45);brille=(m=='pouvoir' and t>.12) or(m=='attaque' and .3<t<.65);T=C['oeil']
    if ferme:
        for a in(-1,0,1):v(x+a,y,NO)
    elif T=='faucon':
        if big:
            for a in range(-2,3):v(x+a,y-1,NO)
            v(x-2,y,NO);v(x-3,y,NO);v(x-1,y,(255,214,74));v(x,y,(255,255,230) if brille else NO);v(x+1,y,(255,244,190));v(x+2,y,NO)
            for a in range(-1,2):v(x+a,y+1,NO)
        else:
            for a in(-1,0,1):v(x+a,y-1,NO)
            v(x-1,y,NO);v(x,y,(255,255,220) if brille else (255,205,60));v(x+1,y,NO)
    elif T=='humain':
        g=tuple(COUL[k][0])
        if big:
            for a in range(-2,3):v(x+a,y-1,NO)
            v(x-3,y,NO);v(x-1,y,g if brille else (255,255,255));v(x,y,g if brille else NO);v(x+1,y,g if brille else (255,255,255))
            for a in(-1,0,1):v(x+a,y+1,NO)
        else:v(x-1,y,NO);v(x,y,g if brille else NO);v(x+1,y,g if brille else (255,250,240))
    else:
        c=(255,255,255) if brille else T
        if big:
            for a in range(-2,3):v(x+a,y-1,NO)
            v(x-2,y,NO);v(x-1,y,T);v(x,y,c);v(x+1,y,T);v(x+2,y,NO);v(x,y+1,NO);v(x-1,y+1,NO)
        else:v(x-1,y-1,NO);v(x,y-1,NO);v(x-1,y,NO);v(x,y,c);v(x+1,y,T)
def effets(im,X,k,m,t,pj,ech):
    sz=len(im);e=ech/.84;i=int(round(t*N));Z=COUL[k]
    def d(x,y,c,sous=False,a=255):
        x,y=int(np.floor(x)),int(np.floor(y))
        if 0<=x<sz and 0<=y<sz and not(sous and im[y,x,3]==255):im[y,x]=(*c,a)
    def disque(cx,cy,r,rayons=True):
        for y in range(sz):
            for x in range(sz):
                q=np.hypot(x-cx,y-cy);th=np.arctan2(y-cy,x-cx)
                if q>r+12*e:continue
                if abs(q-r)<.75:d(x,y,Z[0],True)
                elif abs(q-r)<1.7:d(x,y,Z[1],True)
                elif q<r:d(x,y,Z[1] if (x+y)%2 else Z[2],True,235 if q>r*.72 else 185)
                elif rayons and r+3*e<q<r+(9 if i%2 else 7)*e and abs(((th+(i%2)*np.pi/16)%(np.pi/8))-np.pi/16)*q<.75:d(x,y,Z[1] if q<r+6*e else Z[2],True)
    def motes(n,cx,cy,l,h):
        rng=np.random.RandomState(3)
        for j in range(n):
            a,v=rng.rand()*2-1,rng.rand();ph=((i-4)/8*(1+j%2)+v)%1;d(cx+a*l*e,cy-h*e*ph,Z[0]);d(cx+a*l*e,cy-h*e*ph+1,Z[1],True)
    if m=='attaque':
        if k=='horus' and .44<t<.72:
            x,y=pj(X.pointe);j=0 if t<.5 else 1 if t<.6 else 2;g=[12,8,4][j];x0=x-[26,15,6][j]
            if j<2:
                for a in range(x0,x+g):
                    u=(a-x0)/(x+g-x0);w=(2.5 if j==0 else 1.4)*np.sin(np.pi*u**1.7)
                    for b in range(-3,4):
                        if abs(b)<=w:d(a,y+b,Z[0] if abs(b)<=w-1.2 or b==0 else Z[1],a<x-9)
                for q in range(3,[8,5][j]):
                    for sx,sy in((1,1),(1,-1),(-.3,1),(-.3,-1)):d(x+2+sx*q*.8,y+sy*q*.8,Z[0] if q<5 else Z[2])
        elif k in('anubis','osiris','seth','sekhmet') and .38<t<.68:
            t0,t1=max(.38 if k=='sekhmet' else .27,t-.15),min(t,.53)
            if t1>t0:
                P1,P2=[],[]
                for s in np.linspace(t0,t1,14):
                    Y=modele(pose(k,m,s),FICHES[k])[1];a,b_=(Y.V@Y.bout2,Y.V@Y.mil2) if k=='osiris' else (Y.pointe,Y.mid)
                    if k=='sekhmet':a=Y.mainp+A(5,4.5,0);b_=Y.mainp+A(1.5,-3.5,0)
                    P1.append(a);P2.append(b_)
                pr=lambda v:(PIED_[0]+v[0]*ech,PIED_[1]-v[1]*ech)
                L=Image.new('RGBA',(sz,sz));D=ImageDraw.Draw(L);n=len(P1)
                if k=='sekhmet':
                    for o in(0,.5,1.):
                        pt=[pr(a*(1-o)+b*o) for a,b in zip(P1,P2)];D.line(pt,fill=(214,52,48,255),width=2 if e<1.3 else 4);D.line(pt[n//3:],fill=(*Z[0],255),width=1)
                else:
                    for j in range(n-1):
                        u=(j+1)/n;q=lambda s,f:pr(P1[s]*(1-f)+P2[s]*f);f=.25+.75*u
                        D.polygon([q(j,0),q(j+1,0),q(j+1,f*.8),q(j,f*.7)],fill=(*(Z[2] if u<.35 else Z[1]),255))
                        if u>.4:D.polygon([q(j,0),q(j+1,0),q(j+1,f*.4),q(j,f*.35)],fill=(*Z[0],255))
                Lm=np.array(L);ok=(Lm[...,3]>0);ok&=~((im[...,3]==255)) if k!='sekhmet' else ok;im[ok]=Lm[ok]
        elif k=='sobek' and .5<t<.7:
            x,y=pj(X.bouche);j=0 if t<.6 else 1
            for q in range(2+j*2,7+j):
                for sx,sy in((1,0),(.75,.75),(.75,-.75),(0,1),(0,-1)):d(x+3+sx*q*e,y+sy*q*e,Z[0] if q<5 else Z[2])
        elif k=='isis' and .2<t<.75:
            x,y=pj(X.pointe);r=(2 if t<.4 else 6 if t<.55 else 7.5 if t<.65 else 4)*e
            for yy in range(sz):
                for xx in range(sz):
                    q=np.hypot(xx-x,yy-y)
                    if t<.55 and q<r:d(xx,yy,Z[0] if q<r*.55 else Z[1])
                    elif t>=.55 and abs(q-r)<.8:d(xx,yy,Z[1])
            for j in range(8):a=j*np.pi/4+t*3;d(x+np.cos(a)*(r+3),y+np.sin(a)*(r+3),Z[0])
    if m=='pouvoir' and i>=2:
        cx,cy=pj(X.centre);sx_,sy_=pj(X.sol);b=(i-4)%8
        if k=='horus':disque(cx,cy-3*e,[4,11][i-2] if i<4 else (17+1.5*np.sin(b*np.pi/4))*e);motes(9,cx,cy+22*e,24,42)
        elif k=='isis':
            if i>=4:
                for r,c in((29+np.sin(b*np.pi/4),Z[1]),(27+np.sin(b*np.pi/4),Z[2])):
                    for a in np.linspace(np.pi,2*np.pi,150):
                        if int(a*14+b)%5:d(sx_+np.cos(a)*r*e,sy_+np.sin(a)*r*1.35*e,c,True)
            motes(12,cx,sy_,27,40)
        elif k=='osiris':
            for j in range(3):
                r=((b/8+j/3)%1)*20*e
                for a in np.linspace(0,2*np.pi,90):d(sx_+np.cos(a)*r,sy_+np.sin(a)*r*.28,Z[1] if r<13*e else Z[2],True)
            motes(14,cx,sy_,15,40);x,y=pj(X.mainp);r=(2.4+.7*np.sin(b*np.pi/2))*e
            for yy in range(-5,6):
                for xx in range(-5,6):
                    q=np.hypot(xx,yy)
                    if q<r:d(x+xx+1,y+yy-3*e,Z[0] if q<r*.6 else Z[1])
        elif k=='seth':
            S=R3('or',2,3,4)
            for j in range(5):
                h=(3+j*7)*e;r=(9+j*2.6)*e;a0=b*np.pi/4+j*1.3
                for a in np.linspace(0,3.6,46):
                    x,y=sx_+np.cos(a0+a)*r,sy_-h+np.sin(a0+a)*r*.3;d(x,y,S[2] if a>2.4 else S[1] if a>1.2 else S[0],np.sin(a0+a)<0)
                    if a>2:d(x,y+1,S[1],True)
        elif k=='anubis':
            x=cx+int(3*e);y=sy_-int(58*e);s_=int(round(2*np.sin(b*np.pi/4)*e));l=int(6*e)
            if i>=3: # la plume de Maât, qui sert à peser le cœur
                px,py=pj(X.mainp);py-=int(4*e)+int(round(np.sin(b*np.pi/4)))
                for q in range(int(7*e)):
                    d(px+1+(q>4*e),py-q,(255,255,255));d(px+2+(q>4*e),py-q,(176,171,192));q>1 and d(px+(q>4*e),py-q,Z[1])
            if i>=3 and e>1.3:
                for q in range(0,int(11*e)):d(x,y+q,Z[1])
                for a in range(-l,l+1):d(x+a,y+round(a*s_/l),Z[0])
                for sg in(-1,1):
                    bx,by=x+sg*l,y+sg*s_
                    for q in range(1,int(4*e)):d(bx,by+q,Z[2])
                    w_=int(2*e)
                    for a in range(-w_-1,w_+2):d(bx+a,by+int(4*e),Z[1])
                    for a in range(-w_,w_+1):d(bx+a,by+int(4*e)+1,Z[2])
                d(x-l,y-s_+int(4*e)-1,(233,64,64));d(x-l+1,y-s_+int(4*e)-1,(233,64,64));d(x+l,y+s_+int(4*e)-1,(255,255,255));d(x+l,y+s_+int(4*e)-2,(255,255,255));d(x,y-1,Z[0]);d(x,y-2,Z[0])
            motes(7,cx,sy_,16,44)
        elif k=='sekhmet' and i>=4:
            x,y=pj(X.bouche);rng=np.random.RandomState(b);lg=(6.5+1.5*np.sin(b*np.pi/2) if e<1.3 else (17+3*np.sin(b*np.pi/2)))*e;cl=[(255,252,224),(255,226,110),(255,160,56),(226,72,40)]
            for a in range(int(lg)):
                u=a/lg;h=(.8+(3.2 if e<1.3 else 5)*np.sin(np.pi*min(1,u**1.3*.93)))*e
                for bb in np.arange(-h,h+1):
                    q=abs(bb)/(h+.01)*.55+u*.75+rng.rand()*.28
                    if q<1.18:d(x+a,y+bb+a*.12,cl[min(3,int(q*3.3))])
        elif k=='sobek' and b in(2,3):
            x,y=pj(X.bouche)
            for q in range(2+b-2,8):
                for sx,sy in((1,0),(.75,.75),(.75,-.75),(0,1.),(0,-1.)):d(x+3+sx*q*e,y+sy*q*e,Z[0] if q<5 else Z[2])
    if m=='touche' and .04<t<.3:
        x,y=pj(X.centre+A(6,2,0));j=t>.15
        for q in range(2,8 if j else 7):
            for sx,sy in((1,0),(.8,.8),(.8,-.8),(0,1),(0,-1)):
                if not j or q>5:d(x+sx*q*e,y+sy*q*e,CR if q<5 else (240,92,61))
    return im
def cadre(a):
    global PIED_
    k,m,i=a[:3];sz,pied,ech=GR if len(a)>3 else(SZ,PIED,ECH);PIED_=pied;t=i/N if m in('repos','marche','pouvoir') else i/(N-1);C=FICHES[k]
    parts,X=modele(pose(k,m,t),C);im=pixels(rendu(parts,sz,ech,pied),parts);pj=lambda v:(int(np.floor(pied[0]+v[0]*ech)),int(np.floor(pied[1]-v[1]*ech)))
    oeil(im,X,C,pj,k,m,t,ech);return effets(im,X,k,m,t,pj,ech)
