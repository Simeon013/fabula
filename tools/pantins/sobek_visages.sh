#!/bin/bash
# Sobek : trois expressions, après le dessin en cours ; la file ($1) attend
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
v(){ [ -f $O/sobek_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/sobek_ref.png -o $O/sobek_$1.png -p "Same head of the Egyptian crocodile god Sobek, same long green scaly crocodile jaws, same dark green and gold striped wig and gold headband, same pixel art style and colors, same framing, same size, same strict side profile facing right with only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/sobek_$1.log 2>&1; garde $O/sobek_$1.png; }
v pouvoir "roaring, long jaws opened wide apart, upper jaw raised high, lower jaw dropped, two rows of sharp white teeth, dark red mouth inside, eye glowing bright yellow."
v douleur "he is hurt, eye squeezed shut, jaws half open in pain."
