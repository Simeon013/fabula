# Fabula · feuille de route

Tout ce qui reste à faire, dans l'ordre prévu, avec les décisions à prendre à chaque étape.
On avance étape par étape : avant de coder une étape, on fait le point sur ses questions ouvertes.
Dernière mise à jour : 24 décembre 2026.

**Où on en est** : le jeu est en ligne et jouable seul, à 2, 3 ou 4 (même appareil ou en ligne). Restent surtout :
1. des parties avec de vrais joueurs, pour valider l'équilibre et l'entraînement ;
2. du nouveau contenu (étape 6), puis l'appli installable (étape 8).

Les étapes ci-dessous gardent les chiffres du moment où elles ont été faites ; les valeurs actuelles des Légendes et du Foyer sont dans « Retours d'une partie entre amis ».

Légende : ✅ fait · 🔨 en cours · ⏳ à faire · ❓ décision à prendre

---

## Déjà fait (rappel)

- ✅ Jeu jouable contre l'IA : partie rapide, sagas des Orishas et des Akan (9 missions).
- ✅ Sauvegarde automatique et bouton « Reprendre » ; 3 difficultés.
- ✅ Règles v2 (40 Ferveur, Foyer 15, dépenses du Foyer), équilibrage Orishas/Akan (~56 %).
- ✅ Personnalités d'IA (équilibrée, fonceur, économe, prudent, chasseur).
- ✅ Mode développeur : IA contre IA à regarder, règles modifiables, tests et tournois, équipes « sur mesure ».
- ✅ Comptes facultatifs (Firebase) : Google ou lien e-mail, sauvegarde en ligne, page de confidentialité.
- ✅ Mode 2 joueurs sur le même appareil (écran de passage, brouillard séparé, +3 Offrandes au second).
- ✅ Test « villages plus utiles » : rejeté, les règles restent telles quelles (le réglage reste dans le mode dev).

---

## Étape 1 · Écran titre et menus ✅ (à valider en jouant)

But : un écran titre vivant et un menu simple, avec des Paramètres.

- ✅ Écran titre animé en code (titre.js) : braises et lueur du feu, fumée, étoiles qui scintillent, étoiles filantes, constellations qui se dessinent tour à tour, léger mouvement de caméra, logo qui flotte.
- ✅ Menu : Reprendre · Jouer (Les sagas / Partie rapide / 2 joueurs) · Paramètres · Comment jouer ; icône Compte dans le coin (point vert si connecté).
- ✅ Paramètres : effets sonores et volume ; difficulté par défaut, vitesse de l'adversaire, confirmation de fin de tour (le brouillard n'est plus réglable : c'est une règle du jeu, on peut toujours le couper en mode dev) ; réduire les animations ; compte ; effacer la partie en cours, remettre les sagas à zéro.
- ✅ Difficulté choisie au lancement (écran de choix des Légendes et écran d'une saga), pré-réglée sur la difficulté par défaut.

Décisions prises : tous les effets d'animation ; sous-menu « Jouer » ; compte dans le coin ET dans les Paramètres ; difficulté au lancement + défaut dans les Paramètres.
Pistes pour plus tard : illustration découpée en plans pour un vrai effet de profondeur ; musique d'ambiance (étape 5) avec son volume.

## Étape 2 · Terrain v3 et nouvelle génération de carte ✅ (à valider en jouant)

But : que le terrain compte vraiment dans les choix tactiques.

- ✅ Fiche « Terrain v3 » validée (`docs/TERRAIN_V3.md`).
- ✅ (2a) Coût de déplacement par terrain : plaine, savane et forêt 1 ; colline, sable et col 2 ; la rivière arrête l'unité, sauf au gué (1) ; eau, mer et montagne infranchissables.
- ✅ (2a) Forêt qui cache (vu seulement par un ennemi collé, jusqu'à ce qu'on attaque) ; colline +1 vision pour tous ; gués sur les rivières (les cols viendront surtout avec la 2b).
- ✅ (2c) Facultés de terrain : Yemoja (eau), Oshun et Tano (rivières), Ochosi (Pisteur, portée sur colline), Ogun (Défricher), Oya (collines et cols), Asase Yaa (collines et sable), Sasabonsam (embuscade, couvert), Anansi (Pont de soie, rivières), Yaa Asantewaa (+1 attaque depuis la forêt). Ajouts et réglages après tournois : voir `docs/TERRAIN_V3.md`.
- ✅ (2b) Génération logique : chaînes de montagnes avec cols, rivières qui descendent vers la mer avec des gués, forêts près de l'eau et au pied des montagnes.
- ✅ (2b) Carte équitable : la moitié rouge est le reflet exact de la moitié verte (symétrie autour du centre) ; seul le décor varie. Petite carte passée à 27×19 pour avoir une vraie case centrale (le grand autel).
- ✅ Lisibilité du terrain : cases colorées selon le coût (ambre, bleu, rouge), légende, nom du terrain au survol ou au toucher, rivières et gués plus visibles.
- ✅ (2d) Tailles de carte au choix au lancement (et par défaut dans les Paramètres, aussi en mode dev) : Petite 27×19 (40 Ferveur, 15 tours, 5 autels), Moyenne 33×23 (50, 18 tours, 7 autels), Grande 41×27 (60, 20 tours, 9 autels). Tournois : ~13,4 / 15,3 / 16,6 tours en moyenne.
- ✅ L'IA comprend les coûts de terrain et la forêt qui cache ; tournois : premier joueur 47 % sur 100 parties (équitable), durée inchangée (~13 tours).

Décisions de l'étape :
- ✅ Coût de déplacement par terrain.
- ✅ Règles communes : forêt qui cache, cols et gués. Les autres avantages de terrain (protection en forêt, colline…) deviennent des facultés données à certaines Légendes (catalogue réutilisable, prévu pour une centaine de Légendes).
- ✅ Facultés seulement pour les Légendes dont le mythe s'y prête.
- ✅ Taille de carte au choix au lancement (Petite par défaut).
- ✅ Détail validé dans `docs/TERRAIN_V3.md` : la colline garde +1 vision pour tous ; répartition des facultés validée.
- 🕒 Points d'intérêt (ruines, bois sacré…) : plus tard.

## Étape 3 · Portraits des Légendes de face 🔧

- ✅ Petits portraits pixel de face (écran de choix, panneau d'unité, liste des fiches) : buste 48×48 pixelisé à partir de l'illustration de la fiche (`tools/bustes.py`, `img/bustes/<clé>.png`). Choisi le 7 décembre pour avancer sans PixelLab ; plus homogène que le mélange avec les vues PixelLab, qui restent en secours (`img/faces/`).
- ✅ Fiche de chaque Légende (bouton « Les Légendes » sur l'écran titre et dans le menu pause, lien « Voir la fiche » sur l'écran de choix) : grande illustration, origine, rôle, stats, pouvoir, passif, faculté de terrain.
- ✅ Illustrations peintes (Hugging Face, Z-Image Turbo, gratuit, ~8 par jour) : `img/legendes/<clé>.webp` en 480×640. Faites : Shango, Ogun, Oshun, Oya, Yemoja, Èṣù, Ochosi, Tano, Yaa Asantewaa, et depuis le 24 décembre Sasabonsam, Anansi et Asase Yaa : les 12 Légendes ont la leur.
- ✅ Même Légende dans les deux camps : sur la carte, la copie du camp « étranger » change de palette (peau et cuir gardés) ; ses portraits gardent l'image et prennent un cadre aux couleurs de son camp avec une marque « II ».
- 🕒 Personnages PixelLab (Shango, Ogun, Oshun, 5 Akan) : mis de côté, on avance sans PixelLab.

Décisions de l'étape :
- ✅ Les deux sources : PixelLab pour les petits portraits pixel, Hugging Face pour les grandes illustrations des fiches.
- ✅ Cadrage : buste de face.
- ✅ Affichage : écran de choix, panneau d'unité, fiches. Pas de gros plan de pouvoir pour l'instant.
- ✅ Doublon : changement de couleur maintenant, vraies tenues alternatives plus tard en bonus.

## Étape 4 · Jeu prêt et jouable 🔨

Décidé le 7 décembre : avant l'appli installable, on rend le jeu lui-même solide.
1. 🔨 Parties complètes jouées en vrai (partie rapide, 2 joueurs, missions des sagas ; ordinateur et téléphone) : noter tout ce qui accroche, puis corriger.
   Constats du 7 décembre (parties pilotées par de vrais clics à 390×844, 844×390 et 1280×800) :
   - ✅ Téléphone : les unités près du bas de la carte restaient cachées sous le panneau, impossibles à toucher. La caméra tient maintenant compte de l'interface.
   - ✅ Le coin de la carte caché par la mini-carte (souvent le Foyer adverse) peut défiler.
   - ✅ Téléphone à l'horizontale : seules 3 entrées de la barre des Légendes étaient visibles. Deux colonnes, et un fondu quand la barre déborde.
   - ✅ Missions « vaincre » : l'encadré Objectif proposait de prendre un autel au lieu d'aller combattre.
   - ✅ Téléphone : la description du pouvoir était coupée. Toucher le texte le déplie ; toucher le portrait ouvre la fiche.
   - ✅ Police : le F de Pixelify Sans ressemblait au P en petit (« Foudre » se lisait « Poudre »), et le 5 au S. Trois polices, chacune son rôle : Pixelify Sans (titres, boutons), Tiny5 (chiffres, étiquettes courtes), Jersey 10 (phrases).
   - ✅ Téléphone en portrait : le haut (ressources + encadré Objectif avec légende) et le bas (panneau) laissaient environ un tiers de l'écran à la carte. Sur téléphone, l'encadré Objectif n'affiche plus que l'objectif ; le bouton « ? » déplie l'astuce et la légende (dépliées aux 2 premiers tours tant que le joueur n'a pas choisi, puis son choix est retenu).
   - ✅ Le bouton « Invoquer » paraissait actif même sans assez d'Offrandes. Il est grisé (avec « 8/10 » sur ordinateur) mais reste touchable : la liste des Légendes s'ouvre et dit combien il manque.
   - ✅ Premier lancement : l'aide est devenue 6 cartes courtes illustrées (point 3).
   - ✅ Aucune erreur JavaScript ; partie rapide, 2 joueurs et missions jouables jusqu'au bout.
2. ✅ Équilibre et IA (Orishas et premier joueur autour de 58 %, prises de Foyer rares, IA qui n'utilise pas Défricher).
   Décidé le 7 décembre : IA et équilibre à parts égales ; viser environ moitié des victoires aux autels, moitié par prise du Foyer ; un tirage au sort décide qui commence ; la nouvelle IA devient la difficulté Normale (Facile garde l'IA naïve, Difficile garde ses bonus).
   Mesure de départ (800 parties IA contre IA, carte petite) : Orishas 57 %, premier joueur 64 %, prises de Foyer 2 sur 800.
   - ✅ Qui commence : un cauri est lancé avant la partie rapide et la partie à 2 joueurs (ouvert : vert ou toi ; fermé : rouge ou l'ordinateur). À 2 joueurs, celui qui joue en second reçoit +3 Offrandes. Les missions des sagas commencent toujours par le joueur.
   - ✅ IA Normale : Ogun défriche (forêt qui barre sa route ou qui cacherait un ennemi près de ses autels) ; l'IA passe au siège du Foyer adverse quand elle perd la course à la Ferveur, que son armée est plus forte (×1,1) ou que le Foyer adverse est affaibli. L'IA Facile garde l'ancien comportement.
   - ✅ Règles du Foyer (parties rapides et 2 joueurs) : solidité 6 au lieu de 15, renforcement +2 au lieu de +3, et le Foyer tombe dès que sa solidité arrive à 0 (plus besoin d'y entrer). Les missions des sagas gardent un Foyer de 15 et l'ancienne règle.
   - Mesure après réglage (600 parties IA Normale contre IA Normale, carte petite, premier joueur alterné, 5 Orishas tirés parmi 7) : Orishas 46 %, premier joueur 63 % (d'où le tirage), victoires Foyer 49 %, Ferveur 37 %, fin du temps 15 %, ~12 tours. Carte moyenne : Orishas 45 %, Foyer 35 %. Carte grande : Orishas 63 %, Foyer 15 % (déséquilibre déjà présent avant, à reprendre).
3. ✅ Prise en main : comprendre quoi faire dès le premier tour.
   Décidé le 7 décembre : conseiller la saga au premier lancement ; aide en cartes courtes illustrées ; guides en jeu (chemin du 1er autel, Fin du tour, Foyer menacé, premier pouvoir).
   - ✅ Premier « Partie rapide » (aucune mission jouée) : écran « Première partie ? » qui propose la mission « Le premier autel » ou la partie rapide quand même. Le long texte d'aide ne s'ouvre plus tout seul.
   - ✅ « Comment jouer » : 6 cartes (Gagner, Autels, Se déplacer, Combattre, Foyer, Terrain), chacune avec une capture du jeu, à faire glisser ou avec ‹ ›. Images dans img/aide/.
   - ✅ Guides des 3 premières parties rapides (et toujours en mission) : pointillés dorés de la Légende jusqu'à l'autel visé (tours 1 à 3) ; bulle « Fin du tour » la première fois que tout le monde a joué ; bulle « Essaie le pouvoir » (dès le tour 2, quand il a une cible). Chaque bulle ne s'affiche qu'une fois.
   - ✅ Foyer menacé (toujours) : l'encadré passe en rouge « Danger · Ton Foyer est menacé : X peut l'attaquer au prochain tour », et le Foyer clignote en rouge dans la barre des Légendes.
4. ⏳ Finitions visibles.
   - ✅ Soldats : vrai coup de lance (lance levée pendant l'élan, pointée à l'horizontale pendant la poussée). Outil : tools/soldats_anim.py.
   - ✅ Chute du Foyer animée (il tremble, s'enfonce et brûle, grondement) avant l'écran de fin.
   - ✅ Écran de fin : Légende du match (portrait, dégâts, autels pris, Légendes oubliées), barre de Ferveur, tuiles de stats.
   - ✅ Images de l'aide refaites (scènes placées à la main sur une carte fixe). Outil : tools/aide_images.js.
   - ✅ Étiquettes de la carte et chiffres flottants en Tiny5 : en Pixelify 8 px, « +2 » se lisait « +8 ».
   - ✅ Portraits akan (Yaa Asantewaa, Sasabonsam, Anansi, Asase Yaa) avec Hugging Face, même style que les Orishas.

## Étape 5 · Son ⏳

- ✅ Sons par type d'arme et son unique par pouvoir (sfx.js, synthétisés), réverbération légère, impacts et élans retravaillés.
- ✅ Sons ajoutés : invocation, recrutement, retour d'une Légende oubliée, défrichage, cauris du tirage, alerte « Foyer menacé ».
- ✅ Musique composée en code (music.js) : thème de l'écran titre, boucle de partie avec couche de tension (Foyer menacé, fin proche). Paramètres : Son activé/coupé, curseurs Musique et Effets.
- ✅ Comparé avec des morceaux libres d'OpenGameArt dans la Bible (onglet Sons) et choisi : **Krakatoa** (CC0) sur l'écran titre, **Tribal · Of Far Different Nature** (CC0) pendant la partie. Les fichiers sont dans `sons/`, crédités dans les Paramètres.
- ✅ Mode dev, onglet **Son** : changer la musique de chaque moment (morceau en fichier ou musique composée en code), ajouter les tambours de tension par-dessus, tester la tension, jouer chaque effet. Bouton **Copier mes réglages dev** (onglets Son et Règles) pour envoyer ses réglages et les rendre officiels.

Décisions de l'étape :
- ✅ Source : sons synthétisés ; musique composée en code et/ou morceaux libres selon l'écoute.
- ✅ Deux musiques : écran titre et partie (avec tension).

## Étape 6 · Contenu ⏳

- ✅ 25 décembre : **saga d'Égypte**. 7 Légendes (Horus, Isis, Osiris, Seth, Anubis, Sekhmet, Sobek), 6 missions en 2 chapitres, 7 défis d'entraînement.
  - Nouveaux objectifs : rejoindre un lieu, prendre des autels différents, protéger une Légende, affaiblir un chef avant de le vaincre (voile violet), prendre de l'avance en Ferveur.
  - Sprites sans PixelLab : une planche de 4 poses par Légende (Hugging Face, gratuit), découpée par `tools/planche.py`. Méthode dans `docs/PORTRAITS.md`.
  - ✅ 28 décembre : ces sprites sont remplacés par des personnages **sculptés en code** (`tools/sculpte/`), 12 images par mouvement. Méthode retenue pour toutes les Légendes, avec une liste de contrôle dans `docs/PORTRAITS.md`.
  - Équilibre : tournois de 500 à 700 parties entre ordinateurs, équipes tirées parmi les 19. Chiffres dans « Équilibrage » ci-dessous.
- ✅ Écran d'équipe : on mélange les trois panthéons en partie rapide et à deux, et on choisit le panthéon d'en face.
- ✅ Illustrations peintes des 7 Légendes d'Égypte (26 décembre) : les 19 Légendes ont la leur.
- ✅ 29 décembre : **chapitre 2 des Orishas et des Akan** (8 missions, 23 au total). Les trois sagas ont maintenant une fin.
  - Orishas, « Le fer et le miel » : La rivière oubliée, La forge éteinte, Le chemin d'Ogun, Sept voix, un seul feu. Oshun et Ogun entrent enfin dans leur saga.
  - Akan, « Le Tabouret d'or » : Le pot de la sagesse, Tano contre la Mort, La reine se lève, Le Tabouret caché. Les deux dernières racontent la guerre de 1900 : en face, seulement des soldats du gouverneur, et la vraie fin.
  - Nouveaux objectifs : faire tomber le Foyer adverse (`foyer`), arriver avant l'ombre d'Owuo (`course`), porter un objet jusqu'à une cachette (`porter`), jouer sans recruter (`noBuy`).
  - L'écran d'une saga s'ouvre sur la prochaine mission à jouer.
- ✅ 30 décembre : **saga du Vodun** (peuples fon et éwé). 7 Légendes (Mawu-Lisa, Legba, Heviosso, Gu, Sakpata, Dan, Mami Wata), 6 missions en 2 chapitres (29 au total), une épreuve par Légende.
  - Nouveaux objectifs : passer par plusieurs lieux (`parcours`), allumer des feux de forge (`forge`), sécheresse (`seche`), crue (`crue`).
  - Personnages : dessin généré gratuitement sur la machine, réduit à la taille du jeu, découpé puis animé en code (`tools/pantins/`). Planches fines (cases de 160 px) dans `<clé>/flux/`. Anciennes versions gardées.
  - Grands effets de pouvoir dans `vodun.js` : la scène s'assombrit et le Vodun agit en grand.
  - Équilibre : 682 parties entre ordinateurs, toutes terminées ; de 42 à 59 % de victoires pour les 26 Légendes.
  - Religion bien vivante : aucun Vodun montré comme un monstre, aucun rituel représenté.
- ✅ 30 décembre : **nouveau menu des Légendes** (choix d'équipe et présentation). Chaque Légende se montre en plein jeu dans une petite scène (`vitrine.js`), avec ses chiffres, son pouvoir et son illustration.
- ⏳ Illustrations peintes des Vodun d'après leurs nouveaux personnages : Legba, Heviosso, Gu, Sakpata et Dan faites, les 2 autres en cours (anciennes gardées dans `tools/planches/legendes_v1/`).
- ⏳ Rendre les pouvoirs des Orishas, des Akan et de l'Égypte aussi spectaculaires que ceux des Vodun.
- ⏳ Prochaines sagas, dans l'ordre décidé : 1) Grèce, 2) Nordiques, 3) Asie, un pays à la fois. Rome et le Mandé (Soundiata Keita…) plus tard.
- ⏳ Plus de Légendes akan (5 seulement).
- ✅ 28 décembre : les 5 Akan sculptés en code (Tano, Yaa Asantewaa, Sasabonsam, Anansi, Asase Yaa).
- ✅ 28 décembre : Shango, Ogun et Oshun sculptés en code, têtes de profil dessinées à la main. Anciennes versions gardées (`?anciens`).
- ✅ 28 décembre : la tête tourne avec le corps (danse d'Oshun). Têtes redessinées aussi pour Yaa, Asase, Tano, Anansi, Isis et Osiris ; les têtes d'animaux et Sasabonsam vérifiés et gardés.
- ✅ Sculpter en code Oya, Yemoja, Èṣù et Ochosi (28 décembre) : les 19 Légendes ont 12 images par mouvement, dans le même style. Pouvoir et touché d'Ochosi dessinés pour la première fois. Anciennes planches gardées dans `<clé>/pixellab/`.
- ✅ 28 décembre : un visage et un teint par Légende, couleurs plus sobres, Oya et Yemoja retrouvent la tête et la tenue de leur première version. Version précédente gardée dans `<clé>/v1/` (`?v1`).
- ✅ Facultés de terrain partagées : décision du 29 décembre, on garde. Deux divinités du même domaine (la mer, par exemple) peuvent avoir la même faculté, même dans deux panthéons. Ce qui doit rester unique : le pouvoir, le style et le design.

Décisions de l'étape :
- ✅ Ordre des sagas (29 décembre) : finir Orishas et Akan, puis Vodun, Grèce, Nordiques, Asie ; Rome et Mandé plus tard.
- ❓ Pour chaque nouvelle saga : histoires et Légendes, à valider avant de coder.
- ✅ En mode 2 joueurs, chacun choisit librement dans les trois panthéons.

## Retours d'une partie entre amis (23 déc.)

Plan choisi : 1) lisibilité, 2) équilibre (statistiques plus hautes, Sasabonsam ramené dans la moyenne, tournoi automatique), 3) Entraînement (leçons guidées, défis, partie libre), 4) mode 4 joueurs.

**1. Lisibilité ✅**
- Camps **bleu contre rouge** (au lieu de vert contre rouge, que les daltoniens confondent) : soldats, Foyers, barres de vie, textes « joueur bleu ».
- **Socle rond** de la couleur du camp sous chaque Légende et chaque escouade, et **coins de case** de la même couleur.
- Même Légende des deux côtés : la copie prend la couleur de son camp, ou du violet si l'original la porte déjà (Shango, déjà en rouge).
- **Autel** dessiné sur sa propre case : cadre de la couleur du camp qui le tient (or s'il est libre), pierre et flamme de Ferveur posée dessus, étiquette reliée à la case par une pointe. Les repères vers les autels hors de l'écran sont des pastilles rondes avec une flèche et le mot « autel ».
- **Dernier récit** : message dans le journal la première fois qu'il est possible, fenêtre d'explication avant de l'utiliser, bannière et étincelles sur chaque Légende rechargée. Expliqué aussi dans l'aide (carte Gagner).

**2. Équilibre ✅**
- Statistiques hautes et resserrées, la différence vient surtout des pouvoirs : PV 8 à 10 (4 à 9 avant), attaque 2 ou 3 (1 à 3 avant), déplacement 4 ou 5.
  - 10 PV, 2 ATQ : Ogun, Yemoja, Asase Yaa. 9 PV, 3 ATQ : Shango, Tano, Yaa Asantewaa, Sasabonsam. 9 PV, 2 ATQ, 5 DEP : Oya, Anansi. 8 PV, 2 ATQ : Èṣù (5 DEP), Ochosi (tir à 3 cases), Oshun (soin, frappe à 2 cases). Soldats : 4 PV, 1 ATQ.
- Soins 4 PV (Oshun et Foyer), bouclier de Yemoja 5 PV, solidité du Foyer 10 (6 avant).
- 25 décembre, avec les 19 Légendes : trois tournois (1 464 parties au total, avec de petites retouches entre chaque : Isis, Seth et Osiris). Victoires quand la Légende est sur la carte au départ : 42 à 58 %. Les plus faibles : Osiris et Ogun ; à surveiller avec de vrais joueurs.
- Tournois ordinateur contre ordinateur, équipes de 5 tirées parmi les 12 Légendes. Avant (600 parties) : 40 à 57 % de victoires selon la Légende. Après (480 parties, marge d'environ ±5 points) : 44 à 53 %. Fins de partie : 57 % Ferveur, 43 % Foyer.
- ✅ Avantage du premier joueur : le second reçoit maintenant **+3 Offrandes et +4 Ferveur** (2 joueurs, en ligne, et contre l'ordinateur sauf en facile). Tournoi de 1 500 parties : le premier gagne 58 % des parties sans la Ferveur, 56 % avec +2, 49 % avec +4 (±4 points). Autre cause corrigée : les renforts bleus arrivaient derrière leur Foyer et les rouges devant ; ils arrivent maintenant des deux côtés vers le centre (bleu 49 %, ±3). Dans ce tournoi, les 12 Légendes sont entre 48 et 52 %.
- Missions de saga jouées par l'ordinateur (16 fois chacune) : toutes restent gagnables, à peu près au même rythme qu'avant. La dernière mission des Orishas (m5) semble plus facile (14 victoires sur 16, contre 5 sur 12 avant).

**3. Entraînement ✅ (à valider en jouant)**
- Nouveau menu « Entraînement » (`entrainement.js`), proposé au premier « Jouer » avec un bouton Passer.
- **6 leçons** au départ (7 depuis l'ajout du terrain, voir plus bas) : se déplacer, attaquer, prendre un autel, utiliser un pouvoir, Foyer et Offrandes, gagner. Écran assombri, doigt sur la case ou le bouton, seul ce geste est accepté ; puis un exercice sans aide.
- **6 puzzles en un tour**, **12 épreuves** (une par Légende), avec un indice en cas d'échec. Chaque solution est rejouée par un test automatique, qui vérifie aussi que ne rien faire échoue.
- **Survie** : vagues de plus en plus fortes contre le Foyer, avec un record. L'ordinateur tient 7 à 9 tours.
- **Partie libre** : adversaire immobile ou facile, sans limite de tours, 80 Offrandes.
- Progression gardée sur l'appareil seulement (pas encore liée au compte). Une partie en cours n'est pas effacée.

**4. Trois ou quatre joueurs ✅ (à valider en jouant)**

- ✅ **3 ou 4 joueurs** (menu Jouer), sur le même appareil et contre l'ordinateur : chaque couleur (bleu, rouge, jaune, blanc) est un joueur, un ordinateur ou vide.
- ✅ **Chacun pour soi** (30 Ferveur) ou **2 contre 2** (bleu et blanc contre rouge et jaune, 50 Ferveur à deux, vue partagée, les pouvoirs sur les alliés touchent aussi le partenaire). 14 tours au plus.
- ✅ 3 Légendes chacun : 2 sur la carte, 1 à invoquer.
- ✅ Foyer tombé : le joueur quitte la partie, celui qui l'a fait tomber gagne 6 Ferveur.
- ✅ Carte carrée de 25 × 25 : un quart dessiné puis tourné quatre fois, donc quatre départs identiques. 9 autels.
- ✅ Tournoi ordinateur contre ordinateur (Ferveur de départ selon l'ordre de jeu) : à 4, 22 à 27 % de victoires selon l'ordre et 22 à 28 % selon le coin (153 parties) ; à 3, 28 à 36 % (130 parties) ; en équipes, 51/49 (110 parties). Environ 11 tours. Presque toutes les parties se gagnent à la Ferveur.
- ✅ **En ligne à 3 ou 4** (`enligne4.js`, En ligne > À 3 ou 4 joueurs) : un salon avec un code ou un lien, chacun choisit ses 3 Légendes et peut changer de place ; l'hôte lance dès 2 personnes, l'ordinateur prend les places libres.
- ✅ Joueur parti ou absent : l'ordinateur joue à sa place et la partie continue ; il peut reprendre sa place en revenant. Le tour de l'ordinateur est joué par l'écran du prochain joueur.
- ✅ Règles de sécurité `parties4` testées sur l'émulateur (32 essais, dont les triches). Publiées dans la console Firebase et vérifiées sur le vrai site, à 4 personnes (23 déc.).
- ⏳ Plus tard : trouver des adversaires au hasard à 3 ou 4 (pour l'instant, sur invitation).

**Aperçu des attaques ✅** : dégâts, riposte et vie restante avant de frapper, y compris pour les pouvoirs qui blessent (Foudre, tir d'Ochosi, charge de Tano, Sasabonsam, Oya). À la souris : au survol. Au doigt : un toucher montre, un second attaque (réglable dans les Options).

**Marqueur « peut encore agir » ✅** : losange plein au-dessus des unités qui n'ont pas bougé, creux si elles peuvent encore attaquer ou lancer leur pouvoir ; leur nombre s'affiche sur « Fin du tour ».

**Revanche en ligne ✅** (à 2, 3 ou 4) : bouton sur l'écran de fin, l'autre joueur voit la proposition en direct ; on garde ou on change ses Légendes. À 2 : score des manches, et celui qui jouait en second commence. À 3 ou 4 : le salon rouvre, chacun retrouve sa place. Sans changement des règles Firestore (le nouveau code se déduit de l'ancien).

**Réactions rapides en ligne ✅** (à 2, 3 ou 4) : bouton « Réagir », 8 messages prêts, jamais de texte libre ; une toutes les 4 secondes ; on peut les couper. Fichier `reactions.js`, règle `reagit()` dans `firestore.rules` (publiée dans Firebase le 23/12/2026).

**Menu « Jouer » illustré ✅** : cartes en deux groupes (Seul, À plusieurs) au lieu d'une liste ; images composées par `tools/cartes_menu.py`.
Depuis le 23/12/2026, c'est aussi l'écran d'accueil : « Reprendre » en haut, Légendes / Aide / Réglages en bas. L'accueil au feu de camp (un seul bouton « Jouer », puis les leçons proposées) ne s'affiche qu'à la première visite.

**Moins de clics ✅** : partie rapide en 2 clics (4 avant). Le cauri part tout seul (un toucher l'accélère) ; équipe, difficulté et taille de carte sont mémorisées ; « Rejouer » relance aussitôt avec les mêmes réglages. Équipes gardées à part : partie rapide, en ligne, 3 ou 4 joueurs.

**Toutes les pages revues ✅** : retour toujours en haut à gauche, fermer en haut à droite, visibles même en faisant défiler (touche Échap aussi). « Au combat » toujours visible. « Les sagas » ouvre directement la dernière saga (« Autres sagas » pour la liste). Le bandeau d'objectif ne couvre plus le menu.

**Entraînement ✅** : nouvelle leçon « Le terrain » (7 leçons), mémo des cases dans l'Aide (vignettes : `tools/tuiles_aide.js`). « Quitter » devient une petite croix, « Recommencer » une icône qui n'apparaît qu'après un premier geste. L'exercice suit la leçon sans fenêtre, l'indice s'affiche tout seul au deuxième échec.

**Corrigé** : le pouvoir d'Anansi échangeait les places deux fois (animation puis règle), donc ne faisait rien. Une animation ne doit jamais changer `u.x`/`u.y`, seulement `u.px`/`u.py`.

## Étape 7 · Multijoueur en ligne 🔨

Décidé le 8 décembre : partie en direct avec un temps par tour ; règles de sécurité Firebase (gratuit) contre la triche ; on peut jouer en invité, sans compte ; code ou lien à partager **et** adversaire au hasard.
- ✅ Bouton **En ligne** (menu Jouer) : ton nom, taille de carte, temps par tour (1, 2 ou 3 min).
- ✅ **Inviter un ami** : un code de 6 lettres et un lien (`?partie=CODE`) à envoyer ; la partie commence dès qu'il arrive. **Rejoindre avec un code** depuis le même écran.
- ✅ **Trouver un adversaire** : rejoint la plus ancienne partie en attente, sinon propose la sienne aux prochains joueurs (si deux joueurs cherchent en même temps, le plus récent rejoint l'autre).
- ✅ Comme le mode 2 joueurs : celui qui crée la partie joue les Orishas (il choisit ses 5 Légendes), celui qui rejoint joue en rouge ; un cauri décide qui commence, le second reçoit +3 Offrandes et +4 Ferveur. Chacun garde son brouillard.
- ✅ L'écran de l'adversaire rejoue chaque action (déplacements, attaques, pouvoirs) puis se cale sur l'état exact envoyé : pas de décalage possible entre les deux écrans.
- ✅ Temps par tour affiché en haut. Temps écoulé : le tour se termine tout seul ; deux fois de suite : partie perdue. Écran fermé : l'adversaire gagne 30 secondes après la fin du temps.
- ✅ Abandon (menu Pause), reprise après un rechargement de la page (« Reprendre la partie en ligne »).
- ✅ Règles de sécurité (`firestore.rules`) : seul le joueur dont c'est le tour peut écrire, personne ne peut changer les réglages de la partie, ni se déclarer vainqueur sans raison. Testées sur l'émulateur Firebase.
- ✅ Console Firebase : connexion **Anonyme** activée, règles publiées (à republier après chaque changement de `firestore.rules`).
- ✅ Retours du premier essai PC ↔ téléphone (8 déc.) :
  - le joueur qui rejoint choisit ses 5 Légendes **après** avoir ouvert le lien, parmi tous les panthéons (Orishas et Akan) ;
  - lisibilité : phrases, sous-titres et nombres en Jersey 10, chiffres des titres redessinés (le 5 ressemblait à un 8, le 2 à un 8) ;
  - téléphone : panneau du bas compact, boutons sur une ligne qui défile, panneau masqué pendant le tour adverse ; plus de reflet bleu au toucher ;
  - plein écran au premier toucher sur Android (réglable dans Paramètres > Affichage ; impossible sur iPhone avant l'étape 8) ;
  - après une mise en veille, l'écran vérifie l'état réel de la partie avant de déclarer une victoire ;
  - en rechargeant la page en pleine partie (en ligne ou non), le jeu propose de la reprendre.
- ⏳ Plus tard : parties « par correspondance » sur plusieurs jours, liste de ses parties en cours.

Technique : Firestore (pas de Realtime Database) : un document `parties/{CODE}` par partie, réécrit après chaque action du joueur actif (actions + état complet). Tests locaux : émulateurs Firebase (`localStorage fabula-emu=1` sur localhost).

## Étape 8 · Appli installable sur téléphone ⏳ (repoussée)

- ⏳ Icône sur l'écran d'accueil, plein écran, jeu jouable hors ligne (manifeste + service worker).

Décisions de l'étape :
- ❓ Nom court sous l'icône, couleur de la barre d'état.
- Repoussée le 7 décembre : le jeu marche déjà dans le navigateur du téléphone, et le hors-ligne compliquerait les mises à jour tant que le jeu change souvent. À faire juste avant de montrer le jeu.

---

## À reprendre au fil de l'eau

- ✅ 23 décembre : débordements corrigés (noms longs, barre d'équipe, tablette, petits téléphones). Avant de publier un changement d'interface : `node tools/verif_pages.js LxH` à 320, 360, 390, 412, 768, 844, 860, 1003 et 1280 de large.
- ✅ 23 décembre : plus de flash au chargement (le bon menu, le logo et les boutons sont là dès la première image ; `tools/textures.js` les écrit dans la page) ; mise en page commune à tous les menus (Compte, En ligne, équipe, sagas, Réglages), en colonnes sur téléphone couché.
- ✅ Le soldat attaque maintenant avec la lance.
- ✅ Victoires par chute du Foyer : environ la moitié des parties après l'équilibrage (étape 4, point 2). IA « économe » encore à vérifier.
- ⏳ Valider le bonus du second joueur (+3 Offrandes, +4 Ferveur) avec de vraies parties à 2.
- ✅ 24 décembre : la Bible reprend les règles et les chiffres du jeu pour les 12 Légendes ; les 37 autres y sont marquées « Proposition » (chiffres d'avant le rééquilibrage, à remonter avant de les ajouter).
- ✅ Les Orishas gagnaient ~58 % des parties IA contre IA, le premier joueur aussi : voir étape 4, point 2 (tirage au cauri, nouvelles règles du Foyer).
- ✅ L'IA utilise « Défricher » (Ogun).
- ✅ Même Légende dans les deux camps : changement de couleur fait (étape 3) ; tenues alternatives dessinées plus tard.
- ⏳ Plus tard : un nom de domaine à toi à la place de github.io ; éventuellement des mentions légales.
