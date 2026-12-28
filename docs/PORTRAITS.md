# Portraits de face des Légendes

Deux sources d'images (décision de l'étape 3) :

- **Petits portraits pixel** (écran de choix, panneau d'unité, liste des fiches) : buste 48×48 pixelisé à partir de l'illustration, avec `python3 tools/bustes.py <clé> <x> <y> <côté>`. Fichier : `img/bustes/<clé>.png`. En secours seulement : la vue de face d'un personnage PixelLab (`img/faces/<clé>.png`).
- **Grandes illustrations** (fiche de chaque Légende) : Hugging Face, Z-Image Turbo, gratuit (quota ZeroGPU : environ 8 images par jour). Fichier : `img/legendes/<clé>.webp`, recadré en 480×640.

Quand un fichier manque, le jeu garde l'ancien portrait et la fiche affiche « Illustration à venir ».

Pour ajouter une Légende : déposer l'illustration, tirer le buste, puis ajouter sa clé à `ILLUS` en haut de `jeu.js` (elle charge l'illustration et le buste).

## État

| Légende | Vue de face PixelLab | Illustration |
|---|---|---|
| Shango | sculpté en code | ✅ |
| Ogun | sculpté en code | ✅ |
| Oshun | sculpté en code | ✅ |
| Oya | ✅ | ✅ |
| Yemoja | ✅ | ✅ |
| Èṣù | ✅ | ✅ |
| Ochosi | ✅ | ✅ |
| Tano | sculpté en code | ✅ |
| Yaa Asantewaa | sculpté en code | ✅ |
| Sasabonsam | sculpté en code | ✅ |
| Anansi | sculpté en code | ✅ |
| Asase Yaa | sculpté en code | ✅ |
| Horus, Isis, Osiris, Seth, Anubis, Sekhmet, Sobek | sculpté en code (voir plus bas) | ✅ |

## Personnages sculptés en code (méthode actuelle, choisie le 28 décembre)

Chaque Légende est un modèle 3D articulé, écrit en code et rendu en pixel art : 12 images par mouvement (repos, marche, attaque, pouvoir, touché), sans quota ni abonnement. Mode d'emploi : `tools/sculpte/LISEZMOI.md`. Fait : les 7 d'Égypte et les 5 Akan, Shango, Ogun et Oshun (28 décembre). Les anciennes images sont gardées : `?anciens` à la fin de l'adresse du jeu les affiche, et la Bible montre l'avant et l'après.

Têtes : la 3D ne sait pas faire un beau profil en 10 pixels. Pour les 13 Légendes à visage humain (Shango, Ogun, Oshun, Oya, Yemoja, Èṣù, Ochosi, Yaa, Asase, Tano, Anansi, Isis, Osiris), la tête est donc **dessinée à la main, pixel par pixel** (`tools/sculpte/profils.py`), en vrai profil : front, arcade, nez, lèvres, oreille, ligne de cheveux, barbe qui suit la mâchoire. Le corps reste sculpté en 3D. Règles tirées de la comparaison avec PixelLab et Gemini : peau brune et mate (`brun`, `sombre`), cheveux presque noirs avec du grain, cou visible, **tête petite : environ un quart de la hauteur, jamais plus** (demande du 28 décembre), muscles dessinés en creux d'ombre, aucun effet ni objet devant le visage au repos. **Tête et corps d'un seul tenant**, mesuré sur Oya : corps presque de profil comme la tête (17°, pas 32°), cou qui part sous l'oreille, au milieu du corps, et s'élargit dans l'épaule sans contour ; trait sombre sous le menton et cou dans l'ombre ; nez d'un seul pixel, du ton de la joue ; œil discret sous l'arcade, à un pixel de l'avant du visage ; pas de lèvres marquées. Jamais de traits caricaturaux. **Forme du crâne** (étudiée sur des photos de profil et les personnages LPC) : aussi profond que haut, arrondi derrière, nuque creusée sous l'occiput avec une encoche sombre, oreille au milieu de la tête, jamais un arrière plat. **Cheveux et coiffes** : 4 ou 5 tons, bord sombre et reflet en haut, une silhouette propre à chacun (Ogun ras et rond, Shango chignon et longues boucles, Oshun turban dont le volume bascule vers l'arrière) ; jamais la même tête recopiée. Refusés le 28 décembre : grands yeux et dents visibles, puis têtes en 3D aux cheveux lisses. Les 12 autres sculptées gardent leur tête 3D pour l'instant.

La tête suit l'angle réel du corps : `poser` choisit la vue (profil, trois quarts, face, trois quarts dos, dos) selon l'orientation. Oshun et Oya ont les 5 vues (elles tournent sur elles-mêmes), Anansi, Isis et Èṣù ont le profil et le trois quarts. Les autres n'ont que le profil : leur corps ne pivote donc jamais de plus de 26°. Si une nouvelle pose fait tourner une Légende davantage, il faut d'abord dessiner les vues qui manquent. Les têtes d'animaux et Sasabonsam restent sculptés en 3D et tournent avec le corps.

**Visages, teints et couleurs (28 décembre, deuxième version).** Les premières têtes sculptées se ressemblaient toutes : même grille de sourcil et d'œil, deux teints en tout, étoffes trop vives. Règles depuis :

- un teint par Légende (`TEINTS` dans `tools/sculpte/moteur.py`) ;
- un visage dessiné pour chacune : front, nez, bouche, mâchoire, âge, barbe ou parure propres. Ne pas recopier les lignes du visage d'une autre ;
- Oya, Yemoja et Ochosi reprennent **la vraie tête de leur première planche** (`tools/sculpte/tetes/`, une image par angle) ; leurs étoffes suivent les couleurs relevées sur ces planches (`TISSUS`) ;
- les étoffes vives passent par `sobre()`, qui baisse un peu l'éclat.

Pour comparer : `?anciens` montre les toutes premières planches, `?v1` la première version sculptée (dossiers `<clé>/v1/`).

Les 19 Légendes sont sculptées depuis le 28 décembre. Les anciennes planches PixelLab d'Oya, Yemoja, Èṣù et Ochosi sont gardées dans `<clé>/pixellab/` et visibles avec `?anciens`.

`python3 tools/sculpte/verif.py` contrôle aussi le repos : la tête respire sans plonger, les pieds ne glissent pas (l'ancien Èṣù descendait de 5 pixels puis remontait d'un coup).

**À vérifier pour chaque Légende, avant de publier :**

- L'arme garde sa forme et son sens pendant tout le geste (lame, crosse, pointe), et les mains restent dessus.
- Le coup porte au moment où le jeu compte les dégâts ; les pieds ne passent pas sous le sol ; aucun saut entre deux images (`verif.py`).
- La taille est la même que celle des autres (environ 44 px, coiffe comprise).
- Elle ne ressemble à aucune autre : silhouette, tenue, couleur dominante, façon de frapper, pose et effet du pouvoir, et aussi pouvoir, passif et faculté.

## Sprites de carte par planche (ancienne méthode)

1. Une image Z-Image Turbo 1280×720 : « pixel art sprite sheet », fond blanc uni, le même personnage dans 4 poses côte à côte : repos, marche, frappe, pouvoir.
2. La ranger dans `tools/planches/<clé>.webp`, décrire les 4 cadres dans `FICHES` (`tools/planche.py`), puis `python3 tools/planche.py <clé>` : le fond est retiré, les poses sont réduites, un contour est ajouté, et la ligne à copier dans `REAL` (`jeu.js`) s'affiche.
3. `python3 tools/bustes_planche.py <clé>` : petit portrait 48×48 en attendant l'illustration peinte. Ensuite, `tools/bustes.py` peut le remplacer. Pour l'Égypte on a gardé les bustes de planche : plus lisibles, et Seth reste facile à distinguer d'Anubis.

## Créer un personnage sur PixelLab (mis de côté pour l'instant)

Sur pixellab.ai, « Create character », mêmes réglages que pour Oya : taille 64, modèle « mannequin », vue de côté (side), 8 directions. Coût : 2 générations par personnage. Il suffit de créer le personnage : Claude récupère ensuite la vue de face depuis ton compte, sans coût. Les animations ne sont pas nécessaires pour les portraits.

Copier-coller une description par personnage :

**Shango**
> Shango, powerful Yoruba god of thunder and lightning, dark brown skin, strong bearded king, red and white beaded crown, red and white bead necklaces, red cloth over one shoulder, bare feet. Exactly ONE object: a wooden thunder axe held in his right hand, head of the axe up. His left hand is empty. No other weapon. Heroic pixel art, warm palette.

**Ogun**
> Ogun, Yoruba god of iron and the forge, dark brown skin, broad muscular blacksmith warrior, short beard, green palm-frond fringe on his shoulders, iron chain necklace, leather strap across the chest, dark wrap trousers, bare feet. Exactly ONE object: a heavy iron machete held in his right hand, blade down. His left hand is empty. No other weapon. Heroic pixel art, warm palette.

**Oshun**
> Oshun, Yoruba goddess of the river and of love, dark brown skin, graceful young woman, golden yellow wrap dress, golden head wrap, many thin gold bracelets, amber bead necklaces, bare feet. Exactly ONE object: a small round golden hand mirror held in her right hand. Her left hand is empty. No weapon. Heroic pixel art, warm palette.

**Tano**
> Tano, Akan god of the Tano river, dark brown skin, strong young warrior god, crown of green river reeds with white cowrie shells, blue and white kente cloth over one shoulder, gold armlets, bare feet. Exactly ONE object: a short spear held upright in his right hand. His left hand is empty. No shield, no other weapon. Heroic pixel art, warm palette.

**Yaa Asantewaa**
> Yaa Asantewaa, Ashanti queen mother and war leader, dark brown skin, mature determined woman, gold and red kente cloth wrapped as a dress, gold headband, heavy gold necklaces and bracelets, sandals. Exactly ONE object: a short curved sword held in her right hand, blade down. Her left hand is empty. No gun, no shield. Heroic pixel art, warm palette.

**Sasabonsam**
> Sasabonsam, monster of the Akan forest folklore, tall thin creature with very long legs ending in hooked feet, dark green-black leathery skin, red glowing eyes, small horns, ragged bat-like wings folded on its back, long clawed hands, hunched pose. No clothes, no weapon. Creature, not human. Heroic pixel art, warm palette.

**Anansi**
> Anansi, the clever spider storyteller of Akan folklore, shown as a slender African man, dark brown skin, sly smile, purple and gold kente cloth, small gold spider pendant, four thin extra spider legs rising from his back behind the shoulders, bare feet. Exactly ONE object: a thin walking stick held in his right hand. His left hand is empty. No weapon. Heroic pixel art, warm palette.

**Asase Yaa**
> Asase Yaa, Akan goddess of the Earth and fertility, dark brown skin, strong motherly woman, green and ochre cloth wrapped as a dress with leaf patterns, head wrap with small leaves, wooden bead necklaces, bare feet. Exactly ONE object: a carved wooden staff topped with green leaves, held in her right hand. Her left hand is empty. No weapon. Heroic pixel art, warm palette.

## Illustrations Hugging Face

Modèle de prompt (format 864×1152, puis recadrage) :

> Digital painting filling the entire canvas edge to edge, no frame, no border, no text. Front-facing bust portrait of *[Légende, description reprise du personnage]*, *[décor lié au mythe]* behind *[him/her]*, warm ember and gold rim light, rich painterly brushwork, stylized game character art, centered, head and shoulders

Le modèle ajoute parfois un cadre ou une marge blanche malgré le prompt : on recadre à la main avant l'export en 480×640.

Égypte (26 décembre) : mêmes réglages. Le modèle ajoute une barbe postiche tubulaire à presque tous les dieux ; celle d'Horus, sous le bec, a été effacée à la main (plumes voisines recopiées).

Seth et Anubis refaits le 27 décembre pour bien les distinguer. Ce qui marche : une vue de profil (« Side profile bust portrait ») et une description sans « Egyptian » ni « headcloth », qui évite la coiffe rayée et la barbe tubulaire.
