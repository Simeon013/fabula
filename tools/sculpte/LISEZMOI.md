# Personnages sculptés en code

- `moteur.py` : volumes 3D -> pixel art (palettes, ombres, contour).
- `corps.py` : le corps articulé, les vêtements, les armes, les têtes, les ailes.
- `profils.py` : les têtes de profil dessinées à la main (grilles de lettres, une grande et une petite par Légende)
- `tetes/` : les vraies têtes d'Oya, Yemoja et Ochosi, découpées dans leurs premières planches, une image par angle.
- `egypte.py`, `akan.py`, `orishas.py`, `orishas2.py` (Oya, Yemoja, Èṣù, Ochosi) : la fiche de chaque Légende (peau, tenue, tête, objet, pose de repos).
- `poses.py` : les mouvements, par poses clés. 12 images chacun ; le pouvoir a 4 images d'entrée puis 8 en boucle.
- `effets.py` : yeux, traînées d'arme, effets de pouvoir. `buste.py` : petit portrait.

Commandes, depuis `tools/sculpte/` :

    python3 voir.py sortie.png 4 horus,isis attaque:5 pouvoir:8   # planche de contrôle
    python3 verif.py horus                                        # cohérence des mouvements, repos stable
    python3 feuilles.py horus                                     # images du jeu (30 s par Légende)

Résultat : `<clé>/m.png` (12 × 5 cases de 80 px, pied en 36,68), `<clé>/repos.png` et `<clé>/pouvoir.png` (grandes images), `img/bustes/<clé>.png` (sauf pour les Akan et les Orishas : leurs bustes viennent des illustrations peintes).
Dans `jeu.js`, ajouter la clé à la ligne `ANIM[k]={m:[36,68],...,n:12}`. Images 0 à 4 de l'attaque : élan ; 5 et 6 : frappe ; 7 à 11 : retour.
Avant de publier : la liste de contrôle de `docs/PORTRAITS.md`.

Après avoir refait des planches, relancer `python3 tools/gifs.py <clé>` pour mettre à jour les GIF de `docs/gifs`.
