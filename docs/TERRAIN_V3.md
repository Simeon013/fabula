# Fiche « Terrain v3 » (validée, en place dans le jeu)

La fiche garde les choix d'origine et les réglages faits après les tournois. L'état du projet est dans la [feuille de route](FEUILLE_DE_ROUTE.md).

But : que le terrain compte vraiment dans les choix tactiques, sans rendre le jeu plus difficile à lire.

Ce que tu as déjà décidé :
- un coût de déplacement par terrain ;
- règles communes à tous : forêt qui cache, cols et gués ;
- les avantages de terrain (protection en forêt, colline…) deviennent des **facultés** données à certaines Légendes : c'est un catalogue réutilisable, prévu pour une centaine de Légendes ;
- facultés seulement pour les Légendes dont le mythe s'y prête ;
- taille de carte au choix au lancement.

## 1. Les terrains

| Terrain | Coût | Effet commun | Aujourd'hui |
|---|---|---|---|
| Plaine, savane | 1 | — | pareil |
| Sable (rivage) | 2 | — | coût 1 |
| Forêt | 1 (avant : 2) | **cache** l'unité (voir plus bas) | −1 aux dégâts reçus pour tous |
| Colline | 2 | +1 vision | +1 vision pour tous |
| Rivière | on y entre, mais on s'y arrête | — | pareil |
| **Gué** (nouveau) | 1 | passage sûr sur une rivière | n'existe pas |
| **Col** (nouveau) | 2 | seul passage à travers une chaîne de montagnes | n'existe pas |
| Eau peu profonde | infranchissable | (sauf facultés) | pareil |
| Mer profonde, montagne | infranchissable | — | pareil |

Exemple : avec 4 de déplacement, une Légende traverse 4 cases de plaine, ou 2 cases de forêt, ou 1 de plaine puis 1 de forêt puis 1 de plaine.

**Forêt qui cache.** Une unité en forêt n'est vue que par un ennemi collé à elle. Si elle attaque, elle se dévoile jusqu'à la fin du tour suivant de l'adversaire. Aujourd'hui, seul Sasabonsam a ce pouvoir : il reçoit donc une nouvelle faculté (Embuscade, plus bas).

✅ **Colline** : elle garde +1 vision pour tous (décidé).

## 2. Catalogue des facultés de terrain

Un catalogue court, que chaque nouvelle Légende pourra piocher :

| Faculté | Effet |
|---|---|
| Enfant des eaux | Se déplace sur l'eau peu profonde et les rivières sans s'arrêter (coût 1). |
| Ami des rivières | Ne s'arrête pas sur les rivières. |
| Pas de la forêt | La forêt coûte 1. |
| Couvert | −1 aux dégâts reçus en forêt. |
| Embuscade | Peut attaquer depuis la forêt sans se dévoiler. |
| Œil des hauteurs | Sur une colline : +1 vision et +1 portée. |
| Pied sûr | Collines et sable coûtent 1. |
| Porté par le vent | Collines et cols coûtent 1. |
| Défricheur | Action : transforme une forêt voisine en plaine. |

## 3. Qui reçoit quoi (proposition)

| Légende | Faculté | Pourquoi dans le mythe |
|---|---|---|
| Yemoja | Enfant des eaux | Mère des eaux et de l'océan |
| Tano | Ami des rivières (déjà le cas) | Dieu de la rivière Tano |
| Oshun | Ami des rivières | Orisha de la rivière |
| Ochosi | Pas de la forêt + Œil des hauteurs | Chasseur de la brousse |
| Ogun | Défricheur | Ouvre le chemin dans la brousse avec son coutelas |
| Oya | Portée par le vent (collines et cols à 1) | Orisha des vents |
| Sasabonsam | Embuscade + Couvert | Monstre caché dans les arbres |
| Asase Yaa | Pied sûr (garde aussi son pouvoir de faire pousser la forêt) | Déesse de la Terre |

| Anansi | Fils de la forêt (Pas de la forêt) | L'araignée vit dans les arbres de la forêt |
| Yaa Asantewaa | Guerrière de la forêt (Pas de la forêt) | La guerre ashanti s'est menée dans la forêt |

Shango et Èṣù n'ont pas de faculté de terrain : leur force est ailleurs.

Ajouts après tournoi (2c) : Anansi et Yaa Asantewaa, et Oya allégée (voir les notes de la 2c).
Plus tard, quand l'Égypte arrivera, on ajoutera le désert, le Nil et des facultés comme « Fils du désert ».

✅ Répartition validée.

## 4. Génération de la carte

Aujourd'hui la carte est un bruit aléatoire : les montagnes, l'eau et les forêts tombent un peu n'importe où. La nouvelle génération suivra une logique :

1. **Relief** : une ou deux chaînes de montagnes, entourées de collines, avec 1 à 3 **cols**.
2. **Eau** : la mer sur un ou deux bords ; des rivières qui descendent des montagnes vers la mer, avec un **gué** toutes les 5 à 7 cases.
3. **Végétation** : de grandes forêts près de l'eau et au pied des montagnes ; de la savane dans les zones sèches.
4. **Équité** : la moitié rouge est le reflet de la moitié verte (symétrie par rapport au centre), avec de petites variations de décor seulement. Les deux Foyers, les villages et les autels sont placés à égalité. C'est indispensable pour le mode 2 joueurs.
5. **Contrôles** : chaque carte est vérifiée (chemin entre les Foyers, assez de place pour les villages) ; si elle échoue, on en tire une autre.

## 5. Tailles de carte

| Taille | Cases | Durée visée |
|---|---|---|
| Petite (par défaut) | 27×19 (en ligne) | ~20 min |
| Moyenne | 33×23 | ~30 min |
| Grande | 41×27 | ~40 min |

Le choix se fait au lancement, comme la difficulté. Le nombre de villages, d'autels et peut-être de tours s'adapte à la taille ; les durées seront vérifiées par des tournois IA contre IA.

Des tailles impaires, pour que la carte ait une vraie case centrale (le grand autel, à égale distance des deux Foyers). Les sagas utilisent aussi ces cartes, en taille Petite.

## 6. Ordre de travail

1. ✅ **2a · Règles** (en ligne, à tester) : coûts de déplacement, forêt qui cache, gués et cols, retrait des bonus généraux ; l'IA apprend à les utiliser ; tournoi IA pour vérifier l'équilibre.
2. ✅ **2b · Nouvelle génération** des cartes, en miroir (en ligne, à tester).
3. ✅ **2c · Facultés** des Légendes (en ligne, à tester), avec leur description dans la fiche de chaque Légende.
4. ✅ **2d · Tailles** de carte et tournois de durée (en ligne, à tester).

Après chaque sous-étape : mise en ligne, et tu testes avant la suivante.

Notes de la 2a :
- Sasabonsam a déjà reçu Embuscade + Couvert (son ancien pouvoir « invisible en forêt » est devenu la règle de tous).
- L'IA ne voit pas non plus les unités cachées en forêt.
- Tournoi IA (40 parties avant / après) : équilibre inchangé (~50/50, ~13 tours), 3 à 4 gués par carte.
- Les cols sont encore rares (0,1 par carte) car les montagnes actuelles sont des taches : ils viendront avec la nouvelle génération (2b).

Notes de la 2b :
- Symétrie autour du centre : la moitié rouge est le reflet exact de la moitié verte, seul le décor varie.
- 1 ou 2 chaînes de montagnes par moitié (dont parfois une près du centre), avec 1 ou 2 cols chacune ; jusqu'à 2 rivières par moitié, un gué toutes les 5 cases.
- Environ 4 cols et 5 gués par carte ; 300 cartes générées sur 300 essais.
- 100 parties IA : premier joueur 47 %, ~13 tours ; les Orishas gagnent ~60 %, comme avant (voir « À reprendre » dans la feuille de route).
- Les parties en cours commencées avant la 2b ne peuvent pas être reprises (format de carte différent).

Notes de la 2c :
- Les fiches montrent maintenant le passif et la faculté de terrain (écran de choix, Foyer, fiche de l'unité).
- Ogun : bouton « Défricher » (utilise son action) ; son passif « Défricheur » (soldats moins chers) s'appelle maintenant « Armurier ».
- Tournois (100 à 200 parties IA par version) : avec la liste validée, les Orishas montaient à 73 % (contre ~60 % avant le terrain). Oya « tout coûte 1 » faisait presque tout l'écart (64 % sans elle) ; Ochosi ne changeait rien.
- Retenu : Oya allégée (collines et cols à 1) + Anansi et Yaa Asantewaa à l'aise en forêt → Orishas 59 %, premier joueur 53 % (200 parties), soit le niveau d'avant.
- L'IA n'utilise pas encore « Défricher ».

Notes de la 2d :
- Choix « Carte : Petite / Moyenne / Grande » sur l'écran de choix des Légendes (aussi en 2 joueurs), valeur par défaut dans les Paramètres, et en mode dev (Regarder).
- Plus la carte est grande, plus il y a de chaînes, de rivières et d'autels (5, 7 puis 9).
- Avec autant d'autels, la Ferveur montait aussi vite partout (~13 tours quelle que soit la taille). L'objectif grandit donc avec la carte : 40 / 50 / 60 Ferveur, en 15 / 18 / 20 tours. Durée mesurée : 13,4 / 15,3 / 16,6 tours.
- Les missions des sagas restent en taille Petite.

Retour après les premières parties (7 décembre) :
- La forêt bloquait trop et on ne comprenait pas pourquoi. Décision : **la forêt coûte 1** ; elle garde seulement le pouvoir de cacher.
- Les facultés « à l'aise en forêt » deviennent inutiles et sont remplacées :
  - Ochosi : **Pisteur** (repère les unités cachées en forêt jusqu'à 2 cases), garde Œil des hauteurs ;
  - Anansi : **Pont de soie** (ne s'arrête pas sur les rivières) ;
  - Yaa Asantewaa : **Guerrière de la forêt** (+1 attaque quand elle attaque depuis une forêt).
- Lisibilité : quand une unité est sélectionnée, les cases accessibles sont colorées (claires : 1 ; ambre avec deux points : terrain lent ; bleues avec une barre : rivière, l'unité s'y arrête) et les obstacles proches sont en rouge pointillé. Une légende s'affiche dans la ligne d'aide.
- Nom et effet du terrain dans la ligne d'aide : au survol de la souris, ou en touchant une case vide sur téléphone.
- Rivières d'un bleu plus marqué avec un courant animé ; gués avec de grosses pierres claires.
- Tournoi (200 parties) : Orishas 51 %, premier joueur 58 %, ~13 tours.

## 7. Plus tard (noté, pas maintenant)

- Points d'intérêt : ruines, bois sacré, source…
- Routes entre les villages.
- Météo ou saisons.
