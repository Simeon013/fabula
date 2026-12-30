#!/bin/bash
# Les trois expressions d'Asase Yaa et le grand fromager de son pouvoir, avant la suite de la file : la file (son numéro en $1) est mise en pause pendant ce temps
cd "$(dirname "$0")"; F=$1; while pgrep -f "^bash sasabonsam_bras" >/dev/null; do sleep 3; done; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p;/^f()/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 2; done
[ -f $O/fromager.png ] || { $B -s 21 -W 512 -H 512 -o $O/fromager.png -p "Pixel art game object: one single majestic giant West African kapok tree, silk cotton tree of the Ghana rainforest, seen from the side, complete from the roots to the top, centered. Thick pale brown trunk, huge triangular buttress roots spreading wide at the base, strong horizontal branches, wide flat umbrella crown of dense dark green leaves with lighter green highlights, a few hanging vines. Crisp square pixels, dark outline, warm golden light from the upper left. Plain flat light grey background, no ground, no grass, no shadow, no person, no text." > /opt/sd/out/fromager.log 2>&1; garde $O/fromager.png; }
BARBE=""; QUI="Same Black West African woman with very dark deep brown skin on the whole face, ears and neck, same broad nose, same full lips, same black braids, same yellow and green headwrap with the same green leaves, same gold earring"
f asase pouvoir "she calls the forest out of the earth, calm and powerful, eyes wide open, eyebrows raised, mouth open singing. No glow, no light."
f asase effort "she pushes with all her strength, frowning eyebrows, narrowed eyes, clenched teeth showing."
f asase douleur "she is hurt, eyes squeezed shut, eyebrows pinched, mouth open with clenched teeth."
