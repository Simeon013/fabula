"""Fabrique les GIF d'animation des Légendes à partir des planches du jeu (<clé>/m.png).
Usage : python3 tools/gifs.py [clé…]   -> docs/gifs/<clé>.gif et docs/gifs/pantheon-<nom>.gif (20 s environ pour tout)
À relancer quand une planche change. Ochosi n'a pas encore de pouvoir ni de touché dessinés : ils sont absents de son GIF."""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent.parent;S=R/'docs/gifs'
MV=['repos','marche','attaque','pouvoir','touche'];LIB=['Repos','Marche','Attaque','Pouvoir','Touché']
# images jouées et durée d'une image (ms), comme dans le jeu
SUITE=[(0,12,130),(1,24,70),(2,12,80),(3,20,80),(4,12,60)]
PAN={'orishas':('Orishas',['shango','ogun','oshun','oya','yemoja','esu','ochosi']),'akan':('Akan',['tano','yaa','sasabonsam','anansi','asase']),'egypte':('Égypte',['horus','isis','osiris','seth','anubis','sekhmet','sobek'])}
NOM=dict(shango='Shango',ogun='Ogun',oshun='Oshun',oya='Oya',yemoja='Yemoja',esu='Èṣù',ochosi='Ochosi',tano='Tano',yaa='Yaa Asantewaa',sasabonsam='Sasabonsam',anansi='Anansi',asase='Asase Yaa',horus='Horus',isis='Isis',osiris='Osiris',seth='Seth',anubis='Anubis',sekhmet='Sekhmet',sobek='Sobek')
# planches PixelLab (9 images) : pied, côté, ordre du repos ; les autres sont sculptées (12 images)
PL=dict(oya=((26,46),53,list(range(9)),5),yemoja=((26,45),53,list(range(9)),5),esu=((29,49),58,[0,1,2,3,4,4,3,2,1],5),ochosi=((29,49),58,[0,1,2,3,4,3,2,1],3))
FOND=(42,32,27);BORD=(13,9,7);SOL=(69,54,44);PRE=(92,130,82);PRE2=(74,108,68);OR=(242,210,122);BRAISE=(240,138,60);CREME=(246,235,220)
POL=R/'tools/polices/PixelifySans.ttf' # licence OFL, voir OFL.txt
def police(n):return ImageFont.truetype(str(POL),n)
def case(k,sh,m,i):
    c=Image.new('RGBA',(80,80))
    if k in PL:
        (fx,fy),z,idle,nb=PL[k]
        if m>=nb:return None
        j=idle[i%12*len(idle)//12] if m==0 else 1+i*8//12%8 if m==1 else i*18//20%9 if m==3 else i*9//12
        c.paste(sh.crop((j*z,m*z,j*z+z,m*z+z)),(36-fx,68-fy));return c
    j=(i if i<4 else 4+(i-4)%8) if m==3 else i%12
    return sh.crop((j*80,m*80,j*80+80,m*80+80))
def sauve(F,D,p):
    # une palette commune : les couleurs ne scintillent pas d'une image à l'autre
    w,h=F[0].size;n=min(len(F),16);P=Image.new('RGB',(w,h*n))
    for a in range(n):P.paste(F[a*len(F)//n],(0,a*h))
    P=P.quantize(255,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    F=[f.quantize(palette=P,dither=Image.Dither.NONE) for f in F];F[0].save(p,save_all=True,append_images=F[1:],duration=D,loop=0,optimize=False,disposal=1)
def texte(d,x,y,t,f,c):
    # la police n'a pas le ṣ : on écrit s et on pose le point dessous
    u=t.replace('ṣ','s');x-=d.textlength(u,font=f)/2;d.text((x,y),u,font=f,fill=c)
    if u!=t:
        i=t.index('ṣ');m=x+d.textlength(u[:i],font=f)+d.textlength('s',font=f)/2;r=max(1,f.size//14);h=y+f.getbbox('s')[3]+r*2;d.rectangle((m-r-1,h,m+r-1,h+2*r-1),fill=c)
def seul(k):
    sh=Image.open(R/k/'m.png').convert('RGBA');F=[];D=[];Z=5;a,b=police(30),police(22)
    dispo=[s for s in SUITE if k not in PL or s[0]<PL[k][3]]
    for m,n,ms in dispo:
        for i in range(n):
            g=Image.new('RGB',(440,500),FOND);d=ImageDraw.Draw(g);d.fontmode='1';d.rectangle((0,0,439,499),outline=BORD,width=6);d.rectangle((18,56,421,425),fill=PRE);d.rectangle((18,415,421,425),fill=PRE2)
            q=case(k,sh,m,i).resize((80*Z,80*Z),0);g.paste(q,(40,414-68*Z),q)
            texte(d,220,14,NOM[k],a,OR);texte(d,220,436,LIB[m],b,CREME)
            for u,s in enumerate(dispo):x=220+(u-(len(dispo)-1)/2)*24;d.rectangle((x-5,474,x+4,480),fill=BRAISE if s[0]==m else SOL)
            F.append(g);D.append(ms)
        D[-1]+=250
    sauve(F,D,S/f'{k}.gif');return k
def groupe(p):
    nom,K=PAN[p];sh={k:Image.open(R/k/'m.png').convert('RGBA') for k in K};col=4 if len(K)>5 else 3;Z=3;cw,ch=250,286;lg=-(-len(K)//col);F=[];D=[];a,b,c=police(30),police(22),police(20)
    W,H=cw*col+20,ch*lg+66
    for m,n,ms in SUITE:
        for i in range(n):
            g=Image.new('RGB',(W,H),FOND);d=ImageDraw.Draw(g);d.fontmode='1';d.rectangle((0,0,W-1,H-1),outline=BORD,width=6);d.text((22,16),nom,font=a,fill=OR);t=LIB[m];d.text((W-22-d.textlength(t,font=b),22),t,font=b,fill=BRAISE)
            for u,k in enumerate(K):
                r=u//col;nr=min(col,len(K)-r*col);x=int(W/2+(u%col-nr/2)*cw);y=60+r*ch;d.rectangle((x+6,y+4,x+cw-7,y+245),fill=PRE);d.rectangle((x+6,y+237,x+cw-7,y+245),fill=PRE2)
                q=(case(k,sh[k],m,i) or case(k,sh[k],0,i)).resize((240,240),0);g.paste(q,(x+5+12,y+236-68*Z),q);texte(d,x+cw/2,y+250,NOM[k],c,CREME)
            F.append(g);D.append(ms)
        D[-1]+=250
    sauve(F,D,S/f'pantheon-{p}.gif');return p
if __name__=='__main__':
    S.mkdir(parents=True,exist_ok=True);K=sys.argv[1:] or list(NOM)
    with ProcessPoolExecutor(4) as e:
        L=[e.submit(groupe,p) for p in PAN if set(K)&set(PAN[p][1])]+[e.submit(seul,k) for k in K]
        for x in L:print(x.result(),end=' ',flush=True)
