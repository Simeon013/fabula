#!/usr/bin/env python3
"""Compose les images des cartes du menu « Jouer » (img/menu/) à partir des illustrations du jeu."""
import pathlib
from PIL import Image, ImageDraw
R = pathlib.Path(__file__).resolve().parent.parent; O = R / "img/menu"; O.mkdir(exist_ok=True)
def bandes(noms, W, H, pente=46, trait=6):
    """portraits côte à côte, séparés par des traits obliques"""
    im = Image.new("RGB", (W, H), "#0d0907"); n = len(noms); l = W / n
    for k, nom in enumerate(noms):
        w = int(l + pente + 8); p = Image.open(R / f"img/legendes/{nom}.webp").convert("RGB")
        e = max(w / p.width, .62); p = p.resize((round(p.width * e), round(p.height * e)), Image.LANCZOS)
        x0 = (p.width - w) // 2; y0 = round(p.height * .06); p = p.crop((x0, y0, x0 + w, y0 + H))
        m = Image.new("L", (W, H), 0); g, d = k * l, (k + 1) * l; q = pente / 2
        ImageDraw.Draw(m).polygon([(g + q + trait / 2 if k else -9, 0), (d + q - trait / 2 if k < n - 1 else W + 9, 0), (d - q - trait / 2 if k < n - 1 else W + 9, H), (g - q + trait / 2 if k else -9, H)], fill=255)
        c = Image.new("RGB", (W, H)); c.paste(p, (round(g + l / 2 - w / 2), 0)); im.paste(c, (0, 0), m)
    return im
def sauve(im, nom): im.save(O / f"{nom}.webp", quality=82); print(nom, im.size, (O / f"{nom}.webp").stat().st_size // 1024, "Ko")
sauve(bandes(["shango", "tano"], 480, 300), "rapide")
sauve(bandes(["yemoja", "yaa", "oya", "esu"], 960, 340), "enligne")
sauve(Image.open(R / "img/aide/pouvoirs.webp").convert("RGB"), "ecole")
sauve(Image.open(R / "titre.jpg").convert("RGB").crop((300, 330, 1140, 640)), "appareil")
