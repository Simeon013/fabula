"""Remplace dans le jeu la seule rangée de marche des figures déjà validées ; les autres gestes ne bougent pas. python3 tools/pantins/marche_jeu.py clé…"""
import sys
from PIL import Image
for k in sys.argv[1:]:
    p=f'tools/pantins/{k}_planche.png';import subprocess,io;v=Image.open(io.BytesIO(subprocess.run(['git','show','HEAD:'+p],capture_output=True).stdout)).convert('RGBA')
    n=Image.open(p).convert('RGBA').crop((0,160,1920,320));v.paste(n,(0,160));v.save(p,optimize=True)
    f=f'{k}/flux/m.png';j=Image.open(io.BytesIO(subprocess.run(['git','show','HEAD:'+f],capture_output=True).stdout)).convert('RGBA');j.paste(n,(0,160))
    j.quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).save(f,optimize=True);print(k)
