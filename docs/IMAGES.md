# Images générées : comment faire

**Mise à jour (déc. 2026) — circuit retenu :**
- **Personnages de carte et animations** → PixelLab, sur le site avec les générations gratuites ; Claude récupère ensuite tout depuis ton compte via l'API, sans coût.
- **Illustrations** (griot, bannières, scènes) → Hugging Face (connecteur claude.ai, gratuit avec quota quotidien : FLUX Krea, FLUX Schnell, Qwen-Image, Z-Image).
- **Secours** → Vercel AI Gateway, modèle `recraft/recraft-v4.1-flash` (≈0,007 $/image, inclus dans l'offre gratuite).

La méthode manuelle ci-dessous reste valable en dépannage.

Les API d'images gratuites sont à zéro : l'API Gemini gratuite donne 0 image, les crédits Canva sont épuisés et PixelLab n'a plus d'essais. On génère donc **à la main dans l'appli Gemini gratuite** (gemini.google.com), puis on convertit en pixel-art avec `tools/pixelize.py`.

## Méthode

1. Colle un des prompts ci-dessous dans Gemini et télécharge l'image (PNG).
2. Mets-la dans le dossier `brut/`, qui n'est pas publié.
3. Convertis-la :

   ```bash
   python3 tools/pixelize.py brut/soldat_af.png img/soldat_af.png --hauteur 28
   ```

4. Active le fichier dans `jeu.js` si besoin. Pour les soldats, passe `IMG_SOLDATS=true`.
5. Teste en local (`python3 -m http.server 8000`), puis pousse.

**Astuce** : demande toujours un **fond blanc uni**, **un seul personnage**, **vu de 3/4 face, en pied**. Le script retire le fond tout seul.

## Style commun

Ajoute cette phrase à chaque prompt :

> pixel art 32-bit style, clean dark outline, warm savanna palette (ochre, terracotta, deep green, gold), flat shading, full body, single character centered, plain white background, no text

## Liste des images

| Fichier | Taille finale | Prompt (en anglais, Gemini comprend mieux) |
|---|---|---|
| `img/soldat_af.png` | hauteur 28 | West African spear warrior, green tunic with gold hem, round wooden shield with gold rim, head wrap, standing facing right |
| `img/soldat_ak.png` | hauteur 28 | the same warrior but with a red-orange tunic, Akan style kente sash, standing facing right |
| `img/griot.png` | 96×96 | portrait bust of an elderly West African griot storyteller, kind wise face, white beard, indigo boubou, kufi cap, holding a kora, warm firelight |
| `img/saga_orishas.png` | 320×120 | wide banner: Yoruba orisha shrine at dusk, thunder over the savanna, red and white beads (Shango), river (Oshun) |
| `img/saga_akan.png` | 320×120 | wide banner: Akan golden stool under a giant silk-cotton tree, spider web glittering, kente colours |
| `img/veillee.png` | 320×180 | night village, fire, children sitting around an old griot, starry sky |

Pour les images larges (bannières), utilise `--fond aucun` et choisis la hauteur voulue.

## Où elles apparaissent

- **Soldats** : `soldierSprite()` dans `jeu.js`. Il y a un dessin de secours en code si le fichier manque.
- **Griot** : les écrans de veillée (`griotPortrait()`).
- **Bannières de saga et veillée** : emplacements prévus. Il suffit d'ajouter `<img>` dans `renderSagas()` une fois les fichiers créés.

⚠️ N'utilise pas de visage de personne réelle. Pour les divinités, reste sur des représentations inventées.

## Animations des soldats (PixelLab)

Sur PixelLab : **Add Animation → Free motion → PixMiniMax**, direction **East** seule (1 génération par animation). Faites : Idle, Walking, Right Punch.
Télécharge le zip du personnage, décompresse-le, puis :

```bash
python3 tools/soldats_anim.py chemin/du/zip_decompresse img
```

Le script fait les planches `img/soldat_af_anim.png` et `img/soldat_ak_anim.png` (8 images × repos/marche/attaque) et redessine la lance sur le coup de poing. « Touché » et la chute sont faits en code.
