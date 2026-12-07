#!/usr/bin/env python3
"""Tire un buste pixel 48×48 d'une illustration de fiche (img/legendes/<clé>.webp).

Usage :
  python3 tools/bustes.py <clé> <x> <y> <côté>
  -> img/bustes/<clé>.png

x, y, côté : carré autour de la tête et des épaules, en pixels de l'illustration 480×640.
Exemple : python3 tools/bustes.py shango 110 80 280
Nécessite Pillow : pip install pillow
"""
import sys
from PIL import Image, ImageEnhance, ImageFilter

k, x, y, c = sys.argv[1], *map(int, sys.argv[2:5])
im = Image.open(f"img/legendes/{k}.webp").convert("RGB").crop((x, y, x + c, y + c))
im = ImageEnhance.Contrast(im).enhance(1.25)
im = ImageEnhance.Color(im).enhance(1.15)
im = im.resize((48, 48), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 80, 2))
im = im.quantize(40, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
im.save(f"img/bustes/{k}.png")
print(f"img/bustes/{k}.png")
