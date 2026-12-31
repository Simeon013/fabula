#!/bin/bash
# Osiris : trois expressions, après le dessin en cours ; la file ($1) attend
cd "$(dirname "$0")"; F=$1; while pgrep -f "^bash seth_visages.sh" >/dev/null; do sleep 1; done; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
v(){ [ -f $O/osiris_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/osiris_ref.png -o $O/osiris_$1.png -p "Same head of the Egyptian god Osiris, same green skin, same white crown with golden band, same black hair, same long blue-black braid, same small black beard, same gold collar, same pixel art style and colors, same framing, same size, same strict side profile facing right with only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/osiris_$1.log 2>&1; garde $O/osiris_$1.png; }
v pouvoir "solemn and powerful, chin high, mouth slightly open speaking sacred words, the eye glowing bright pale gold-green light."
v effort "stern effort, brow strongly furrowed, teeth clenched, intense eye."
v douleur "he is hurt, eye squeezed shut, brow furrowed, mouth open in pain."
