#!/bin/bash
# Les trois expressions de Tano, avant la suite de la file : la file (son numéro en $1) est mise en pause pendant ce temps
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p;/^f()/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 2; done
BARBE="same small goatee, "; QUI="Same Black West African man with very dark deep brown skin on the whole face, ears and neck, same broad nose, same full lips, same crown of green river reeds on a gold band with white cowrie shells, same black braids"
f tano effort "he strikes with all his strength, furious frown, narrowed eyes, clenched teeth showing."
f tano pouvoir "he commands the river, eyes wide open glowing bright pale blue white, eyebrows frowning, mouth open shouting. No aura, no light around the head."
f tano douleur "he is hurt, eyes squeezed shut, eyebrows pinched, mouth open with clenched teeth."
