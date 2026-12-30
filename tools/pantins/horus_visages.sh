#!/bin/bash
# Horus : trois expressions et la grande aile de son pouvoir ; la suite de la file ($1) attend
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
v(){ [ -f $O/horus_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/horus_ref.png -o $O/horus_$1.png -p "Same falcon head of the Egyptian god Horus, same feathers, same dark stripe under the eye, same striped wig, same red crown edge with gold band, same collar, same wooden spear shaft at the right, same pixel art style and colors, same framing, same size, same strict side profile facing right with only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/horus_$1.log 2>&1; garde $O/horus_$1.png; }
v pouvoir "the eye glows bright gold like the sun, beak wide open in a piercing falcon cry, red tongue visible."
v effort "furious frown over the amber eye, beak half open, attacking."
v douleur "he is hurt, eye squeezed shut, beak half open in pain, ruffled feathers."
[ -f $O/horus_aile.png ] || { $B -s 31 -W 512 -H 512 -r $O/horus_faucon_ref.png -o $O/horus_aile.png -p "Pixel art game asset, 16-bit style with rich detailed shading and crisp dark outline: one single isolated great falcon wing, fully spread and raised, attached point (shoulder of the wing) at the bottom right corner, the long primary feathers fanning out toward the upper left. Ancient Egyptian jewel colors like the reference: rows of small scale feathers in turquoise and gold near the shoulder, middle row lapis lazuli blue edged with gold, long primary feathers deep blue with dark red tips edged with gold. Only one wing, no bird, no body, no head. Plain flat light gray background, no text." > /opt/sd/out/horus_aile.log 2>&1; garde $O/horus_aile.png; }
