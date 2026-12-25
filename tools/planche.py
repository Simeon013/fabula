#!/usr/bin/env python3
"""Découpe une planche de 4 poses (tools/planches/<clé>.webp, 1280×720, fond blanc) en sprites de carte.

Usage :
  python3 tools/planche.py            -> toutes les planches décrites dans FICHES
  python3 tools/planche.py anubis     -> une seule

Écrit <clé>/<pose>36.png et <clé>/<pose>64.png, et affiche la ligne à copier dans REAL (jeu.js).
Poses de la planche : repos, marche1, frappe, pouvoir. « prep » et « touche » sont tirées de « repos » penché.
Nécessite Pillow et numpy.
"""
import sys, json, colorsys
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance

RAC = Path(__file__).resolve().parent.parent
# boîtes (x0,y0,x1,y1) par pose ; « gomme » : polygones effacés ; « miroir » : la pose regardait à gauche
FICHES = {
 "anubis": {"repos": (55,90,312,640), "marche1": (335,90,590,640), "frappe": (612,90,987,640), "pouvoir": (987,80,1220,640), "miroir": ["pouvoir"]},
 "horus": {"repos": (55,90,290,640), "marche1": (325,90,580,640), "frappe": (556,90,945,640), "pouvoir": (922,90,1262,640),
   "gomme": {"marche1": [[(556,335),(580,335),(580,378),(556,378)]], "frappe": [[(550,379),(575,379),(575,430),(550,430)], [(550,560),(585,560),(585,640),(550,640)], [(921,90),(946,90),(946,345),(921,345)]]}},
 "isis": {"repos": (68,90,262,670), "marche1": (340,90,655,670), "frappe": (340,90,738,670), "pouvoir": (778,90,1256,670)},
 "seth": {"repos": (85,90,352,620), "marche1": (350,90,575,620), "frappe": (593,90,942,620), "pouvoir": (928,90,1222,620)},
 "osiris": {"repos": (45,90,265,670), "marche1": (322,90,545,670), "frappe": (555,90,975,670), "pouvoir": (960,90,1235,670), "miroir": ["pouvoir"],
   "gomme": {"frappe": [[(955,90),(980,90),(980,240),(972,240)], [(550,560),(600,560),(600,670),(550,670)]]}},
 "sekhmet": {"repos": (45,50,292,660), "marche1": (286,50,590,660), "frappe": (552,50,980,660), "pouvoir": (900,250,1222,660),
   "gomme": {"marche1": [[(551,505),(592,505),(592,560),(551,560)]], "frappe": [[(545,562),(588,562),(588,660),(545,660)], [(545,340),(594,340),(594,430),(545,430)], [(893,470),(985,470),(985,660),(893,660)], [(975,340),(985,340),(985,480),(975,480)]],
     "pouvoir": [[(975,350),(1041,350),(1041,390),(975,390)], [(895,250),(972,250),(972,440),(895,440)]]}},
 "sobek": {"repos": (20,160,284,650), "marche1": (284,160,580,650), "frappe": (560,160,915,650), "pouvoir": (930,160,1250,650), "miroir": ["pouvoir"],
   "gomme": {"frappe": [[(555,611),(592,611),(592,650),(555,650)]], "repos": [[(279,560),(290,560),(290,610),(279,610)]]}},
}

def fond(a):
    """Rend transparents le blanc (et l'ombre gris clair) reliés au bord, puis les trous blancs enfermés."""
    h, w = a.shape[:2]; rgb = a[..., :3].astype(int); mx, mn = rgb.max(2), rgb.min(2)
    clair = (mn >= 236) & (mx - mn < 14); ombre = (mn >= 165) & (mx - mn < 10)
    bas = np.zeros((h, w), bool); bas[int(h * .9):] = True
    ok = clair | (ombre & bas); vu = np.zeros((h, w), bool); q = deque()
    for x in range(w): q += [(0, x), (h - 1, x)]
    for y in range(h): q += [(y, 0), (y, w - 1)]
    while q:
        y, x = q.pop()
        if 0 <= y < h and 0 <= x < w and ok[y, x] and not vu[y, x]:
            vu[y, x] = True; q += [(y+1, x), (y-1, x), (y, x+1), (y, x-1)]
    pur = (mn >= 251) & ~vu; fait = np.zeros((h, w), bool)      # trous : entre un bâton et le corps
    for y0, x0 in zip(*np.nonzero(pur)):
        if fait[y0, x0]: continue
        g = []; q = deque([(y0, x0)]); fait[y0, x0] = True
        while q:
            y, x = q.pop(); g.append((y, x))
            for ny, nx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                if 0 <= ny < h and 0 <= nx < w and pur[ny, nx] and not fait[ny, nx]: fait[ny, nx] = True; q.append((ny, nx))
        if len(g) > 350:
            for y, x in g: vu[y, x] = True
    fait = vu.copy()                                            # miettes isolées
    for y0, x0 in zip(*np.nonzero(~vu)):
        if fait[y0, x0]: continue
        g = []; q = deque([(y0, x0)]); fait[y0, x0] = True
        while q:
            y, x = q.pop(); g.append((y, x))
            for ny, nx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                if 0 <= ny < h and 0 <= nx < w and not fait[ny, nx]: fait[ny, nx] = True; q.append((ny, nx))
        if len(g) < 500:
            for y, x in g: vu[y, x] = True
    a[..., 3] = np.where(vu, 0, 255); return a

def verdir(im, sel, h, s=1.0, v=1.0):
    """Change la teinte des pixels choisis par sel(h, s, v)."""
    a = np.array(im); p = a.reshape(-1, 4); cache = {}
    for i, (r, g, b, al) in enumerate(p):
        if not al: continue
        k = (r, g, b)
        if k not in cache:
            H, S_, V = colorsys.rgb_to_hsv(r/255, g/255, b/255)
            cache[k] = tuple(round(c*255) for c in colorsys.hsv_to_rgb(h, min(1, S_*s), V*v)) if sel(H*360, S_, V) else k
        p[i, :3] = cache[k]
    return Image.fromarray(a)

def colle(dst, src, boite, dx, dy, derriere=False):
    m = src.crop(boite); pos = (boite[0] + dx, boite[1] + dy); c = Image.new("RGBA", dst.size); c.paste(m, pos, m)
    return Image.alpha_composite(c, dst) if derriere else Image.alpha_composite(dst, c)

def poses(k):
    F = FICHES[k]; pl = Image.open(RAC / f"tools/planches/{k}.webp").convert("RGBA"); out = {}
    for n in ("repos", "marche1", "frappe", "pouvoir"):
        x0, y0, x1, y1 = F[n]; im = pl.copy(); d = ImageDraw.Draw(im)
        for g in F.get("gomme", {}).get(n, []): d.polygon(g, fill=(255, 255, 255, 255))
        out[n] = Image.fromarray(fond(np.array(im.crop((x0, y0, x1, y1)))))
    retouche(k, out)
    for n in F.get("miroir", []): out[n] = out[n].transpose(Image.FLIP_LEFT_RIGHT)
    for n in out: out[n] = out[n].crop(out[n].getbbox())
    return out

def grand(im, g=0, h=0, d=0, b=0):
    c = Image.new("RGBA", (im.width + g + d, im.height + h + b)); c.paste(im, (g, h)); return c

def retouche(k, o):
    if k == "anubis":                                   # le bâton du repos, remis dans la main qui avance
        b = o["repos"].crop((195, 50, 252, 535)); m = grand(o["marche1"], d=60); c = Image.new("RGBA", m.size); c.paste(b, (188, 50), b); o["marche1"] = Image.alpha_composite(c, m)
    if k == "horus":                                    # la pointe de la lance passe devant
        f = grand(o["frappe"], d=60); p = f.crop((0, 250, 92, 295)).transpose(Image.FLIP_LEFT_RIGHT); d = ImageDraw.Draw(f); d.rectangle((0, 250, 90, 295), fill=(0, 0, 0, 0)); d.rectangle((352, 275, 400, 312), fill=(0, 0, 0, 0)); f.paste(p, (346, 271), p); o["frappe"] = f
    if k == "seth":                                     # un seul sabre, le même partout
        epee = o["frappe"].crop((225, 195, 349, 380)); main = (254-225, 338-195)
        r = o["repos"]; ImageDraw.Draw(r).rectangle((153, 305, 267, 405), fill=(0, 0, 0, 0)); ImageDraw.Draw(r).rectangle((0, 320, 24, 345), fill=(0, 0, 0, 0))
        for n, (x, y) in (("repos", (143, 340)), ("marche1", (100, 350))):
            c = Image.new("RGBA", (o[n].width + 60, o[n].height)); c.paste(o[n], (0, 0)); e = epee.crop((8, 0, 124, 185)); c.alpha_composite(e, (x - main[0] + 8, y - main[1])); o[n] = c
        d = ImageDraw.Draw(o["pouvoir"])
        for p in ([(38,175),(38,140),(70,146),(66,168)], [(96,104),(136,68),(145,82),(104,120),(84,132)], [(150,62),(186,25),(190,60),(166,76)], [(70,148),(84,112),(100,112),(102,128),(80,150)]): d.polygon(p, fill=(0, 0, 0, 0))
    if k == "osiris":                                   # peau verte : le dieu de la renaissance
        for n in o: o[n] = verdir(o[n], lambda H, S, V: 12 <= H <= 27 and S > .42 and .33 < V < .72, 125/360, .62)
    if k == "sobek":                                    # torse et bras en écailles, pas en peau
        for n in o: o[n] = verdir(o[n], lambda H, S, V: (H <= 24 or H > 350) and .25 < S < .66 and V > .55, 122/360, .95, .7)

ENCRE = (20, 13, 16, 255)
def reduit(im, ech, sat=1.15):
    w, h = max(1, round(im.width * ech)), max(1, round(im.height * ech))
    a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255
    p = [Image.fromarray(a[..., i].astype("float32")).resize((w, h), Image.BOX) for i in range(4)]
    b = np.stack([np.array(x) for x in p], 2); al = b[..., 3:]; rgb = np.where(al > 0, b[..., :3] * 255 / np.maximum(al, 1), 0).clip(0, 255)
    s = Image.fromarray(rgb.astype("uint8")); s = ImageEnhance.Contrast(ImageEnhance.Color(s).enhance(sat)).enhance(1.1)
    r = np.dstack([np.array(s), np.where(al[..., 0] > 105, 255, 0)]).astype("uint8")
    r = np.pad(r, ((1, 1), (1, 1), (0, 0))); m = r[..., 3] > 0        # contour sombre d'un pixel
    v = np.zeros_like(m); v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]
    r[v & ~m] = ENCRE; return r

def pied(r):
    """Milieu des pieds (bas du sprite)."""
    b = r[int(r.shape[0] * .9):, :, 3] > 0; xs = np.nonzero(b.any(0))[0]; return (xs.min() + xs.max() + 1) / 2

def penche(im, deg):
    c = Image.new("RGBA", (im.width + 260, im.height + 60)); c.paste(im, (130, 40)); return (c.rotate(deg, Image.NEAREST, center=(130 + im.width / 2, 40 + im.height))).crop(c.rotate(deg, Image.NEAREST, center=(130 + im.width / 2, 40 + im.height)).getbbox())

ECH = {"sekhmet": {"frappe": 1.22, "pouvoir": 1.4}, "sobek": {"frappe": 1.12, "pouvoir": 1.2}}      # poses dessinées plus petit
HAUT = {"sobek": 38, "isis": 41, "sekhmet": 42, "osiris": 43, "horus": 42}
def fais(k):
    P = poses(k); P["prep"] = penche(P["repos"], 9); P["touche"] = penche(P["repos"], 17); (RAC / k).mkdir(exist_ok=True); L = {}
    for t, h in ((36, HAUT.get(k, 41)), (64, round(HAUT.get(k, 41) * 1.75))):
        ech = h / P["repos"].height; L[t] = {}; fr = {n: reduit(im, ech * ECH.get(k, {}).get(n, 1)) for n, im in P.items()}
        for n, r in fr.items():
            im = Image.fromarray(r); q = im.convert("RGB").quantize(28 if t == 36 else 40, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGBA"); q.putalpha(im.getchannel("A"))
            if t == 64 and n not in ("repos", "pouvoir"): continue
            q.save(RAC / k / f"{n}{t}.png", optimize=True); L[t][n] = [round(float(pied(r)), 1), r.shape[0]]
    print(f" {k}:{json.dumps(L).replace(chr(34), '').replace(' ', '')},")

if __name__ == "__main__":
    for k in sys.argv[1:] or FICHES: fais(k)
