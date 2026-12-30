#!/bin/bash
# Isis : trois expressions et son aile de lumière, dès que le dessin en cours est fini ; la suite de la file ($1) attend
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
v(){ [ -f $O/isis_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/isis_ref.png -o $O/isis_$1.png -p "Same head of the Egyptian goddess Isis, same dark brown skinned African woman, same black braided wig, same gold headband with small golden cobra, same gold base, same beaded collar, same pixel art style and colors, same framing, same size, same strict side profile facing right with only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/isis_$1.log 2>&1; garde $O/isis_$1.png; }
v pouvoir "serene and sacred, the eye glows bright turquoise and gold light, lips slightly open speaking a magic word."
v effort "determined and stern, frowning brow, narrowed eye, lips tight."
v douleur "she is hurt, eye squeezed shut, brow furrowed, mouth half open in pain, teeth visible."
