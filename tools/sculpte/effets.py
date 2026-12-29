from poses import *
from profils import TETES,poser
from PIL import Image,ImageDraw
CR,OR,AM=(255,250,214),(255,220,98),(238,172,41);NO=(14,10,26)
R3=lambda m,*i:[tuple(int(v) for v in PAL[MI[m]][j]) for j in i]
COUL=dict(heviosso=((255,255,255),(196,214,240),(104,132,186)),sakpata=((246,232,190),(212,170,96),(140,84,48)),legba=((255,250,240),(200,176,222),(118,84,152)),mamiwata=((236,255,246),(130,212,190),(40,130,112)),gu=((255,255,255),(214,222,228),(198,122,64)),dan=((255,252,226),(220,194,102),(120,182,128)),mawulisa=((255,252,226),(239,210,126),(163,180,216)),oya=((255,255,255),(226,204,248),(158,116,206)),yemoja=((255,255,255),(159,208,247),(58,122,208)),esu=((255,226,190),(240,80,58),(58,40,72)),ochosi=((255,255,236),(196,240,140),(86,170,92)),horus=(CR,OR,AM),anubis=(CR,OR,AM),osiris=R3('vert',5,4,3),seth=((255,255,255),(255,214,170),(233,106,74)),sekhmet=((255,250,214),(255,180,84),(233,90,50)),sobek=((255,255,255),(200,240,170),(144,205,98)),isis=R3('azur',5,4,3),tano=((255,255,255),(190,236,248),(75,144,232)),yaa=((255,250,214),(255,196,84),(208,48,48)),sasabonsam=((255,220,200),(240,92,61),(122,36,48)),anansi=((255,255,255),(232,226,240),(255,214,100)),asase=((226,248,150),(127,194,78),(47,112,51)),shango=((255,255,255),(186,212,255),(124,112,238)),ogun=((255,246,206),(255,164,58),(206,66,32)),oshun=((255,252,220),(255,220,98),(116,212,224)))
SZ,PIED,ECH=80,(36,68),.84;GR=(132,(60,112),1.4)
def oeil(im,X,C,pj,k,m,t,ech):
    sz=len(im);x,y=pj(X.oeil);big=ech>1.2
    def v(a,b,c):
        if 0<=a<sz and 0<=b<sz and im[b,a,3]:im[b,a,:3]=c
    ferme=(m=='repos' and .55<t<.62) or(m=='touche' and .05<t<.45);brille=(m=='pouvoir' and t>.12) or(m=='attaque' and .3<t<.65);T=C['oeil']
    if hasattr(X,'sourire') and m!='touche':
        a,b=pj(X.sourire)
        for q in range(-1,2+big):v(a+q,b,(255,255,255))
        if big:
            for q in(-2,3):v(a+q,b-1,NO)
            for q in range(-1,3):v(a+q,b+1,NO)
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
        if k=='yemoja' and .4<t<.8: # l'éventail lance une lame d'eau
            x,y=pj(X.pointe);j=0 if t<.5 else 1 if t<.6 else 2 if t<.68 else 3;x0=x+(2+j*5)*e;r=(9+j*2.2)*e
            for q in range(3):
                for a in np.linspace(-1.05,1.05,int(60*e)):
                    w_=(2.4-abs(a)*1.6)*(1 if j<3 else .5)
                    for bb in np.arange(0,max(w_,.6)*e,.5):d(x0-r+q*3.4*e+np.cos(a)*(r-q*2*e)-bb,y+np.sin(a)*(r-q*2*e),Z[0] if bb<.8*e else Z[1] if bb<1.6*e else Z[2],True)
            rng=np.random.RandomState(j)
            for q in range(9):d(x0+(2+rng.rand()*12)*e,y+(rng.rand()*2-1)*11*e,Z[q%2],True)
        elif k=='ochosi' and .44<t<.62: # la flèche est partie : un trait d'air
            x,y=pj(X.pointe);j=0 if t<.5 else 1
            for a in range(int((4+j*9)*e),int(sz-x)):
                if j==0 or a%3:d(x+a,y,Z[0] if j==0 else Z[1])
                if j==0 and a<14*e:d(x+a,y-1,Z[1]);d(x+a,y+1,Z[1])
        if k in('horus','tano') and .44<t<.72:
            x,y=pj(X.pointe);j=0 if t<.5 else 1 if t<.6 else 2;g=[12,8,4][j];x0=x-[26,15,6][j]
            if j<2:
                for a in range(x0,x+g):
                    u=(a-x0)/(x+g-x0);w=(2.5 if j==0 else 1.4)*np.sin(np.pi*u**1.7)
                    for b in range(-3,4):
                        if abs(b)<=w:d(a,y+b,Z[0] if abs(b)<=w-1.2 or b==0 else Z[1],a<x-9)
                for q in range(3,[8,5][j]):
                    for sx,sy in((1,1),(1,-1),(-.3,1),(-.3,-1)):d(x+2+sx*q*.8,y+sy*q*.8,Z[0] if q<5 else Z[2])
        elif k in('anubis','osiris','seth','sekhmet','yaa','sasabonsam','shango','ogun','oya','esu','heviosso','sakpata','legba','gu') and .38<t<.68:
            t0,t1=max(.38 if k in('sekhmet','shango') else .27,t-.15),min(t,.53)
            if t1>t0:
                P1,P2=[],[]
                for s in np.linspace(t0,t1,14):
                    Y=modele(pose(k,m,s),FICHES[k])[1];a,b_=(Y.V@Y.bout2,Y.V@Y.mil2) if k=='osiris' else (Y.pointe,Y.mid)
                    if k=='sasabonsam':a=Y.V@(Y.pieds[1][0]+A(3,2,0));b_=Y.V@(Y.pieds[0][0]+A(2,-2,0))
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
            if k=='shango' and .5<t: # la foudre court dans le sol à l'impact
                x,y=pj(X.pointe);y=PIED_[1];rng=np.random.RandomState(i)
                for sg in(-1,1,1):
                    a,b_=x,y-3*e
                    for q in range(5):
                        a2=a+sg*(1.5+rng.rand()*3)*e;b2=y-(rng.rand()*7)*e
                        for u in np.linspace(0,1,9):d(a+(a2-a)*u,b_+(b2-b_)*u,Z[0] if q<3 else Z[1]);d(a+(a2-a)*u,b_+(b2-b_)*u+1,Z[2],True)
                        a,b_=a2,b2
        elif k=='oshun' and .2<t<.8: # le miroir prend la lumière, puis la renvoie
            x,y=pj(X.pointe);rng_=np.random.RandomState(1)
            if t<.42:
                for j in range(6):
                    a=j*np.pi/3+t*4;r=(11-20*t)*e
                    for q in(0,1.4):d(x+np.cos(a)*(r+q),y+np.sin(a)*(r+q),Z[0] if q<1 else Z[1])
            else:
                l=(33 if t<.6 else 22 if t<.7 else 10)*e;dq=0 if t<.6 else (12 if t<.7 else 24)*e
                for a in np.arange(3.5*e+dq,min(3.5*e+dq+l,sz-x)):
                    w_=(1.+a/e*.11)*e*(1 if t<.6 else .55)
                    for bb in np.arange(-w_,w_+.9):d(x+a,y+bb+a*.05,Z[0] if abs(bb)<w_*.5 else Z[1],True,0 if a>min(3.5*e+dq+l,sz-x)-8*e and rng_.rand()<.2+(a-min(3.5*e+dq+l,sz-x)+8*e)/(9*e) else 255)
                for q in range(2,int(8*e)):
                    for sx,sy in((0,1),(0,-1),(-.7,.7),(-.7,-.7)):d(x+sx*q,y+sy*q,Z[0] if q<4*e else Z[1])
        elif k=='anansi' and .44<t<.7:
            x,y=pj(X.pointe);j=0 if t<.5 else 1
            for dy in(0,int(7*e)):
                for q in range(2,8-j*2):
                    for sx,sy in((1,0),(.7,.7),(.7,-.7)):d(x+sx*q*e,y+dy+sy*q*e,Z[0] if q<5 else Z[2])
                for q in range(4,int(15*e)):q%3 and d(x-q,y+dy-q*.5-1,Z[1],True)
        elif k=='asase' and .3<t<.8:
            x,y=pj(X.mainp);rng=np.random.RandomState(5);u=(t-.3)/.5
            for j in range(20):
                a=rng.rand()*1.5-.75;l=(3+u*17*(.5+rng.rand()*.7))*e if t>.42 else 3*rng.rand()*e;q,w_=x+2+np.cos(a)*l,y+np.sin(a)*l-1+u*u*4
                c=(255,214,92) if j%4==0 else Z[j%3];d(q,w_,c);d(q+1,w_-(j%2),Z[(j+1)%3])
        elif k=='sobek' and .5<t<.7:
            x,y=pj(X.bouche);j=0 if t<.6 else 1
            for q in range(2+j*2,7+j):
                for sx,sy in((1,0),(.75,.75),(.75,-.75),(0,1),(0,-1)):d(x+3+sx*q*e,y+sy*q*e,Z[0] if q<5 else Z[2])
        elif k in('mamiwata','dan') and .46<t<.7: # la morsure
            x,y=pj(X.pointe);j=0 if t<.56 else 1
            for q in range(2+j*2,6+j):
                for sx,sy in((1,0),(.7,.7),(.7,-.7),(0,1),(0,-1)):d(x+2+sx*q*e,y+sy*q*e,Z[0] if q<4 else Z[1])
        elif k=='mawulisa' and .4<t<.8: # un trait de jour, bordé de nuit
            x,y=pj(X.pointe);j=0 if t<.5 else 1 if t<.6 else 2 if t<.7 else 3
            for a in np.arange((3+j*5)*e,min((9+j*12)*e,sz-x)):
                w_=(1.9-.4*j)*e
                for bb in np.arange(-w_,w_+.9):d(x+a,y+bb,Z[0] if abs(bb)<w_*.4 else Z[1] if bb<0 else Z[2],True)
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
        if k=='oya': # l'ouragan : un entonnoir de vent qui tourne autour d'elle, poussières et éclairs pris dedans
            hf=min(1,(i-1)/3);H=60*hf;rng=np.random.RandomState(9)
            for h in np.arange(1,H,4.6):
                r=(6+h*.36+1.6*np.sin(h*.35+b*np.pi/4))*e;ox=2.2*np.sin(h*.11-b*np.pi/4)*e;a0=b*np.pi/4*2+h*.55
                for a in np.arange(0,5.3,.035):
                    y_=sy_-h*e+np.sin(a0+a)*r*.24;av=np.sin(a0+a)>0
                    c=Z[0] if a>4.5 else Z[1] if a>2.6 else Z[2]
                    if av and h>20:continue # devant : seulement sous elle
                    if a<1.6 and int(a*12)%2:continue
                    d(sx_+ox+np.cos(a0+a)*r,y_,c,not av);a>3.2 and d(sx_+ox+np.cos(a0+a)*r,y_+1,Z[2],True)
            for j in range(14):
                h=(rng.rand()*56+b*4)%56;r=(8+h*.36)*e;a=rng.rand()*6.3+b*np.pi/4;x_,y_=sx_+np.cos(a)*r,sy_-h*e+np.sin(a)*r*.24;c=(184,53,95) if j%3==0 else (234,148,64) if j%3==1 else Z[0]
                d(x_,y_,c,True);d(x_+1,y_,c,True)
            if i>=4 and b%3!=2:
                rg=np.random.RandomState(b+20)
                for sg in(-1,1):
                    a,h=sx_+sg*(20+rg.rand()*5)*e,sy_-(48+rg.rand()*8)*e
                    for q in range(5):
                        a2,h2=a-sg*(rg.rand()*5-1)*e,h+(4+rg.rand()*3)*e
                        for u in np.linspace(0,1,12):d(a+(a2-a)*u,h+(h2-h)*u,Z[0],True);d(a+(a2-a)*u+1,h+(h2-h)*u,Z[2],True)
                        a,h=a2,h2
        elif k=='yemoja': # deux bras d'eau se lèvent et se referment autour d'elle, comme pour serrer un enfant
            hf=min(1,(i-1)/3);w_=np.sin(b*np.pi/4)
            for sg in(-1,1):
                C_=[A(12,0),A(30,6),A(37,34),A(27,58),A(10.5+1.5*w_,49+w_),A(13,40)];n=130
                def bz(u):
                    P_=C_
                    while len(P_)>1:P_=[P_[q]*(1-u)+P_[q+1]*u for q in range(len(P_)-1)]
                    return P_[0]
                for u in np.linspace(0,hf,int(n*hf*e)+2):
                    q0=bz(u);t_=norme(bz(min(u+.01,1.01))-bz(u-.01));nx,ny=t_[1],-t_[0];l=8.4*(1-u)**.75+1.7+.7*np.sin(u*11-b*np.pi/4)
                    for v_ in np.arange(-l/2,l/2,.45/e):
                        z=(v_+l/2)/l;c=Z[0] if z>.84 else Z[1] if z>.62 else (90,159,226) if int(z*7+u*16-b*.5)%3 else Z[2]
                        if z<.14:c=(27,63,134)
                        d(sx_+sg*(q0[0]+v_*nx)*e,sy_-(q0[1]+v_*ny)*e,c,True)
                if i>=4: # l'écume au bout des doigts
                    rng=np.random.RandomState(b+sg+3)
                    for q in range(9):d(sx_+sg*(7+rng.rand()*13)*e,sy_-(45+rng.rand()*9)*e,Z[q%2],True)
            for r,c in((26,Z[2]),(20,Z[1]),(13,Z[2])):
                r=r*hf*e
                for a in np.linspace(0,2*np.pi,220):
                    if int(a*6-b*.75+r)%4:d(sx_+np.cos(a)*r,sy_+np.sin(a)*r*.22,c,True)
        elif k=='esu': # le carrefour s'ouvre sous lui : quatre chemins, braise d'un côté, nuit de l'autre
            hf=min(1,(i-1)/3);V_n=(150,120,190)
            for sg in(-1,1):
                for tt in(-1,1):
                    for q in np.arange(0,27*hf*e,.5):
                        w_=(3.2-1.9*q/(27*e))*e
                        for v_ in np.arange(-w_,w_+.1,.5):
                            bo=abs(v_)>w_-.9;c=(Z[1] if sg>0 else V_n) if bo else ((255,176,92) if sg>0 else (92,70,128)) if int(q/e*.5-b*.75)%4==0 else ((122,30,34) if sg>0 else (34,26,48))
                            d(sx_+sg*q,sy_+tt*q*.3+v_*.55-1,c,not(tt>0 and q>8*e))
            rng=np.random.RandomState(12)
            for j in range(9): # volutes rouges et noires qui montent en se tordant
                a=(j-4)/4.4+.06;h0=((rng.rand()+b/8)%1)*30;lg=9+rng.rand()*9;C1,C2=((255,176,92),Z[1]) if a>0 else (V_n,(58,40,72))
                for h in np.arange(0,lg,.4):
                    x_=sx_+(a*24+2.6*np.sin(h*.38+j+b*np.pi/4))*e;y_=sy_-(h0+h)*e*hf-3*e;l=1.7*np.sin(np.pi*h/lg)*e
                    for xx in np.arange(-l,l+.1,.7):d(x_+xx,y_,C1 if xx<-l*.2 else C2,True)
        elif k=='ochosi': # la forêt entière se concentre dans la pointe de la flèche
            x,y=pj(X.pointe);rng=np.random.RandomState(6);hf=min(1,(i-1)/3)
            for j in range(14):
                a=rng.rand()*6.3;ph=(rng.rand()-b/8)%1;r=(4+ph*20)*e;l=(1.5+3*ph)*e
                for q in np.arange(0,l,.6):d(x+np.cos(a)*(r+q),y+np.sin(a)*(r+q),Z[0] if ph<.35 else Z[1] if ph<.75 else Z[2],True)
            r=(2.2+.6*np.sin(b*np.pi/2))*e*hf
            for yy in range(-6,7):
                for xx in range(-6,7):
                    q=np.hypot(xx,yy)
                    if q<r:d(x+xx,y+yy,Z[0] if q<r*.65 else Z[1])
            for sx,sy in((1,0),(-1,0),(0,1),(0,-1)):
                for q in np.arange(r,r+(4 if b%2 else 6)*e,.6):d(x+sx*q,y+sy*q,Z[0] if q<r+2*e else Z[1])
            for j in range(3): # l'œil du chasseur : un repère de visée qui se resserre
                a0=j*2.094+b*np.pi/12
                for a in np.linspace(a0,a0+1.25,40):d(x+np.cos(a)*11.5*e,y+np.sin(a)*11.5*e,Z[1],True)
            F_=R3('feuille',2,3,4)
            for j in range(9): # feuilles soulevées
                ph=(rng.rand()+b/8)%1;x_=sx_+((rng.rand()*2-1)*22+4*np.sin(ph*6+j))*e;y_=sy_-ph*26*e;d(x_,y_,F_[j%3],True);d(x_+1,y_,F_[(j+1)%3],True)
        elif k=='heviosso': # la foudre part de la hache et monte chercher le nuage
            x,y=pj(X.pointe);rng=np.random.RandomState(b*5+3);hf=min(1,(i-1)/3);top=max(1,sy_-68*e);nu=[(38,46,68),(66,80,110),(112,130,164)]
            for bx,br in((-9,4.4),(-2,5.6),(6,5),(12,3.6)):
                for yy in np.arange(-br,br*.6,.5):
                    for xx in np.arange(-br*1.4,br*1.4,.5):
                        if np.hypot(xx/1.4,yy)<br*hf:d(x+(bx+xx)*e-np.sin(b*np.pi/4)*e,top+(5+yy)*e,nu[2] if yy<-br*.4 else nu[1] if yy<br*.15 else nu[0],True)
            if i>=3 and b%4!=3:
                a,h=x,y-1
                for q in range(5):
                    a2=x+(rng.rand()*8-4)*e;h2=y-(y-top-6*e)*(q+1)/5
                    for u in np.linspace(0,1,16):d(a+(a2-a)*u,h+(h2-h)*u,Z[0],True);d(a+(a2-a)*u+1,h+(h2-h)*u,Z[1],True)
                    a,h=a2,h2
            for sg in(-1,1): # la case marquée : un cercle qui grésille au sol
                for a in np.linspace(0,np.pi,70):
                    if int(a*7+b)%3:d(sx_+np.cos(a)*18*e*hf,sy_+sg*np.sin(a)*4.2*e*hf,Z[1] if sg>0 else Z[2],True)
        elif k=='sakpata': # la terre respire : poussière d'ocre et grains qui montent
            hf=min(1,(i-1)/3);rng=np.random.RandomState(8)
            for r in(12,19,26):
                for a in np.linspace(0,2*np.pi,190):
                    if int(a*6+r+b*.75)%4>1:d(sx_+np.cos(a)*r*e*hf,sy_+np.sin(a)*r*.23*e*hf,Z[1] if r==19 else Z[2],True)
            for j in range(13): # le mil lève derrière lui
                x0=sx_+(-33+5.5*j+1.5*np.sin(j*2.7))*e;H=(30+13*abs(np.sin(j*1.9)))*e*min(1,max(0,(i-1-(j%3)*.4)/3));ba=np.sin(b*np.pi/4+j*.6)*1.6*e;ep_=11*e
                for q in np.arange(0,H,.5):
                    u=q/(H+.01);xx=x0+ba*u*u
                    if q>H-ep_ and H>12*e:
                        w_=1.7*e*np.sin(np.pi*min(1,(H-q)/ep_)*.92+.12)
                        for bb in np.arange(-w_,w_+.5,.5):d(xx+bb,sy_-q,(244,206,112) if (int(q/e*1.4)+int(bb/e*1.4+9))%2 else (188,120,44),True)
                    else:d(xx,sy_-q,(122,138,60) if u<.5 else (176,164,76),True)
                for sg,h_ in((1,.3),(-1,.45)):
                    for q in np.arange(0,6*e,.5):d(x0+ba*h_*h_+sg*q,sy_-H*h_-3.6*e*np.sin(q/(6*e)*2.6),(132,150,66),True)
            for j in range(26):
                a=rng.rand()*6.3+b*np.pi/10;ph=(rng.rand()+b/8)%1;r=(15+9*rng.rand())*e;x_,y_=sx_+np.cos(a)*r*(1-.35*ph),sy_-ph*40*e*hf+np.sin(a)*r*.2;c=Z[j%3]
                d(x_,y_,c,True);j%2 and d(x_+1,y_,c,True);j%4==0 and d(x_,y_+1,Z[2],True)
        elif k=='legba': # une grande porte sort de terre et se referme : la lumière passe encore dans la fente
            hf=min(1,(i-1)/3);x0=sx_+1*e;l=22*e;H=58*e*hf;g=(10.5+1.*np.sin(b*np.pi/4))*e;bo=[(54,26,20),(92,48,30),(134,78,44),(178,116,68)]
            for yy in np.arange(0,H+1):
                for a in np.arange(-l,l+1):
                    y_=yy/e;x_=a/e;cad=abs(a)>l-2.2*e or yy>H-3.4*e
                    if cad:c=bo[3] if (abs(a)>l-1.1*e and a<0) or yy>H-1.3*e else bo[1]
                    elif abs(a)<g:u_=abs(a)/g+.25*yy/H;c=(255,246,206) if u_<.5 else (252,222,140) if u_<.85 else (246,190,92)
                    else:
                        q=(abs(a)-g)/(l-2.2*e-g+.01);pa=(y_+(1-q)*3)%18;c=(250,198,96) if q<.12 else bo[1] if (pa<1.4 or q>.88 or q<.24) else bo[3] if (pa<2.4) else bo[2];lo=abs(q-.56)/.3+abs(pa-10)/5.
                        if lo<1:c=(214,160,70) if lo>.55 else bo[1]
                    d(x0+a,sy_-yy+2*e,c,True)
            for r in(3.,6.): # lueur au sol
                for a in np.linspace(0,2*np.pi,120):
                    if int(a*8+r+b)%3:d(x0+np.cos(a)*(l+r*e)*hf,sy_+2*e+np.sin(a)*(1.6+r*.4)*e,(250,198,96) if r<4 else Z[2],True)
            motes(14,x0,sy_,13,54)
        elif k=='mamiwata': # derrière elle se lève un immense miroir d'eau, cerclé d'or
            hf=min(1,(i-1)/3);x0,y0=sx_-1*e,sy_-38*e;R0=27*e*hf;w_=b*np.pi/4
            for yy in np.arange(-R0-8*e,R0+8*e):
                for xx in np.arange(-R0-8*e,R0+8*e):
                    q=np.hypot(xx,yy);a=np.arctan2(yy,xx)
                    if q<R0:
                        l=yy/(R0+.01)+.05*np.sin(xx/e*.5+w_);ec=abs(((xx-yy*.8)/e+8*np.sin(w_)*.4)+7)<1.6 or abs(((xx-yy*.8)/e)+1.5)<.7
                        c=(214,240,228) if ec and l<.55 else (118,194,182) if l<-.45 else (74,154,150) if l<.02 else (44,112,120) if l<.5 else (26,78,92)
                        if l>.1 and int((yy/e)*.55+np.sin(xx/e*.35+w_)*1.2)%4==0 and int(xx/e*.5+yy/e)%5<3:c=(92,172,166)
                        d(x0+xx,y0+yy,c,True)
                    elif q<R0+2.6*e*hf:d(x0+xx,y0+yy,(243,210,124) if q<R0+1.*e else (216,166,60) if yy<R0*.3 else (165,111,34),True)
                    elif hf==1:
                        k_=abs(((a*20/(2*np.pi))%1)-.5)*2;lg=(5.4 if int(np.floor(a*20/(2*np.pi)))%2==0 else 3.)*e
                        if q<R0+2.6*e+lg*max(0,k_*0+1-k_*1.25):d(x0+xx,y0+yy,(216,166,60) if q<R0+4*e else (243,210,124),True)
            for r in(17,25,32):
                for a in np.linspace(0,2*np.pi,220):
                    if int(a*5-b*.625+r)%4:d(sx_+np.cos(a)*r*e*hf,sy_+np.sin(a)*r*.2*e*hf,Z[1] if r==25 else Z[2],True)
            rng=np.random.RandomState(3)
            for j in range(16):ph=(rng.rand()+b/8)%1;a=(rng.rand()*2-1)*33;d(sx_+a*e,sy_-ph*52*e,Z[0],False if j%4==0 else True);d(sx_+a*e,sy_-ph*52*e+1,Z[1],True)
        elif k=='gu' and i>=4: # un cercle de fer autour de lui
            for h,r,o in((27,31,0),(21,29,np.pi)):
                a0=-b*np.pi/4+o
                for a in np.arange(0,2.5,.02):
                    y_=sy_-h*e+np.sin(a0+a)*r*.26*e;w_=1.7*(1-a/2.5)*e
                    for q in np.arange(0,max(.6,w_),.6):d(sx_+np.cos(a0+a)*r*e,y_+q,Z[0] if a<.7 else Z[1] if a<1.7 else Z[2],np.sin(a0+a)<0)
            rng=np.random.RandomState(b)
            for j in range(12):a=rng.rand()*6.3;r=(28+rng.rand()*8)*e;d(sx_+np.cos(a)*r,sy_-24*e+np.sin(a)*r*.3-rng.rand()*6*e,((255,214,150),(236,140,70))[j%2],True)
        elif k=='dan': # l'arc-en-ciel se lève derrière lui, plus grand que l'horizon
            hf=min(1,(i-1)/3);co=[(176,66,58),(204,126,60),(226,200,112),(84,158,104),(82,140,190),(134,96,168)];x0,y0=sx_+4*e,sy_+6*e
            for yy in range(sz):
                for xx in range(sz):
                    q=np.hypot(xx-x0,(yy-y0)*.74)/e;j=(47-q)/1.75
                    if not 0<=j<6 or yy>sy_-1:continue
                    if (np.pi-np.arctan2(y0-yy,xx-x0))/np.pi>hf:continue
                    u=min(1,(sy_-yy)/(13*e));c=co[int(j)];k_=26 if int((np.arctan2(y0-yy,xx-x0)*9+b*.5))%4==0 else 0
                    if u<1 and (xx*3+yy*5)%7/7>u:continue
                    d(xx,yy,tuple(min(255,v+k_) for v in c),True,225)
            motes(22,cx,sy_,40,62)
        elif k=='mawulisa': # le jour et la nuit tournent autour d'elle
            hf=min(1,(i-1)/3)
            for o,c1,c2 in((0,Z[0],Z[1]),(np.pi,(240,246,252),Z[2])):
                a0=b*np.pi/4+o
                for a in np.arange(0,2.7,.03):
                    if a>1.5 and int(a*12)%2:continue
                    d(sx_+np.cos(a0-a)*27*e*hf,sy_-22*e+np.sin(a0-a)*8*e*hf,c1 if a<.8 else c2,np.sin(a0-a)<0)
            rng=np.random.RandomState(5)
            for j in range(20):
                a=rng.rand()*2-1;ph=(rng.rand()+b/8)%1;x_,y_=sx_+a*27*e,sy_-ph*46*e*hf;c=Z[1] if a>0 else Z[2];d(x_,y_,Z[0],True)
                if j%3==0:[d(x_+p,y_+r,c,True) for p,r in((1,0),(-1,0),(0,1),(0,-1))]
            for r in(16,24):
                for a in np.linspace(0,2*np.pi,170):
                    if int(a*6+r)%3:d(sx_+np.cos(a)*r*e*hf,sy_+np.sin(a)*r*.23*e*hf,Z[1] if np.cos(a)>0 else Z[2],True)
        elif k=='horus':disque(cx,cy-3*e,[4,11][i-2] if i<4 else (17+1.5*np.sin(b*np.pi/4))*e);motes(9,cx,cy+22*e,24,42)
        elif k=='isis':
            if i>=4:
                for r,c in((29+np.sin(b*np.pi/4),Z[1]),(27+np.sin(b*np.pi/4),Z[2])):
                    for a in np.linspace(np.pi,2*np.pi,150):
                        if int(a*14+b)%5:d(sx_+np.cos(a)*r*e,sy_+np.sin(a)*r*1.35*e,c,True)
            motes(12,cx,sy_,27,40)
        elif k=='tano': # il chevauche la crue
            hf=min(1,(i-1)/3);B=R3('azur',1,2,3,4)
            for a in range(int(-27*e),int(23*e)):
                q=a/e;top=(5.5+1.2*np.sin(q*.5-b*np.pi/4)+15*np.exp(-((q+20)/5.5)**2)-max(0,q-14)*.55)*hf*e
                for y in range(int(max(0,top))+1):
                    u=top-y;c=(255,255,255) if u<1.2 else Z[1] if u<2.3*e else B[2] if int(q*.45+y*.6/e-b*.75)%3 else B[1];d(sx_+a,sy_-y+1,c,y>4.5*e)
            rng=np.random.RandomState(b)
            for j in range(int(10*hf)):d(sx_+(-24+rng.rand()*14)*e,sy_-(16+rng.rand()*12)*e,Z[j%2],True);d(sx_+(16+rng.rand()*8)*e,sy_-(4+rng.rand()*7)*e,Z[j%2],True)
        elif k=='yaa' and i>=3: # le Tabouret d'or descend du ciel
            x=cx-int(17*e);y=sy_-int(39*e)+int(round(np.sin(b*np.pi/4)*e))-(6 if i==3 else 0);l=int(6*e);G_=R3('or',1,2,3,4,5);ep=max(2,int(1.6*e))
            for a in range(-l,l+1):
                h=int(round((a/l)**2*2.4*e))
                for q in range(ep):d(x+a,y-h+q,G_[4] if q==0 else G_[2])
                for q in range(ep):d(x+a*.86,y+int(8*e)+q,G_[3] if q==0 else G_[1])
            for a in(-int(3.4*e),0,int(3.4*e)):
                for q in range(ep,int(8*e)):d(x+a,y+q,G_[3]);d(x+a+1,y+q,G_[1])
            for a in range(-l-1,l+2):
                for yy in range(y-int(4*e),y+int(8*e)+ep+1):
                    if 0<=x+a<sz and 0<=yy<sz and not im[yy,x+a,3] and any(0<=x+a+p<sz and 0<=yy+r<sz and im[yy+r,x+a+p,3]==255 for p,r in((1,0),(-1,0),(0,1),(0,-1))):d(x+a,yy,NO,True,254)
            for j in range(9):
                a=j*2*np.pi/9+b*np.pi/18;r=(11+(j+b)%2*1.5)*e;d(x+np.cos(a)*r,y+3*e+np.sin(a)*r,Z[1],True)
            motes(12,cx,sy_,20,44)
        elif k=='sasabonsam':
            rng=np.random.RandomState(7);F_=[(24,20,40),(38,34,58),(70,18,36)]
            for j in range(26): # brume de la forêt sous lui
                a=(rng.rand()*2-1)*24+3*np.sin(b*np.pi/4+j);h=rng.rand()*9;l=3+rng.rand()*5
                for q in np.arange(-l,l+1):d(sx_+(a+q)*e,sy_-h*e+1,F_[j%3],True,200 if j%2 else 235)
            for s_ in(X.mainp,X.main):
                x,y=pj(s_)
                for q in range(3,8):(q+b)%3 and d(x-q*e*1.3,y+(q%2),Z[1],True)
        elif k=='anansi': # sa toile, et le fil entre ses mains
            x0,y0=sx_,sy_-26*e;hf=min(1,(i-1)/3);S_=[(a*np.pi/6+.13) for a in range(12)]
            for a in S_:
                for q in np.arange(0,30*hf*e,.7):d(x0+np.cos(a)*q,y0+np.sin(a)*q*.92,Z[1] if int(q)%5 else Z[2],True,215)
            for r in(9,15,21,27):
                if r>30*hf:continue
                for a,a2 in zip(S_,S_[1:]+S_[:1]):
                    P0=A(np.cos(a),np.sin(a))*r*e;P1=A(np.cos(a2),np.sin(a2))*r*e
                    for u in np.linspace(0,1,int(r*e*.75)):q=(P0*(1-u)+P1*u)*(1-.14*np.sin(np.pi*u));d(x0+q[0],y0+q[1]*.92,Z[0] if (r//6+b)%4==0 else Z[1],True,235)
            a_,b2=pj(X.mainp),pj(X.main)
            for u in np.linspace(0,1,40):d(a_[0]*(1-u)+b2[0]*u,a_[1]*(1-u)+b2[1]*u+np.sin(np.pi*u)*(3+np.sin(b*np.pi/4))*e,Z[0] if int(u*12+b)%4 else Z[2])
        elif k=='asase': # la forêt sort de terre autour de sa main
            V1,V2,V3=R3('feuille',1,2,3);V4=R3('feuille',4)[0];T_=R3('bois',2,3);hf=[.25,.55,1][min(2,i-2)]
            for a in np.linspace(0,2*np.pi,170):
                for r in(25,16):d(sx_+np.cos(a)*r*e,sy_+np.sin(a)*r*.24*e,V3 if int(a*8+b)%3 else Z[0],True)
            for j,(x_,h_,R0) in enumerate(((-15,20,5.5),(-24,12,5.),(22,18,5.5),(30,10,4.5),(-8,7,3.),(15,6,3.))): # arbres : trois boules de feuillage, tronc évasé
                h=h_*hf*e;x=sx_+x_*e;w_=np.sin(b*np.pi/4+j)*.8*e;y0=sy_+(1 if j%2 else -1)
                Bl=[(0,-R0*.55,R0),(-R0*.75,R0*.15,R0*.72),(R0*.75,R0*.1,R0*.76)]
                m_=int(R0*2*e)+2;g=lambda X_,Y_:min(np.hypot(X_-bx*e*hf,Y_-by*e*hf)-br*e*hf for bx,by,br in Bl)
                for yy in range(-m_,m_+1):
                    for xx in range(-m_,m_+1):
                        q=g(xx,yy)
                        if q<0:
                            lum=(-yy+xx*.5)/(R0*e*hf)+(.35 if (xx*3+yy*5)%7==0 else 0);d(x+w_+xx,y0-h+yy,NO if q>-1 else V4 if lum>1.1 else V3 if lum>.35 else V2 if lum>-.35 else V1,True,254)
                for q in np.arange(0,h,.8):
                    l=(1.1 if q>2.5*e else 1.9)*e*max(.6,R0/5.5)*hf
                    for a in np.arange(-l,l+.9,.8):d(x+a+w_*(q/h)**2,y0-q,NO if abs(a)>l-.2 and q<0 else T_[1] if a>0 else T_[0],True)
            motes(8,cx,sy_,26,34)
        elif k=='shango': # l'orage au-dessus de lui, la foudre tombe sur la hache
            x,y=pj(X.pointe);x=int(round((x+pj(X.main)[0])/2));y-=int(4*e);rng=np.random.RandomState(b*7+i);ny=sy_-70*ech;hf=min(1,(i-1)/3);nu=[(34,30,58),(62,56,98),(104,98,150)]
            for bx,by,br in((-13,1,5),(-6,-1,6.5),(2,-2,7),(10,-.5,6),(16,1.5,4.2)):
                for yy in np.arange(-br,br*.65,.5):
                    for xx in np.arange(-br*1.3,br*1.3,.5):
                        q=np.hypot(xx/1.3,yy)
                        if q<br*hf:d(x+(bx+xx)*e+np.sin(b*np.pi/4)*e,ny+(by+yy)*e,nu[2] if yy<-br*.45 else nu[1] if yy<br*.2 else nu[0],True)
            if i>=3 and b not in(3,7):
                a,h=x+(rng.rand()*6-3)*e,ny+3*e;n=5
                for q in range(n):
                    a2=x+(rng.rand()*9-4.5)*e if q<n-1 else x;h2=h+(y-h)/(n-q)
                    for u in np.linspace(0,1,14):
                        for o in(0,1):d(a+(a2-a)*u+o,h+(h2-h)*u,Z[0])
                        d(a+(a2-a)*u-1,h+(h2-h)*u,Z[1],True);d(a+(a2-a)*u+2,h+(h2-h)*u,Z[2],True)
                    a,h=a2,h2
            for j in range(4):
                a=rng.rand()*6.3;r=8*e;x1,y1=x+np.cos(a)*4*e,y+4*e+np.sin(a)*4*e
                for q in range(3):
                    a+=rng.rand()-.5;x2,y2=x1+np.cos(a)*3.2*e,y1+np.sin(a)*3.2*e
                    for u in np.linspace(0,1,6):d(x1+(x2-x1)*u,y1+(y2-y1)*u,Z[1] if j%2 else Z[0])
                    x1,y1=x2,y2
            for sg in(-1,1):
                a,h=sx_+sg*7*e,sy_
                for q in range(4):
                    a2=a+sg*(2+rng.rand()*3)*e;h2=sy_-rng.rand()*5*e
                    for u in np.linspace(0,1,8):d(a+(a2-a)*u,h+(h2-h)*u,Z[1],True)
                    a,h=a2,h2
        elif k=='ogun' and hasattr(X,'choc'): # étincelles de la forge
            x,y=pj(X.choc);rng=np.random.RandomState(11);j=(b-3)%8;tx_,ty_=pj(X.C0) # rien sur le visage
            for q in range(22):
                a=-np.pi*(.08+.84*rng.rand());v_=(4+rng.rand()*7)*e;tt=j/2.6
                if j<6 and i>=4 and rng.rand()>j*.12:
                    px,py=x+np.cos(a)*v_*(.35+tt),y+np.sin(a)*v_*(.35+tt)+1.7*tt*tt*e
                    if py<sy_+2 and np.hypot(px-tx_,py-ty_)>9*e:d(px,py,Z[0] if j<2 else Z[1] if j<4 else Z[2]);j<3 and d(px-np.cos(a),py-np.sin(a),Z[1])
            if j==0 and i>=4:
                for q in range(2,int(8*e)):
                    for sx,sy in((1,0),(-1,0),(.7,-.7),(-.7,-.7),(0,-1)):d(x+sx*q,y+sy*q,Z[0] if q<5*e else Z[1])
            motes(4,x+9*e,y+4*e,8,16)
        elif k=='oshun': # la rivière d'or à ses pieds, le miroir brille comme un petit soleil
            for r,c in((15,Z[2]),(21,Z[1]),(26,Z[2])):
                r=(r+1.2*np.sin(b*np.pi/4+r))*e*min(1,(i-1)/3)
                for a in np.linspace(0,2*np.pi,200):
                    if int(a*5-b*.625+r)%4:d(sx_+np.cos(a)*r,sy_+np.sin(a)*r*.24,c,True)
            x,y=pj(X.pointe)
            for j in range(8):
                a=j*np.pi/4+b*np.pi/16
                for q in np.arange(5.5*e,(9 if (j+b)%2 else 7.2)*e):d(x+np.cos(a)*q,y+np.sin(a)*q,Z[0] if q<7*e else Z[1],True)
            rng=np.random.RandomState(4)
            for j in range(9): # gouttes de miel et d'eau
                a=rng.rand()*6.3+b*np.pi/4;h=((rng.rand()+b/8)%1);r=(16+rng.rand()*7)*e;q,w_=sx_+np.cos(a)*r,sy_-h*38*e+np.sin(a)*r*.2;c=Z[1] if j%3 else Z[2]
                d(q,w_,Z[0],np.sin(a)<0);d(q,w_+1,c,np.sin(a)<0);d(q+1,w_+1,c,np.sin(a)<0)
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
                if (not j or q>5) and not(k in TETES and np.hypot(x+sx*q*e-pj(X.C0)[0],y+sy*q*e-pj(X.C0)[1])<8.5*e):d(x+sx*q*e,y+sy*q*e,CR if q<5 else (240,92,61))
    return im
def cadre(a):
    global PIED_
    k,m,i=a[:3];sz,pied,ech=GR if len(a)>3 else(SZ,PIED,ECH);PIED_=pied;t=i/N if m in('repos','marche','pouvoir') else i/(N-1);C=FICHES[k];ech*=C.get('ech',1)
    parts,X=modele(pose(k,m,t),C);G_=rendu(parts,sz,ech,pied);im=pixels(G_,parts);pj=lambda v:(int(np.floor(pied[0]+v[0]*ech)),int(np.floor(pied[1]-v[1]*ech)))
    if k not in TETES:oeil(im,X,C,pj,k,m,t,ech);return effets(im,X,k,m,t,pj,ech)
    T=poser(im,G_['z'].reshape(sz,sz),X,pj,k,ech>1.2);av=im.copy();im=effets(im,X,k,m,t,pj,ech)
    for x,y in T:im[y,x]=av[y,x] # aucun effet ne passe sur le visage
    return im
