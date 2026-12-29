"""Maquette du pouvoir « Miroir » de Mami Wata : elle copie le pouvoir de Shango. pouvoir_mamiwata.py pouvoir_fond.png sortie.gif controle.png"""
import mamiwata as mm;from scene import *
EAU,CLAIR,ECUME,NUIT=(np.array(c,float) for c in((44,122,192),(112,204,236),(232,250,255),(10,26,60)))
SH=np.array(Image.open('shango_en_jeu.png').convert('RGBA')).astype(float);sh=lambda r,i:SH[r*80:r*80+80,i%12*80:i%12*80+80]
_m=mm.m.p['avL'][56:172,426:510];_g=mm.m.verre[56:172,426:510];MH,MW=214,155
_b=cv2.GaussianBlur(cv2.resize(_m,(MW,MH),interpolation=cv2.INTER_CUBIC),(0,0),1.6);MI=_b.copy();MI[...,:3]=np.round(np.clip(_b[...,:3]/np.maximum(_b[...,3:],.2)*1.06,0,255)/22)*22;GL=cv2.GaussianBlur(cv2.resize(_g.astype(np.float32),(MW,MH)),(0,0),1.6)>.5;GL=nd.binary_dilation(GL,iterations=2);MM=(MI[...,3]>.5)|GL
def double(o,k=1.):
    """copie faite d'eau : la forme de la Légende, en tons d'eau, bord lumineux"""
    if k!=1:o=cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST)
    a=o[...,3]>120;l=(o[...,:3].max(2)*.6+o[...,:3].mean(2)*.4)/255;r=np.zeros(a.shape+(3,))
    for v,c in zip((0,.2,.34,.5,.7),((22,62,128),(40,104,178),(74,156,212),(140,214,240),(236,252,255))):r[l>=v]=c
    b=a&~nd.binary_erosion(a);r[b]=(196,240,255);return r,a
def pose_a(im,r,a,x,bas,f=1.,coupe=None):
    h,w=a.shape;x0,y0=int(round(x-w/2)),int(round(bas-h));yy,xx=np.nonzero(a);Y_,X_=yy+y0,xx+x0;k=(Y_>=0)&(Y_<H)&(X_>=0)&(X_<W)
    if coupe is not None:k[k]&=coupe[Y_[k],X_[k]]
    im[Y_[k],X_[k]]=im[Y_[k],X_[k]]*(1-f)+r[yy[k],xx[k]]*f
def eclair(im,x0,y0,x1,y1,g,l):
    rs=np.random.RandomState(g);n=9;P=[(x0+(x1-x0)*k/n+(rs.rand()-.5)*34*(0<k<n),y0+(y1-y0)*k/n) for k in range(n+1)];q=np.zeros((H,W),np.uint8);cv2.polylines(q,[np.array(P,np.int32)],False,1,1)
    for _ in range(2):k=rs.randint(3,7);a=P[k];cv2.polylines(q,[np.array([a,(a[0]+rs.randint(-34,34),a[1]+22),(a[0]+rs.randint(-46,46),a[1]+44)],np.int32)],False,1,1)
    d=nd.distance_transform_edt(q==0);lum(im,palier(np.clip(1-d/(l*5),0,1)*.6),CLAIR);im[d<l]=EAU*.6+CLAIR*.4;im[d<l*.55]=ECUME
base=mm.pose('repos',0);G_=dict(y=-18,pen=-3,tete=-7,bL=-40,aL=18,bP=76,aP=62,wa=8,ch=24,v='pouvoir');palette(mm.m,[base,{**G_,'ph':1}]);N=78;AX,AY=328,239;SX,SY=72,239
def image(i):
    t=i/20;im=FD.copy();n=lis(0,.5,t)*(1-lis(3.4,3.75,t));im+=(NUIT-im)*(.62*n)
    # reflets d'eau sur toute la carte, comme au fond d'une lagune
    c=np.sin(X/17+t*2.2+np.sin(Y/13+t*1.4)*1.6)+np.sin(Y/12-t*1.8+np.sin(X/19-t)*1.7);lum(im,(np.abs(c)<.13)*.2*n,CLAIR)
    ouv=lis(.05,.7,t)*(1-lis(3.35,3.7,t));e=np.hypot((X-CX)/(30+118*ouv),(Y-CY+3)/(9+44*ouv))
    z=e<1;im[z]=im[z]*.25+(EAU*(1-.25*n))*.75;o=((e*9-t*3)%1)<.17;im[z&o]=CLAIR*.85;im[(e<1)&(e>.965)]=ECUME
    k=lis(.45,1.15,t)*(1-lis(3.05,3.5,t));x0,yb=CX-MW//2,CY-2
    halo(im,CX,CY-115,200,CLAIR,.5*k)
    if k>0: # le miroir géant monte des eaux
        rayons(im,CX,CY-120,9,t*.35,CLAIR,.42*k,260);y0=int(yb-MH*k);hh=min(MH,H-y0,int(MH*k));s=max(0,-y0);yy,xx=np.nonzero(MM[s:hh]);v=GL[s:hh][yy,xx];Y_,X_=yy+y0+s,xx+x0
        g=yy+s;on=np.sin(g/7.+t*5+np.sin(xx/16+t*2)*1.5);col=np.outer(1-g/MH,(60,150,210))+np.outer(g/MH,(16,54,120));col[on>.86]=(120,206,236);col[(np.abs((xx-MW/2)+(g-MH/2)*.6+20)<7)]=(150,216,240)
        im[Y_[~v],X_[~v]]=MI[s:hh][yy,xx][~v,:3];im[Y_[v],X_[v]]=col[v];cp=np.zeros((H,W),bool);cp[Y_[v],X_[v]]=True
        # l'image de Shango apparaît dans la glace, puis en sort
        r=lis(1.1,1.45,t);s_=lis(1.75,2.15,t)
        if r>0 and s_==0:q,a=double(sh(0,i//2),1.6);fl=lis(1.1,1.5,t);pose_a(im,q,a,CX+4*math.sin(t*9)*(1-fl),yb-MH*k+150,fl*.95,cp)
        for j in range(22): # l'eau ruisselle du cadre
            h=(j*37+i*9)%int(MH*k+1);u=CX+(1 if j%2 else -1)*(MW/2*math.sqrt(max(0,1-((h-MH*k*.5)/(MH*.53))**2))-3);carre(im,u,yb-MH*k+h,2+j%2,ECUME if j%3 else CLAIR)
        f=max(0,1-abs(t-1.76)/.1)
        if f:lum(im,cp*.8*f,ECUME)
    q=lis(1.0,1.2,t)*(1-lis(1.6,1.8,t)) # lien entre la vraie Légende et la glace
    if q>0:
        halo(im,SX,SY-44,52,CLAIR,.75*q)
        for j in range(26):u=((j/26)+t*.9)%1;x=SX+(CX-60-SX)*u;y=SY-50-60*math.sin(u*2.2)-20*u;carre(im,x,y,4-int(2*u),ECUME if j%3 else CLAIR)
    L=lis(.1,.65,t)*(1-lis(3.3,3.65,t));p=entre({**base,'ph':t*4.2,'wa':5.5,'ch':11},{**G_,'ph':t*4.2,'y':-18-5*math.sin(t*4)},L);p['v']='pouvoir' if .35<t<3.45 else 'calme';perso(im,mm.m,p)
    g=mm.m.miroir
    if L>.5:gx,gy=CX-72+g[0],CY-136+g[1];w=12+4*math.sin(t*12);lum(im,((np.abs(X-gx)+np.abs(Y-gy)*3<w)|(np.abs(X-gx)*3+np.abs(Y-gy)<w))*1.,ECUME)
    vie=lis(1.75,2.15,t);fin=lis(3.0,3.4,t)
    if vie>0 and fin<1: # le double d'eau
        x=CX+(272-CX)*vie;y=154+(CY-154)*vie-26*math.sin(math.pi*vie);frappe=t>=2.2;o=sh(2,min(11,int((t-2.2)*13))) if frappe else sh(1,i//2);r,a=double(o,1.6+.4*vie);r=r.copy();a=a.copy()
        im_=np.hypot((X-x)/38,(Y-y+2)/12);v=(im_<1)&((im_*3-t*4)%1<.4);im[v]=CLAIR
        if fin>0:h=a.shape[0];rr=np.random.RandomState(3).rand(h//4+1,h//4+1).repeat(4,0).repeat(4,1)[:h,:h];a&=rr>fin
        pose_a(im,r,a,x,y+20,.93)
        for j in range(16):
            u=((j*.37+t*1.7)%1);carre(im,x+(j*29%64)-32,y-u*96*(1 if fin==0 else .5)+(fin*60),3,ECUME if j%2 else CLAIR)
    for a_,s_ in((2.42,3),(2.56,8),(2.72,5)): # la foudre de Shango, rendue en eau
        d=t-a_
        if 0<=d<.13:eclair(im,AX+(s_-5)*6,0,AX,AY-6,s_*7+i,7-int(d*30));im+=(ECUME-im)*(.4*(1-d/.13))
    if 2.42<=t<3.1:
        z=(t-2.42)/.68;e=np.hypot((X-AX)/(16+62*z),(Y-AY)/(6+24*z));lum(im,((e<1)&(e>.84))*(1-z),ECUME)
        for j in range(22):u=(j*17%22)/22;b=-math.pi*(.12+.76*u);h=(50+60*(j%3))*z;carre(im,AX+math.cos(b)*h,AY-10+math.sin(b)*h*1.1+110*z*z,4-int(2*z),(ECUME,CLAIR,EAU)[j%3])
    return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':ecrit(image,N,'Miroir : copie le pouvoir d\'une Légende proche',(150,220,244),sys.argv[2],sys.argv[3],(7,14,21,27,33,37,41,45,49,52,57,66),(10,24,33,44,50,75))
