# Illustrations peintes (30 décembre)

Demande : garder le style peint des anciennes illustrations. Outil : Z-Image Turbo (Hugging Face, gratuit, environ 8 images par jour), 1104×1472, sans image de départ.

Début de chaque consigne : « Classical oil painting portrait, painterly visible brush strokes, realistic face, warm chiaroscuro light, muted natural colors, fantasy card game illustration, not a cartoon, no outlines. » Fin : « Bare smooth forehead with no mark and no jewel, exactly two arms, natural hands, no text. »

Images : `tools/pantins/atelier/peint_<clé>.webp`. Rien n'est remplacé dans `img/legendes` sans accord.

- Bien : Shango (graine 72), Oshun (73), Èṣù (76), Ochosi (77), Mawu (78).
- À refaire : Ogun (71 : machette illogique), Oya (74 : épée européenne à garde, lame grise au lieu du cuivre, tissu en travers), Yemoja (75 : éventail plié au lieu du rond, longues tresses et bleu de la robe absents).
- À faire : Mami Wata (quota atteint).

## Lumière (constat en comparant avec les anciennes)

Les anciennes sont plus vives et plus dramatiques : fond sombre, contour de lumière dorée sur les épaules et le visage, couleurs franches, personnage plus près. La première série peinte est plus terne. Pour la suite, remplacer « soft / muted natural colors » par « dramatic fantasy card painting, strong golden rim light on the hair and shoulders, dark glowing background, rich deep colors », et cadrer au-dessus de la taille.

**Décision de l'utilisateur (30 décembre) : la lumière des anciennes.** Repeindre donc les neuf (7 Orishas, Mawu, Mami Wata) avec les descriptions des nouvelles figures et la consigne d'origine (docs/PORTRAITS.md) :

> Digital painting filling the entire canvas edge to edge, no frame, no border, no text. Front-facing portrait from head to waist of *[Légende : peau très foncée, traits ouest-africains, coiffure, tenue et objet de sa figure]*, *[décor sombre lié au mythe]*, warm ember and gold rim light on hair and shoulders, rich deep colors, rich painterly brushwork, stylized game character art, centered. Exactly two arms, bare forehead with no mark.

Ordre : Ogun, Oya (cuivre, sans garde, tissu droit), Yemoja (éventail rond, longues tresses, robe bleue et blanche), Mami Wata, Shango, Oshun, Èṣù, Ochosi, Mawu.

## 31 décembre : première série avec la lumière des anciennes

Images entières : `tools/pantins/atelier/or_<clé>.webp` ; cadrées et retouchées par `tools/pantins/or_cadre.py` : `atelier/fin_<clé>.webp` (480×640). En attente d'accord avant `img/legendes`.

- Bien : Ogun (graine 171), Oya (274), Yemoja (175), Mami Wata (279, cadrée au-dessus de la taille), Shango (172), Oshun (173).
- À faire : Èṣù, Ochosi, Mawu (quota atteint après 8 images), puis Legba, Heviosso, Gu, Sakpata, Dan.
- Consigne qui marche : celle de la section « Lumière », avec « realistic face », décor de nuit ou d'orage. Pour les armes, éviter « sword » ; pour l'afro, « dense tightly coiled 4C kinky hair, perfectly round ».
