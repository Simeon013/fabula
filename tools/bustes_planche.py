#!/usr/bin/env python3
"""Buste pixel 48×48 tiré d'une planche (tools/planches/<clé>.webp), en attendant l'illustration de la fiche.

Usage : python3 tools/bustes_planche.py [clé…]   -> img/bustes/<clé>.png
Quand l'illustration existe, tools/bustes.py remplace le fichier.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent)); sys.dont_write_bytecode = True
from planche import poses, RAC

# x, y, côté dans la pose de repos (déjà détourée) ; couleurs du fond (haut, bas)
CADRES = {"horus": (28, 0, 205), "isis": (0, 0, 190), "osiris": (38, 0, 195), "seth": (-6, 0, 190), "anubis": (0, 0, 200), "sekhmet": (22, 0, 215), "sobek": (72, 0, 200)}
HAUT, BAS = (58, 36, 62), (176, 98, 52)

for k in sys.argv[1:] or CADRES:
    x, y, c = CADRES[k]; im = poses(k)["repos"]; n = 48
    t = Image.new("RGBA", (c, c)); t.alpha_composite(im.crop((max(0, x), y, min(im.width, x + c), min(im.height, y + c - 12))), (max(0, -x), 12))
    f = np.zeros((n, n, 3)); g = np.linspace(0, 1, n)[:, None, None]; f[:] = np.array(HAUT) * (1 - g) + np.array(BAS) * g
    b = Image.fromarray(f.astype("uint8")).convert("RGBA"); b.alpha_composite(t.resize((n, n), Image.BOX))
    b.convert("RGB").quantize(40, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB").save(RAC / f"img/bustes/{k}.png", optimize=True)
