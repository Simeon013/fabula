#!/bin/bash
# Seth : trois expressions, après le dessin en cours ; la file ($1) attend
cd "$(dirname "$0")"; F=$1; while pgrep -f "^bash egypte_i.sh" >/dev/null; do sleep 1; done; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
v(){ [ -f $O/seth_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/seth_ref.png -o $O/seth_$1.png -p "Same head of the Egyptian god Seth, same dark brown beast head, same ears, same wild red mane, same gold headband, same collar, same pixel art style and colors, same framing, same size, same strict side profile facing right with only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/seth_$1.log 2>&1; garde $O/seth_$1.png; }
v calme "calm and menacing, mouth CLOSED, no teeth visible, stern brow, red eye half narrowed."
v pouvoir "roaring furiously, jaws wide open, long fangs, the eye blazing bright red and orange light."
v douleur "he is hurt, eye squeezed shut, brow furrowed, jaws half open in pain."
