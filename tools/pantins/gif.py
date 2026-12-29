"""gif.py planche.png sortie.gif : les 5 mouvements en grand, joués à la vitesse du jeu"""
import sys;from PIL import Image,ImageDraw,ImageFont
im=Image.open(sys.argv[1]);C=160;z=3;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20);N=['Repos','Marche','Attaque','Pouvoir',sys.argv[3] if len(sys.argv)>3 else 'Touché']
S=[(130,lambda e:int(e/130)%12),(68,lambda e:int(e/68)%12),(0,lambda e:min(4,int(e/62)) if e<310 else min(11,5+int((e-310)/75))),(0,lambda e:int(e/75) if e<300 else 4+int((e-300)/85)%8),(0,lambda e:min(11,int(e/53)))]
D=[1560,1632,1100,1660,1000];O=[]
for r,(_,g) in enumerate(S):
    for t in range(0,D[r],70):
        W=Image.new('RGB',(C*z,420),(96,128,84));c=im.crop((g(t)*C,r*C,g(t)*C+C,r*C+C)).resize((C*z,C*z),0);W.paste(c,(0,-30),c);ImageDraw.Draw(W).text((12,10),N[r],font=F,fill=(255,240,200));O.append(W)
P=Image.new('RGB',(C*z,420*8));[P.paste(O[i*len(O)//8],(0,420*i)) for i in range(8)];P=P.quantize(255)
O=[o.quantize(palette=P,dither=0) for o in O];O[0].save(sys.argv[2],save_all=True,append_images=O[1:],duration=70,loop=0);print(len(O))
