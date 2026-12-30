"""Fabrique les GIF d'animation des Légendes à partir des planches du jeu (<clé>/m.png).
Usage : python3 tools/gifs.py [clé…]   -> docs/gifs/<clé>.gif et docs/gifs/pantheon-<nom>.gif (20 s environ pour tout)
À relancer quand une planche change."""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent.parent;S=R/'docs/gifs'
MV=['repos','marche','attaque','pouvoir','touche'];LIB=['Repos','Marche','Attaque','Pouvoir','Touché']
# images jouées et durée d'une image (ms), comme dans le jeu
SUITE=[(0,12,130),(1,24,70),(2,12,80),(3,20,80),(4,12,60)]
PAN={'orishas':('Orishas',['shango','ogun','oshun','oya','yemoja','esu','ochosi']),'akan':('Akan',['tano','yaa','sasabonsam','anansi','asase']),'vodun':('Vodun',['heviosso','sakpata','legba','mamiwata','gu','dan','mawulisa']),'egypte':('Égypte',['horus','isis','osiris','seth','anubis','sekhmet','sobek'])}
NOM=dict(heviosso='Heviosso',sakpata='Sakpata',legba='Legba',mamiwata='Mami Wata',gu='Gu',dan='Dan',mawulisa='Mawu-Lisa',shango='Shango',ogun='Ogun',oshun='Oshun',oya='Oya',yemoja='Yemoja',esu='Èṣù',ochosi='Ochosi',tano='Tano',yaa='Yaa Asantewaa',sasabonsam='Sasabonsam',anansi='Anansi',asase='Asase Yaa',horus='Horus',isis='Isis',osiris='Osiris',seth='Seth',anubis='Anubis',sekhmet='Sekhmet',sobek='Sobek')
FOND=(42,32,27);BORD=(13,9,7);SOL=(69,54,44);PRE=(92,130,82);PRE2=(74,108,68);OR=(242,210,122);BRAISE=(240,138,60);CREME=(246,235,220)
POL=R/'tools/polices/PixelifySans.ttf' # licence OFL, voir OFL.txt
def police(n):return ImageFont.truetype(str(POL),n)
def planche(k):
    # les Vodun ont des planches fines (cases de 160 px) dans <clé>/flux/
    p=R/k/'flux/m.png';return Image.open(p if p.exists() else R/k/'m.png').convert('RGBA')
def case(k,sh,m,i,cote):
    j=(i if i<4 else 4+(i-4)%8) if m==3 else i%12;c=sh.width//12
    q=sh.crop((j*c,m*c,j*c+c,m*c+c));return q.resize((cote,cote),0 if cote%c==0 else Image.Resampling.LANCZOS)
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
    sh=planche(k);F=[];D=[];Z=5 if sh.width==960 else 4;a,b=police(30),police(22)
    for m,n,ms in SUITE:
        for i in range(n):
            g=Image.new('RGB',(440,500),FOND);d=ImageDraw.Draw(g);d.fontmode='1';d.rectangle((0,0,439,499),outline=BORD,width=6);d.rectangle((18,56,421,425),fill=PRE);d.rectangle((18,415,421,425),fill=PRE2)
            q=case(k,sh,m,i,80*Z);g.paste(q,(220-40*Z,(414 if Z==5 else 388)-68*Z),q)
            texte(d,220,14,NOM[k],a,OR);texte(d,220,436,LIB[m],b,CREME)
            for u,s in enumerate(SUITE):x=220+(u-(len(SUITE)-1)/2)*24;d.rectangle((x-5,474,x+4,480),fill=BRAISE if s[0]==m else SOL)
            F.append(g);D.append(ms)
        D[-1]+=250
    sauve(F,D,S/f'{k}.gif');return k
def groupe(p):
    nom,K=PAN[p];sh={k:planche(k) for k in K};col=4 if len(K)>5 else 3;Z=3;cw,ch=250,286;lg=-(-len(K)//col);F=[];D=[];a,b,c=police(30),police(22),police(20)
    W,H=cw*col+20,ch*lg+66
    pas=1 if sh[K[0]].width==960 else 2 # planches fines : une image sur deux, sinon le fichier est trop lourd
    for m,n,ms in SUITE:
        for i in range(0,n,pas):
            g=Image.new('RGB',(W,H),FOND);d=ImageDraw.Draw(g);d.fontmode='1';d.rectangle((0,0,W-1,H-1),outline=BORD,width=6);d.text((22,16),nom,font=a,fill=OR);t=LIB[m];d.text((W-22-d.textlength(t,font=b),22),t,font=b,fill=BRAISE)
            for u,k in enumerate(K):
                r=u//col;nr=min(col,len(K)-r*col);x=int(W/2+(u%col-nr/2)*cw);y=60+r*ch;d.rectangle((x+6,y+4,x+cw-7,y+245),fill=PRE);d.rectangle((x+6,y+237,x+cw-7,y+245),fill=PRE2)
                q=case(k,sh[k],m,i,240);g.paste(q,(x+5+12,y+(236 if sh[k].width==960 else 216)-68*Z),q);texte(d,x+cw/2,y+250,NOM[k],c,CREME)
            F.append(g);D.append(ms*pas)
        D[-1]+=250
    sauve(F,D,S/f'pantheon-{p}.gif');return p
if __name__=='__main__':
    S.mkdir(parents=True,exist_ok=True);K=sys.argv[1:] or list(NOM)
    with ProcessPoolExecutor(4) as e:
        L=[e.submit(groupe,p) for p in PAN if set(K)&set(PAN[p][1])]+[e.submit(seul,k) for k in K]
        for x in L:print(x.result(),end=' ',flush=True)
