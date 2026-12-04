#!/usr/bin/env python3
"""Transforme une image générée (Gemini, etc.) en sprite pixel-art pour Fabula.

Usage :
  python3 tools/pixelize.py entree.png sortie.png --hauteur 28 [--couleurs 24] [--fond blanc|aucun]

- retire un fond uni clair (blanc / gris très clair) et le rend transparent
- recadre au contenu
- réduit à la hauteur voulue (pixels nets), réduit la palette
Nécessite Pillow : pip install pillow
"""
import argparse
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("entree"); ap.add_argument("sortie")
ap.add_argument("--hauteur", type=int, default=28)
ap.add_argument("--couleurs", type=int, default=24)
ap.add_argument("--fond", default="blanc", choices=["blanc", "aucun"])
ap.add_argument("--seuil", type=int, default=235, help="luminosité au-dessus de laquelle un pixel de bord est du fond")
a = ap.parse_args()

im = Image.open(a.entree).convert("RGBA")
if a.fond == "blanc":
    # remplissage depuis les bords : seul le fond relié au bord devient transparent
    w, h = im.size; px = im.load(); vu = set()
    pile = [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    while pile:
        x, y = pile.pop()
        if (x, y) in vu or not (0 <= x < w and 0 <= y < h): continue
        vu.add((x, y)); r, g, b, al = px[x, y]
        if min(r, g, b) >= a.seuil and max(r, g, b) - min(r, g, b) < 20:
            px[x, y] = (0, 0, 0, 0)
            pile += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
bb = im.getbbox()
if bb: im = im.crop(bb)
w = max(1, round(im.width * a.hauteur / im.height))
petit = im.resize((w, a.hauteur), Image.LANCZOS)
alpha = petit.getchannel("A").point(lambda v: 255 if v > 110 else 0)
rgb = petit.convert("RGB").quantize(colors=a.couleurs, method=Image.Quantize.MEDIANCUT).convert("RGBA")
rgb.putalpha(alpha)
rgb.save(a.sortie)
print(f"{a.sortie} : {rgb.width}x{rgb.height}")
