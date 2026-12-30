"""Moteur commun des marionnettes : un dessin de Flux découpé en membres, animé, puis réduit au style du jeu.
Cases de 160 px fins = 80 px de carte, pied en (72,136). Chaque Légende décrit son découpage et ses gestes (voir legba.py)."""
import os,math;import numpy as np,cv2;from PIL import Image;from scipy import ndimage as nd
D=os.path.dirname(os.path.abspath(__file__));CONTOUR=(18,12,20);C=160;K=8;PX,PY=72,136;NOIR=(14,8,12)
R=lambda a,p,dx=0,dy=0:(lambda c,s:np.array([[c,-s,p[0]-c*p[0]+s*p[1]+dx],[s,c,p[1]-s*p[0]-c*p[1]+dy],[0,0,1]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def cl(L,t):
    """valeurs clés (temps, valeur) reliées en douceur"""
    for(a,u),(b,v) in zip(L,L[1:]):
        if t<=b:
            e=(t-a)/(b-a);e=e*e*(3-2*e);return tuple(i+(j-i)*e for i,j in zip(u,v)) if isinstance(u,tuple) else u+(v-u)*e
    return L[-1][1]
POSE=dict(x=0,y=0,pen=0,tete=0,bP=0,aP=0,bL=0,aL=0,pP=(0,0,0),pL=(0,0,0),ond=0,ph=0,ty=0,v='calme',avant=0,wP=0,wL=0)
class Marionnette:
    def __init__(s,base,origine,haut_dessin,haut_carte,pied,joints,robe_y,sol=9999):
        """origine : coin du personnage dans l'image, toutes les coordonnées partent de là. haut_carte : taille en px de carte."""
        a=np.array(Image.open(f'{D}/{base}').convert('RGB')).astype(np.float32);bg=np.median(a[:6].reshape(-1,3),0);d=np.abs(a-bg).max(2);sat=a.max(2)-a.min(2)
        n0=np.arange(a.shape[0])[:,None]>sol+origine[1];z=(d<26)&(sat<14)|(n0&(sat<16)&(a.max(2)>95)) # sous « sol » : l'ombre portée part aussi
        l,n=nd.label(z);t=nd.sum(z,l,range(n+1));b=set(np.unique(np.concatenate([l[0],l[-1],l[:,0],l[:,-1]])))-{0};b|={i for i in range(1,n+1) if t[i]>600}
        s.src,s.f,s.o=a,np.isin(l,list(b)),origine;s.H,s.W=a.shape[:2];s.p={};s.J={k:s.pt(v) for k,v in joints.items()};s.ry=(robe_y[0]+origine[1],robe_y[1]);s.VIS={}
        E=haut_carte*2*K/haut_dessin;q=s.pt(pied);s.B=np.array([[E,0,PX*K-E*q[0]],[0,E,PY*K-E*q[1]],[0,0,1]])
    def pt(s,p):return(p[0]+s.o[0],p[1]+s.o[1])
    def poly(s,*pts):m=np.zeros((s.H,s.W),np.uint8);cv2.fillPoly(m,[np.array([s.pt(p) for p in pts],np.int32)],1);return m>0
    def morceau(s,m,a=None):
        a=s.src if a is None else a;v=m&~nd.binary_dilation(s.f);o=np.zeros((s.H,s.W,4),np.float32);o[...,3]=v;o[...,:3]=a*v[...,None];return o
    def os(s,a,b,e,c,ombre=None):
        """membre caché par un autre : un trait épais cerné, de la couleur de la peau"""
        o=np.zeros((s.H,s.W,4),np.float32);a,b=s.pt(a),s.pt(b)
        for w,k in((e+7,NOIR),(e,c)):t=np.zeros((s.H,s.W),np.uint8);cv2.line(t,a,b,1,w);o[t>0]=(*k,1)
        if ombre:t=np.zeros((s.H,s.W),np.uint8);h=e//3;cv2.line(t,(a[0]-h,a[1]),(b[0]-h,b[1]),1,e//3);o[t>0]=(*ombre,1)
        return o
    def sous(s,o,d):m=o[...,3]<.5;o[m]=d[m];return o # d remplit ce que o laisse vide
    def epaissit(s,o,zone,n):
        """grossit de n px les traits trop fins pour survivre à la réduction (tiges, points), avec leur propre couleur"""
        o=o.copy();v=(o[...,3]>.5)&zone;d,(iy,ix)=nd.distance_transform_edt(~v,return_indices=True);z=(d<=n)&(d>0)&(o[...,3]<.5);o[z]=o[iy[z],ix[z]];return o
    def points(s,o,zone,r,ecart,c=(252,246,236)):
        """garde lisibles les points blancs peints sur la peau : les mieux espacés sont agrandis"""
        v=(o[...,3]>.5)&zone&(o[...,:3].min(2)>150);l,n=nd.label(v);G=[]
        for y,x in nd.center_of_mass(v,l,range(1,n+1)):
            if all((y-b)**2+(x-a)**2>ecart**2 for b,a in G):G.append((y,x))
        Y,X=np.mgrid[0:s.H,0:s.W];o=o.copy()
        for y,x in G:o[((Y-y)**2+(X-x)**2<r*r)&(o[...,3]>.5)]=(*c,1)
        return o
    def peint(s,o,m,c):m=m&(o[...,3]<.5);o[m]=(*c,1);return o
    def visages(s,cle,masque,boite):
        x,y,n=boite;s.VIS['calme']=s.p['tete']
        for v in('douleur','pouvoir','effort'):
            f=f'{D}/{cle}_visage_{v}.png'
            if os.path.exists(f):b=s.src.copy();b[y:y+n,x:x+n]=np.array(Image.open(f).convert('RGB').resize((n,n),Image.LANCZOS)).astype(np.float32);s.VIS[v]=s.morceau(masque,b)
            else:s.VIS[v]=s.p['tete']
    def ondule(s,o,k,ph):
        y,x=np.mgrid[0:s.H,0:s.W].astype(np.float32);q=np.clip((y-s.ry[0])/s.ry[1],0,1);d=k*q**1.4+4*np.sin(ph+q*4)*q
        return cv2.remap(o,x-d.astype(np.float32),y,cv2.INTER_LINEAR)
    def corps(s,q):
        p={**POSE,**q};J=s.J;c=np.zeros((C*K,C*K,4),np.float32);G=s.B@R(0,(0,0),p['x'],p['y']);U=G@R(p['pen'],J['taille'],0,p['ty'])
        def pose(o,M):
            nonlocal c;w=cv2.warpAffine(o,M[:2],(C*K,C*K),flags=cv2.INTER_LINEAR);c=w+c*(1-w[...,3:])
        bl=U@R(p['bL'],J['EL']);bp=U@R(p['bP'],J['EP']);al,ap=bl@R(p['aL'],J['CL']),bp@R(p['aP'],J['CP'])
        arme=lambda c,M,j,w:pose(s.p[c],M@R(w,J[j])) if c in s.p else None # l'arme passe derrière les doigts
        loin=lambda:(pose(s.p['brasL'],bl),arme('armeL',al,'ML',p['wL']),pose(s.p['avL'],al))
        pres=lambda:(pose(s.p['brasP'],bp),pose(s.p['avP'],ap),arme('armeP',ap,'MP',p['wP']),pose(s.p['mainP'],ap)) if 'mainP' in s.p else (pose(s.p['brasP'],bp),arme('armeP',ap,'MP',p['wP']),pose(s.p['avP'],ap))
        if not p['avant']:loin()
        for o,k in(('piedL','pL'),('piedP','pP')):dx,dy,a=p[k];pose(p['pieces'][o] if o in p.get('pieces',{}) else s.p[o],s.B@R(a,J[k],dx+p['x'],dy))
        pose(s.p['buste'],U);pose(s.ondule(s.p['robe'],p['ond'],p['ph']),G)
        if p['avant']:loin()
        if 'cape' in s.p:pres();pose(s.p['cape'],U)
        pose(s.VIS[p['v']],U@R(p['tete'],J['cou']))
        if 'cape' not in s.p:pres()
        return c
    @staticmethod
    def reduit(c):r=c.reshape(C,K,C,K,4).mean((1,3));a=r[...,3];return r[...,:3]/np.maximum(a,.02)[...,None],a>.5
    def planche(s,pose,effets,sortie,couleurs=56,blanc=236):
        from concurrent.futures import ThreadPoolExecutor
        M=['repos','marche','attaque','pouvoir','touche'];Q=[pose(m,i) for m in M for i in range(12)]
        with ThreadPoolExecutor(2) as ex:P=list(ex.map(lambda q:s.reduit(s.corps(q)),Q))
        s.pal=Image.fromarray(np.clip(np.concatenate([c[a] for c,a in P[::3]]),0,255).astype(np.uint8)[None]).quantize(couleurs,Image.MEDIANCUT,kmeans=3)
        out=np.zeros((5*C,12*C,4),np.uint8)
        for n,(c,a) in enumerate(P):
            r,i=divmod(n,12);im=np.zeros((C,C,4),np.uint8);q={**POSE,**Q[n]};effets(im,q,M[r],i,0);o,a=s.finit(c,a,blanc);im[a]=o[a];effets(im,q,M[r],i,1);out[r*C:(r+1)*C,i*C:(i+1)*C]=im
        Image.fromarray(out).save(f'{D}/{sortie}',optimize=True)
    def finit(s,c,a,blanc=236):
        o=np.array(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).quantize(palette=s.pal,dither=0).convert('RGB')).astype(float)
        l=o.max(2,keepdims=True);mn=o.min(2,keepdims=True);o=np.where((l>170)&(l-mn<70),o*(170+(l-170)*(blanc-170)/85)/np.maximum(l,1),o) # seuls les blancs sont adoucis
        a=a&nd.binary_opening(a,np.ones((2,2)));v=nd.binary_dilation(a,iterations=2)&~a;o[v]=CONTOUR;return np.dstack([o,np.full((C,C),255)]).astype(np.uint8),a|v

# la marche humaine : angles mesurés de la hanche, du genou et de la cheville (en degrés) au fil d'un cycle, du talon posé (0) au talon posé (100)
_T=[0,10,20,30,40,50,60,70,80,90,100]
_HANCHE,_GENOU,_CHEVILLE=[25,22,14,5,-4,-10,-5,12,22,26,25],[4,13,14,8,4,9,36,62,52,18,4],[0,-6,3,8,11,5,-16,-8,0,1,0]
def foulee(i,l1,l2,amp=1,h=44,talon=16,bout=58):
    """image i sur 12 : la jambe proche pose le talon à l'image 0, la lointaine à l'image 6. Rend la descente du bassin, puis pour chaque jambe
    (genou, cheville) comptés depuis la hanche et l'angle du pied. Le bassin suit la jambe d'appui : le pied posé touche toujours le sol."""
    from scipy.interpolate import CubicSpline
    f=[CubicSpline(_T,L,bc_type='periodic') for L in(_HANCHE,_GENOU,_CHEVILLE)]
    def une(c):
        a,k,e=(float(g(c%100)) for g in f);a*=amp;k*=.35+.65*amp if amp<1 else amp;p=a-k+e;p=p*(.62 if p<0 else .5);u,v,q=map(math.radians,(a,a-k,p))
        G=(l1*math.sin(u),l1*math.cos(u));A=(G[0]+l2*math.sin(v),G[1]+l2*math.cos(v));return G,A,-p,A[1]+h*math.cos(q)+max(talon*math.sin(q),-bout*math.sin(q))
    P,L=une(i*100/12),une(i*100/12+50);d=l1+l2+h-max(P[3],L[3]);return d,P[:3],L[:3]

def pieds(i,c,xP,xL,amp,l1=108,l2=122):
    """la même marche pour une robe longue : seuls les pieds se voient. c : milieu du corps, xP et xL : chevilles du dessin. Rend pP, pL et la descente du bassin"""
    d,P,L=foulee(i,l1,l2,amp);v=lambda q,x,k:(c+k+q[1][0]-x,q[1][1]+d-l1-l2,q[2]);return v(P,xP,-5),v(L,xL,5),d

def eclat(im,x,y,c,n=2):
    x,y=int(x),int(y)
    if 0<=x<C-n and 0<=y<C-n:im[y:y+n,x:x+n]=(*c,255)
yy,xx=np.mgrid[0:C,0:C]
