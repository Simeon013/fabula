#!/bin/bash
# Les trois expressions de Sasabonsam, après les dessins déjà en attente
cd "$(dirname "$0")"; while pgrep -f "^bash (asase_visages|anansi_visages|sasabonsam_bras|orishas)" >/dev/null; do sleep 5; done
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p;/^f()/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
BARBE="same long beard, same horns, "; QUI="Same dark forest monster, same head in profile, same dark charcoal skin, same small red glowing eye"
f sasabonsam effort "he attacks, mouth wide open roaring, sharp teeth showing, furious frowning brow."
f sasabonsam pouvoir "he hunts at night, eye wide open blazing bright red, wicked grin showing all his sharp teeth."
f sasabonsam douleur "he is hurt, eye squeezed shut, brow pinched, mouth open in pain with clenched teeth."
