# Mode développeur

**Ouvrir :** ajoute `?dev` à l'adresse (https://simeon013.github.io/fabula/?dev), ou touche 7 fois le logo sur l'écran titre.
Un onglet orange « DEV » apparaît à droite de l'écran. **Couper :** bouton « Couper le mode dev », ou `?dev=0`.

| Onglet | À quoi il sert |
|---|---|
| Regarder | Lance une partie IA contre IA (panthéon entier ou équipe « Sur mesure » Légende par Légende, personnalités, difficulté, brouillard). Une barre de contrôle apparaît : pause, pas à pas, vitesse ×0,25 à ×8, brouillard, reprendre la main, arrêter |
| Règles | Tous les chiffres du jeu : Ferveur pour gagner, nombre de tours, Offrandes de départ, Foyer, villages, coût des soldats, oubli, Ferveur par Légende vaincue, Sanctuaire, Offrande au récit. Gardés dans ce navigateur seulement |
| Partie | Brouillard, IA qui joue à ta place, vitesse, Offrandes et Ferveur, tour, recharger ou soigner, vaincre l'unité sélectionnée, ajouter n'importe quelle Légende ou soldat, Foyers, gagner ou perdre tout de suite |
| IA | Touche une unité : la carte montre la note que l'IA donne à chaque case, la meilleure est encadrée, et le détail explique pourquoi |
| Stats | Courbes de Ferveur, d'autels et d'unités tour par tour, changements de tête, compteurs (pouvoirs, autels pris, Légendes oubliées) |
| Journal | Tous les messages de la partie |
| Sagas | Jouer n'importe quelle mission, tout débloquer, effacer la progression |
| Tests | Duel accéléré entre deux équipes (panthéon ou « Sur mesure ») et deux personnalités (10 à 100 parties), bouton « Regarder une partie » avec les mêmes réglages, ou tournoi de toutes les personnalités cochées. Résumé : victoires, façons de gagner, durée, changements de tête, parties serrées, remontées |

Le code est dans `dev.js`. Il n'est chargé que si le mode est activé.

## Personnalités d'IA

- **équilibrée** : l'IA de base
- **fonceur** : attaque le Foyer adverse dès le début
- **econome** : fonde des villages et renforce son Foyer, se bat peu
- **prudent** : tient ses autels et son Foyer, évite les risques
- **chasseur** : traque les Légendes adverses

## Équipe « Sur mesure »

Dans Regarder et Tests, choisis « Sur mesure » à la place d'un panthéon : 5 cases apparaissent. Les cases Carte 1 à 3 sont les Légendes présentes sur la carte au départ, Invoc. 1 et 2 celles à invoquer plus tard. On peut mélanger Orishas et Akan ; une Légende ne peut pas être choisie deux fois dans le même camp, mais les deux camps peuvent avoir la même. Laisser une case sur « (aucune) » donne une équipe plus petite.

## Mise en ligne

Avant chaque commit qui change un script, lancer `python3 tools/version.py` : il ajoute `?v=<date>` aux scripts dans `index.html`, pour que les navigateurs rechargent les nouveaux fichiers au lieu de garder les anciens en mémoire.
