#!/bin/bash
# Les trois expressions d'Anubis, juste après Horus : la suite de la file (son numéro en $1) attend pendant ce temps
cd "$(dirname "$0")"; F=$1; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while pgrep -f "^bash egypte_b.sh" >/dev/null || ps -C sd-cli -o stat= | grep -qv Z; do sleep 2; done
v(){ [ -f $O/anubis_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/anubis_ref.png -o $O/anubis_$1.png -p "Same black jackal head of the Egyptian god Anubis, same black fur, same tall pointed ears, same striped blue and gold wig, same red and gold headband, same beaded collar, same pixel art style and colors, same framing, same size, same strict side profile with the long muzzle pointing to the right and only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/anubis_$1.log 2>&1; garde $O/anubis_$1.png; }
v pouvoir "the eye wide open glows bright gold, brow frowning, jaws open in a solemn howl showing white fangs and a dark red mouth."
v effort "he attacks, furious, narrowed golden eye, wrinkled muzzle, lips curled up showing clenched white fangs."
v douleur "he is hurt, eye squeezed shut, both ears folded backwards, jaws half open with a grimace of pain."
