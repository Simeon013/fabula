# Fabula : Mythes et Légendes

Jeu de stratégie au tour par tour en pixel art, inspiré des mythologies africaines (Orishas yoruba et divinités akan).

## Jouer

Le jeu est en HTML/JavaScript pur, sans installation ni compilation.

- **En local** : lance un petit serveur dans ce dossier, puis ouvre http://localhost:8000
  ```bash
  python3 -m http.server 8000
  ```
- **En ligne** : active GitHub Pages (Settings → Pages → branche `main`, dossier `/`).

## Fichiers

- `index.html` : les écrans du jeu (titre, choix d'équipe, partie) et le style
- `jeu.js` : le moteur (carte, règles, IA, interface)
- `sfx.js` : les effets sonores (Web Audio)
- `v2.js` : les icônes et les textures de l'identité Fabula
- dossiers par Légende : planches d'animation en pixel art
