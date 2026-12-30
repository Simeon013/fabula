#!/bin/bash
# Les trois expressions d'Anansi, après les dessins déjà en attente
cd "$(dirname "$0")"; while pgrep -f "^bash (asase_visages|sasabonsam_vol|orishas)" >/dev/null; do sleep 5; done
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p;/^f()/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
BARBE=""; QUI="Same Black West African man with very dark deep brown skin on the whole face, ears and neck, same broad nose, same full lips, same short round very kinky black hair, no beard"
f anansi pouvoir "he plays a brilliant trick, one eyebrow raised, sly sparkling eyes, huge mischievous grin showing his teeth. No glow, no light."
f anansi effort "he strikes with all his strength, frowning eyebrows, narrowed eyes, clenched teeth showing."
f anansi douleur "he is hurt, eyes squeezed shut, eyebrows pinched, mouth open with clenched teeth, no smile."
