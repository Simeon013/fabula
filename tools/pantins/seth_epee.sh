#!/bin/bash
# L'épée de Seth en gros plan ; la file ($1) attend
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
$B -s 25 -W 384 -H 384 -r $O/seth_epee_guide_ref.png -r $O/seth_epee_ref.png -o $O/seth_epee_gp.png -p "Redraw image 1 as finished clean pixel art, 16-bit SNES game sprite close-up, rich shading, crisp dark outline. Exactly the same composition, framing, legs, kilt, hands and sizes. The near brown hand holds firmly the handle of one ancient bronze sickle sword shaped like the sword of image 2: short dark handle with a small flared end coming out behind the fist, then a flat THIN sharp bronze blade, first straight then gently curved, pointed at the end, with a bright sharp edge and a darker central ridge. No guard, no hook. Black pleated linen kilt with dark red hem, red hanging belt end, gold bracelets. Plain flat light gray background, no text." > /opt/sd/out/seth_epee.log 2>&1; garde $O/seth_epee_gp.png
