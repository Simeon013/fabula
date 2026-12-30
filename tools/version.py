#!/usr/bin/env python3
"""Ajoute ?v=<date> aux scripts du jeu dans index.html, pour que les navigateurs
rechargent les fichiers après chaque mise à jour. À lancer avant chaque commit."""
import re, time, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "index.html"
v = time.strftime("%Y%m%d%H%M")
s = p.read_text()
s = re.sub(r'(<script[^>]*\ssrc="(?:v2|vodun|vitrine|music|sfx|titre|jeu|compte|enligne|enligne4|reactions|entrainement|quatre)\.js)(?:\?v=\d+)?"', r'\1?v=' + v + '"', s)
p.write_text(s)
print("version", v)
