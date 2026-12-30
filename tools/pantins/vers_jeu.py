"""Range les planches validées dans le jeu : <clé>/flux/m.png, et les images de fiche repos.png et pouvoir.png (132 px, pied en 60,112).
Les anciennes images de <clé>/ ne bougent pas. À lancer depuis la racine : python3 tools/pantins/vers_jeu.py [clé…]"""
import os,sys
from PIL import Image
K=['shango','heviosso','sakpata','legba','mamiwata','gu','dan','mawulisa']
for k in sys.argv[1:] or K:
    p=Image.open(f'tools/pantins/{k}_planche.png').convert('RGBA');os.makedirs(f'{k}/flux',exist_ok=True)
    if k=='mawulisa': # 6e rangée : le pouvoir sans les astres dans les mains (ils volent au-dessus d'elle)
        sys.path.insert(0,'tools/pantins');import mawulisa as mw;mw.boule=lambda *a:None;n=Image.fromarray(mw.planche()).crop((0,480,1920,640));q=Image.new('RGBA',(1920,960));q.paste(p,(0,0));q.paste(n,(0,800));p=q
    p.quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).save(f'{k}/flux/m.png',optimize=True)
    for n,r,c in(('repos',0,0),('pouvoir',3,6)):x,y=c*160+12,r*160+24;p.crop((x,y,x+132,y+132)).save(f'{k}/flux/{n}.png',optimize=True)
    print(k,os.path.getsize(f'{k}/flux/m.png')//1024,'Ko')
