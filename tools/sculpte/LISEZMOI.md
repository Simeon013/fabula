# Personnages sculptés en code (essai du 28 décembre, pas encore dans le jeu)
`moteur.py` : volumes 3D -> pixel art (palettes, ombres, contour). `horus.py` : le corps d'Horus. `anims.py` : poses et effets.
Depuis un dossier de travail : `PYTHONPATH=<dépôt>/tools/sculpte python3 <dépôt>/tools/sculpte/feuille.py` (45 images, 35 s environ).
Résultat : `tools/planches/anim/horus_sculpte.png`, 9 × 5 cases de 84 px, au format ANIM de jeu.js : `horus:{m:[38,72],g:[44,94],sz:84}`.
