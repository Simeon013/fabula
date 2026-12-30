#!/bin/bash
# Les trois expressions de Yaa Asantewaa, avant la suite de la file : la file (son numéro en $1) est mise en pause pendant ce temps
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p;/^f()/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 2; done
BARBE=""; QUI="Same Black West African woman with very dark deep brown skin on the whole face, ears and neck, same broad nose, same full lips, same short round kinky black hair, same gold headband, same gold earring"
f yaa effort "she strikes with all her strength, furious frown, narrowed eyes, clenched teeth showing."
f yaa pouvoir "she shouts a war cry to lead her army, eyes wide open and fierce, eyebrows frowning, mouth wide open. No glow, no light."
f yaa douleur "she is hurt, eyes squeezed shut, eyebrows pinched, mouth open with clenched teeth."
# le Tabouret d'or, d'après un poids à or akan (Metropolitan Museum, objet 317686, domaine public)
[ -f $O/tabouret.png ] || { $B -s 7 -W 512 -H 384 -r $O/tabouret_photo_ref.png -o $O/tabouret.png -p "Pixel art game object: this exact same Akan stool from Ghana, same shape seen from the front, wide crescent shaped curved seat with raised ends, thick central column, carved zigzag side supports, flat rectangular base. Now perfectly clean, smooth and symmetrical, made of bright polished solid gold, crisp highlights, dark outline, warm brown shadows, three small golden bells hanging under each end of the seat. Plain flat light grey background, no shadow on the ground, nobody, no text." > /opt/sd/out/tabouret.log 2>&1; garde $O/tabouret.png; }
