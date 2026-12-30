# Fabula : Mythes et Légendes

Jeu de stratégie au tour par tour en pixel art, inspiré des mythologies d'Afrique de l'Ouest (Orishas yoruba et divinités akan).

**Jouer : https://simeon013.github.io/fabula/** (ordinateur et téléphone, sans installation ni compte)

## Ce qu'on peut faire

- **Seul** : partie rapide contre l'ordinateur (3 difficultés, 3 tailles de carte), quatre sagas (Orishas, Akan, Égypte et Vodun, 29 missions).
- **S'entraîner** : 7 leçons guidées, puzzles en un tour, une épreuve par Légende, survie, partie libre.
- **À plusieurs** : 2, 3 ou 4 joueurs, sur le même appareil ou en ligne (code ou lien ; adversaire au hasard à 2). Chacun pour soi ou 2 contre 2.
- 26 Légendes jouables, chacune avec sa fiche et une petite scène qui la montre en plein jeu.

## Les Légendes en mouvement

![Les 7 Orishas](docs/gifs/pantheon-orishas.gif)
![Les 5 Akan](docs/gifs/pantheon-akan.gif)
![Les 7 Légendes d'Égypte](docs/gifs/pantheon-egypte.gif)
![Les 7 Vodun](docs/gifs/pantheon-vodun.gif)

Un GIF par Légende dans [docs/gifs](docs/gifs), fabriqués par `python3 tools/gifs.py`.

## Lancer en local

HTML et JavaScript purs, sans compilation :

```bash
python3 -m http.server 8765
```

Puis ouvrir http://localhost:8765.

## Mettre en ligne

Tout ce qui est envoyé sur `main` est publié automatiquement par GitHub Pages. Avant un commit qui change un script :

```bash
python3 tools/version.py
```

Avant de publier un changement d'interface, vérifier les débordements : `node tools/verif_pages.js 390x844` (et les autres tailles, voir la feuille de route).

Les règles de sécurité `firestore.rules` ne partent pas avec le site : après un changement, les recopier dans la console Firebase et les publier.

## Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | Les écrans et le style |
| `jeu.js` | Le moteur : carte, règles, ordinateur, interface, sagas |
| `vodun.js` | Les grands effets de pouvoir des Vodun |
| `vitrine.js` | La petite scène qui montre une Légende en plein jeu |
| `entrainement.js` | Leçons, puzzles, épreuves, survie, partie libre |
| `quatre.js` | Préparation des parties à 3 ou 4 sur le même appareil |
| `enligne.js`, `enligne4.js` | Parties en ligne à 2, puis à 3 ou 4 |
| `reactions.js` | Réactions rapides en ligne |
| `compte.js` | Compte facultatif et sauvegarde en ligne (Firebase) |
| `firestore.rules` | Règles de sécurité de la base en ligne |
| `titre.js` | Écran titre animé |
| `music.js`, `sfx.js`, `sons/` | Musique et effets sonores |
| `v2.js` | Icônes et textures de l'identité Fabula |
| `dev.js` | Mode développeur (`?dev`) |
| `img/`, `polices/`, dossiers par Légende | Images, police des chiffres, planches d'animation |
| `tools/` | Outils : images, textures, vérification des pages, version |

## Documentation

- [Feuille de route](docs/FEUILLE_DE_ROUTE.md) : ce qui est fait, ce qui reste, les décisions
- [Mode développeur](docs/DEV.md)
- [Terrain](docs/TERRAIN_V3.md) : coûts, facultés, génération de la carte
- [Portraits](docs/PORTRAITS.md) et [images](docs/IMAGES.md) : comment elles sont faites
