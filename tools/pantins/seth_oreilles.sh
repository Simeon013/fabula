#!/bin/bash
# Les oreilles de Seth en gros plan ; la file ($1) attend
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
$B -s 29 -W 384 -H 384 -r $O/seth_oreilles_ref.png -o $O/seth_oreilles.png -p "Redraw this image as finished clean detailed pixel art, 16-bit SNES final boss close-up, rich shading, short fur texture, crisp dark outline, one coherent style everywhere. Exactly the same composition, framing, sizes and colors: top of the head of the Egyptian god Seth in profile facing right, wild red mane, gold headband with a small jewel, angry brow and red eye. Two very tall upright beast ears, growing naturally from the skull behind the headband, narrow at the base, slightly curved, widening upwards, each ending with a clean straight flat horizontal tip, complete and not broken, dark brown fur outside, dark reddish hollow inside with soft fur edges. Plain flat light gray background above the ears, no text." > /opt/sd/out/seth_oreilles.log 2>&1; garde $O/seth_oreilles.png
