# Mode développeur

**Ouvrir :** ajoute `?dev` à l'adresse (https://simeon013.github.io/fabula/?dev), ou touche 7 fois le logo sur l'écran titre.
Un onglet orange « DEV » apparaît à droite de l'écran. **Couper :** bouton « Couper le mode dev », ou `?dev=0`.

| Onglet | À quoi il sert |
|---|---|
| Partie | Brouillard, IA qui joue à ta place, vitesse, Offrandes et Ferveur, tour, recharger ou soigner, vaincre l'unité sélectionnée, ajouter n'importe quelle Légende ou soldat, Foyers, gagner ou perdre tout de suite |
| IA | Touche une unité : la carte montre la note que l'IA donne à chaque case, la meilleure est encadrée, et le détail explique pourquoi |
| Stats | Courbes de Ferveur, d'autels et d'unités tour par tour, changements de tête, compteurs (pouvoirs, autels pris, Légendes oubliées) |
| Journal | Tous les messages de la partie |
| Sagas | Jouer n'importe quelle mission, tout débloquer, effacer la progression |
| Tests | Fait jouer l'IA contre elle-même (10 à 100 parties) et résume : victoires, façons de gagner, parties serrées, remontées |

Le code est dans `dev.js`. Il n'est chargé que si le mode est activé.
