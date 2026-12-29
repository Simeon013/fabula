"""Moteur : volumes 3D (distances signées) -> pixel art. Repère écran : x droite, y haut, z vers le spectateur."""
import numpy as np
A=lambda *v:np.array(v,float)
def hexa(s):return [tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in s.split()]
RAMPES={'magenta':'260a22 4f1238 86204f b8355f dc5f74 f7a08c','lame':'3a140c 7a3315 bf5f22 ea9440 ffc780 fff0cf','mer':'0d1f4a 1b3f86 2c6cc0 5a9fe2 9fd0f7 e9f8ff','argent':'2c3350 525c80 8993b0 bcc5d6 e4eaf2 ffffff','cuir':'1f0e0c 3e1c14 6a3220 95502f bd7446 e0a472','cuivre':'2c1410 5a2b1c 8a4629 b0643c cb8453 e6ad7c','brun':'280f12 4e2520 743c2c 95533a b4714a d59a6b','sombre':'1d0c0e 3c1c19 5a2d23 78402e 965941 b77c57','raphia':'0b1814 13271c 1e3d27 2f5a34 4a7a3e 7da25a','fer':'14161d 2b303b 4a525f 6f7884 a3adb5 e4eaec','drap':'2a0a16 510f22 7e1724 a8232a cf3d31 ef7a50','creme':'3f3a48 6d6470 a2968f cfc0a8 eadcc0 fbf4e2','orfin':'3a1c0c 6d3e12 a56c1c d69a34 f0c65e fdebaa',
# sombre -> clair, la teinte tourne (ombres froides, lumières chaudes)
'peau':'3d1522 6b2a28 9a432b c56634 e58f4b fbc27c',
'or':'43200f 85451a c4761b eeac29 ffdc62 fff8cc',
'lin':'494567 7b7798 b0abc0 dcd5d1 f7efdd ffffff',
'lapis':'10102f 1a2059 23388b 2e5bc2 4b90e8 9bd4fa',
'turq':'0b2c3d 10515a 168274 2bb591 68e0ae c8fad9',
'rouge':'340a22 640f2b 9b1a2d d03030 f05c3d ff9f66',
'nuit':'0e0c1b 191831 28294d 3c4472 5b6fa2 95add2',
'bois':'1a0f22 381c2b 5f3233 8d5340 ba8058 e0b07f',
'bec':'5a2a10 a35a16 e09a22 ffc93c ffe98a fffbe0',
'ebene':'110d1d 1f1a33 353052 545083 8683b4 c3c6e4',
'sang':'300a1c 5c152a 932633 c43d36 e96a4a ffae7c','acier':'20222f 3f4458 6b7389 9fa9b8 d5dde0 ffffff',
'fauve':'4a1f1a 81401f bb6c2b e5a042 f9cd74 fff0bb','croco':'0c2422 164a3a 247850 4ca552 90cd62 dcf0a0',
'ventre':'4b4a2c 7d7a3e b0a855 dccf7a f4eaa6 fffbdc','vert':'0f2a2c 1c4f43 33805a 5caf6c 98d68a d8f5b8',
'cacao':'2a0f1a 4b1d22 74342a a04d33 cc7443 f0a972','violet':'180a2c 2f1252 4f1f7a 742fa2 9d4cc6 cf8be8','ocre':'4a1f12 86400f bd6d14 e39a26 f6c44e fde595','feuille':'10291f 1c4a2a 2f7033 4d9a3c 7fc24e bfe684','suie':'0a0d14 12181f 1d2a30 2e4245 4c6863 86a493',
'membrane':'240a18 4c1424 7a2430 a63d35 d2683f f2a566','palme':'2c3114 566020 8d9330 c2bd4d eae086 fefacb',
'voile':'5e3b2c 9c7040 cfa662 ecd394 fbeec4 ffffff','palmier':'0c231d 14392a 1f5a33 348044 5cad54 a5d67c',
'azur':'0c2a4a 12507c 1a80ac 2fb3cf 74dfe0 d2faf0','noir':'0a0812 0f0c1a 171426 221e38 322d50 4a4470'}
# teints : un par Légende (les deux mêmes bruns pour tous donnaient un air de famille)
TEINTS={'p_shango':'210e0e 48201a 6b3021 87422b a35a3a c07c55','p_ogun':'160b0d 2e1718 47251f 5e3528 764837 936350','p_oshun':'2a120f 54281d 7a3f2d 99553a b26f4b cf9668','p_yaa':'26110f 4c251d 6e3b29 885038 a0694c bd8a69',
'p_asase':'1e0f0c 40231a 5c3524 774a31 916243 b08464','p_tano':'180d12 351d22 4e2d2e 673f3a 80544a 9f7465','p_anansi':'2c1510 5c3020 854c2d a2643b b97f52 d3a47a','p_isis':'2e170f 5e351f 865230 a36c40 b98655 d3aa7c',
'p_heviosso':'120e13 2b2329 463b40 625457 82716f ab9890','p_sakpata':'0d080a 20140f 382217 503222 6c4731 916650','p_legba':'200b08 441a12 6e2c1c 933f28 b45a3a d68a5e','p_mami':'2a120e 58291c 804028 a45a36 c07a4c daa678','p_gu':'0c0a0e 1f1a1f 352c30 4f4242 6f5d58 a08a7e','p_mawu':'241210 4c261e 6e3a2a 8e5238 aa6e4c ca9670',
'p_oya':'291112 502325 6a322c 7e4133 90533a a8643f','p_yemoja':'3b1014 531e22 763026 8d412e a95a38 c67d52','p_ochosi':'1c0c10 42171d 5b2622 6f3228 81452d 98583a','p_esu':'220e0e 471a1f 64261f 7a321d 904524 ad6135'}
# étoffes d'Oya, Yemoja, Èṣù et Ochosi : couleurs relevées sur leurs premières planches
TISSUS={'o_rose':'2c072a 4b1244 73194f a11e4d b5344f cf5a50','o_prune':'1a0812 2c0a2a 3f0e3e 56164b 6b1c54 852056','o_cuivre':'5a2420 8a3d2c b8552f e0803f f4b873 fcefd2','o_tresse':'050405 0f0d10 1f1b20 332e33 4e4746 625957',
'y_mer':'0f1c3c 1a3269 284c88 3574b7 42a4d9 7fd5f5','y_ecume':'4f6b97 8094b4 b2cae0 dfeff7 f5fbfa ffffff','m_or':'3a1e0e 6b3d14 a56f22 d8a63c f3d27c fff3c8','m_lagon':'082a36 0f4a58 1a7480 35a29e 78cfbc cdf2de','m_ventre':'4a4a34 7a7a50 aaa86e d2cc92 ede6b8 fbf8de','m_corail':'3c0f1e 6e1f30 a23a40 cb5f52 e68f74 f8c8a4','m_rose':'5a2434 8c4048 bc6a62 dc9684 f0c0a8 fde4d0','m_nacre':'5c5468 8a8092 b8aeb6 dcd2d0 f4ece2 ffffff','m_cheveu':'07060a 110f17 1e1a26 322a38 4c4050 74626c','m_etole':'0e2c40 1d5068 338098 62b2be a2dcd8 e2f8ee',
'm_belier':'100c12 1f191f 332a30 4c4044 6b5c5c 93827c','m_corne':'3a2212 6a431e a0702e cfa04e ecca80 fdf0c4','m_indigo':'0b0f2a 141c48 22307a 3450a8 5a80cc 9cbce8','m_blanc':'5a6080 8a92ae b9c0d0 e2e3e4 f8f3e6 ffffff','m_braise':'6a1c10 a8381a e06a24 ffa03c ffd06a fff2b8','m_fer':'0d0d13 1c1c25 30323e 4c505c 757b85 b4bbc0','m_rouge':'2a0810 550f1a 8a1c22 b8322c d85c44 f29a74','m_raphia':'32200e 66431a a07228 cf9e40 ecc970 fdf0b4','m_pourpre':'180a26 311550 50267e 7440a8 9c6cc8 ccaae6','m_paille':'3c260e 74501e ae7f34 daac54 f2d38a fff4c8',
'v_orage':'141a26 242f44 3a4a66 566a88 8298b2 b9c9d8','v_paille':'3a2614 6a4a22 987033 c29a4c e0c27a f5e6b4','v_terre':'2a120c 4c2415 733a1e 97552c b87844 d8a472','v_mauve':'1a1026 33204a 50346e 6f4c90 9470b2 bfa2d4','v_ecaille':'08211f 0f3d38 1b5f55 2f8673 5ab093 a6dcc0','v_corail':'3a1220 682034 973c48 bf5f5c dc8b78 f2bda2',
'v_rouille':'26100c 4a2014 78361c a25228 c67a40 e6ae74','v_nuit':'0d1024 1a2042 2a3464 3f5088 6679b0 a3b4d8','v_soleil':'4a2c10 7c5018 b07f2a d6ab4a efd27e fcf0be','d_rouge':'2c0c14 541620 82262c aa4038 cc6a50 ecaa84','d_orange':'34160c 642e14 965020 be7632 dca056 f4d090','d_or':'342608 624a14 947426 bc9c3c dcc266 f6e8a8','d_vert':'0c2418 18442a 2a6a40 46905a 78b680 badeb0','d_bleu':'0c1c34 183860 28588e 447eb4 74a8d2 b6d8ee','d_violet':'1c102e 382050 583678 7a549c a27ec0 d2b6e2','h_bleu':'121b2c 1d2f4a 2a4a6c 376283 4c8397 74a5b0','e_rouge':'2a0c16 4f0b1f 710b1e 931720 b52a26 cf4a35','e_noir':'08070b 11111a 1b1d28 282d35 3e4647 5c666c'}
import colorsys
def sobre(c): # les étoffes vives perdent un peu d'éclat ; les tons éteints ne bougent pas
    h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c]);k=s*v;return tuple(int(round(255*x)) for x in colorsys.hsv_to_rgb(h,s*(1-.14*min(1,k*1.5)),v*(1-.15*min(1,k*1.5)-.04*v)))
RAMPES={k:hexa(v) if k in('orfin','voile') else [sobre(c) for c in hexa(v)] for k,v in RAMPES.items()};RAMPES.update({k:hexa(v) for k,v in {**TEINTS,**TISSUS}.items()});MATS=list(RAMPES);MI={k:i for i,k in enumerate(MATS)}
PAL=np.array([RAMPES[k] for k in MATS],np.uint8)
def norme(v):return v/(np.linalg.norm(v)+1e-9)
def rx(a):c,s=np.cos(a),np.sin(a);return A(1,0,0,0,c,-s,0,s,c).reshape(3,3)
def ry(a): # avant (1,0,0) -> (c,0,s)
    c,s=np.cos(a),np.sin(a);return A(c,0,-s,0,1,0,s,0,c).reshape(3,3)
def rz(a):c,s=np.cos(a),np.sin(a);return A(c,-s,0,s,c,0,0,0,1).reshape(3,3)
def cone(p,a,b,r1,r2):
    pa=p-a;ba=b-a;h=np.clip(pa@ba/(ba@ba+1e-9),0,1);d=pa-h[:,None]*ba
    return np.sqrt((d*d).sum(1))-(r1+(r2-r1)*h),h
def ell(p,c,R,r):
    q=(p-c)@R;k0=np.sqrt(((q/r)**2).sum(1));k1=np.sqrt(((q/(r*r))**2).sum(1))+1e-9
    return np.where(k0<.02,-min(r),k0*(k0-1)/k1)
def tri(p,a,b,c,e): # triangle d'épaisseur e (membranes)
    ba,cb,ac=b-a,c-b,a-c;pa,pb,pc=p-a,p-b,p-c;n=np.cross(ba,ac);dd=lambda v:(v*v).sum(1)
    s=np.sign(pa@np.cross(ba,n))+np.sign(pb@np.cross(cb,n))+np.sign(pc@np.cross(ac,n));g=lambda q,v:dd(np.clip(q@v/(v@v+1e-9),0,1)[:,None]*v-q)
    return np.sqrt(np.where(s<2,np.minimum(np.minimum(g(pa,ba),g(pb,cb)),g(pc,ac)),(pa@n)**2/(n@n+1e-9)))-e
def boite(p,c,R,h,r=.25):
    q=np.abs((p-c)@R)-(np.array(h)-r);return np.sqrt((np.maximum(q,0)**2).sum(1))+np.minimum(q.max(1),0)-r
def smin(a,b,k):
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
class Part:
    def __init__(s,f,mat,z=0,ligne=1):s.f,s.mat,s.dv,s.ligne=f,mat,z,ligne   # f(p)->d ; mat(p)->(indices, décalage de valeur)
def fixe(m,dv=0.):return lambda p:(np.full(len(p),MI[m]),np.full(len(p),dv))
def scene(parts,p,qui=False):
    D=np.stack([q.f(p) for q in parts]);return (D.min(0),D.argmin(0)) if qui else D.min(0)
L1=norme(A(.35,.85,.55));L2=norme(A(-.8,.25,-.15))
def rendu(parts,sz,ech,pied,ss=4):
    """sz : côté en pixels ; ech : pixels par unité ; pied=(x,y) du sol dans l'image. Rend mat, valeur, partie, profondeur par pixel."""
    n=sz*ss;xs=((np.arange(n)+.5)/ss-pied[0])/ech;ys=(pied[1]-(np.arange(n)+.5)/ss)/ech
    X,Y=np.meshgrid(xs,ys);o=np.stack([X.ravel(),Y.ravel(),np.full(n*n,45.)],1)
    t=np.zeros(n*n);act=np.arange(n*n);hit=np.zeros(n*n,bool)
    for _ in range(70):
        p=o[act].copy();p[:,2]-=t[act];d=scene(parts,p)
        h=d<.03;hit[act[h]]=True;t[act]+=np.maximum(d,.02)*.85
        act=act[(~h)&(t[act]<90)]
        if not len(act):break
    ix=np.flatnonzero(hit);p=o[ix].copy();p[:,2]-=t[ix]
    _,q=scene(parts,p,True);e=.08;N=np.zeros_like(p);mat=np.zeros(len(ix),int);dv=np.zeros(len(ix))
    for k in range(len(parts)):
        m=q==k
        if not m.any():continue
        f=parts[k].f;pp=p[m];N[m]=np.stack([f(pp+e*np.eye(3)[i])-f(pp-e*np.eye(3)[i]) for i in range(3)],1)
        mat[m],dv[m]=parts[k].mat(pp);dv[m]+=parts[k].dv
    N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    ao=np.clip(scene(parts,p+N*1.6)/1.6,0,1)*.6+np.clip(scene(parts,p+N*3.5)/3.5,0,1)*.4
    s=p+N*.3;omb=np.ones(len(p))
    for a in(1.,2.2,4.,7.):omb=np.minimum(omb,np.clip(scene(parts,s+L1*a)/(a*.35)+.15,0,1))
    k=np.clip(N@L1,-.3,1);v=.23+.6*np.maximum(k,0)*(.62+.38*omb)+.2*ao+.12*np.maximum(N[:,1],0)+.22*np.maximum(N@L2,0)**2+dv
    # vote par pixel
    px=(ix//n)//ss*sz+(ix%n)//ss;G=dict(mat=np.full(sz*sz,-1),v=np.zeros(sz*sz),q=np.full(sz*sz,-1),z=np.full(sz*sz,-99.))
    cnt=np.bincount(px,minlength=sz*sz);code=q*128+mat;ordre=np.lexsort((code,px));pxs=px[ordre];cs=code[ordre]
    deb=np.flatnonzero(np.r_[True,(pxs[1:]!=pxs[:-1])|(cs[1:]!=cs[:-1])]);fin=np.r_[deb[1:],len(pxs)]
    best={}
    sv=np.add.reduceat(v[ordre],deb);szp=np.add.reduceat(p[ordre,2],deb);nb=fin-deb
    bonus={MI['or']:1.25,MI['bec']:1.3,MI['lin']:1.1}
    for a,c,w,zz,nn in zip(pxs[deb],cs[deb],sv,szp,nb):
        if cnt[a]<ss*ss*.45:continue
        sc=nn*bonus.get(c%128,1)
        if a not in best or sc>best[a][0]:best[a]=(sc,c,w/nn,zz/nn)
    for a,(_,c,w,zz) in best.items():G['mat'][a]=c%128;G['q'][a]=c//128;G['v'][a]=w;G['z'][a]=zz
    return {k:x.reshape(sz,sz) for k,x in G.items()}
SEUILS=np.array([.31,.47,.64,.82,.98])
def pixels(G,parts,contour=(13,8,18)):
    m,v,q,z=G['mat'],G['v'],G['q'],G['z'];sz=len(m);ok=m>=0
    r=np.digitize(v,SEUILS)
    # nettoyage : un pixel isolé prend la valeur de ses voisins du même matériau
    for _ in range(2):
        r2=r.copy()
        for y,x in zip(*np.nonzero(ok)):
            w=[r[b,a] for b,a in((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if 0<=b<sz and 0<=a<sz and m[b,a]==m[y,x] and q[b,a]==q[y,x]]
            if len(w)>=3 and all(k!=r[y,x] for k in w):r2[y,x]=int(np.median(w))
        r=r2
    # séparation des volumes : ce qui passe derrière s'assombrit
    r2=r.copy()
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        zz=np.roll(z,(dy,dx),(0,1));qq=np.roll(q,(dy,dx),(0,1));oo=np.roll(ok,(dy,dx),(0,1))
        s=ok&oo&(qq!=q)&(zz-z>1.3);r2[s]=np.minimum(r2[s],np.maximum(r[s]-2,0))
    r=r2;im=np.zeros((sz,sz,4),np.uint8);im[ok,:3]=PAL[m[ok],r[ok]];im[ok,3]=255
    b=np.zeros_like(ok)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):b|=np.roll(ok,(dy,dx),(0,1))
    b&=~ok;im[b]=(*contour,255);return im
