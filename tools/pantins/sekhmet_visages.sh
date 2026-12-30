#!/bin/bash
# Sekhmet : trois expressions, après Horus et la coiffe d'Isis ; la suite de la file ($1) attend
cd "$(dirname "$0")"; F=$1; while pgrep -f "^bash (horus_visages|isis_tete).sh" >/dev/null; do sleep 1; done; kill -STOP $F; trap "kill -CONT $F" EXIT
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
v(){ [ -f $O/sekhmet_$1.png ] && return; $B -s 5 -W 384 -H 384 -r $O/sekhmet_ref.png -o $O/sekhmet_$1.png -p "Same lioness head of the Egyptian goddess Sekhmet, same golden brown fur, same rounded ear, same red sun disc with gold edge and golden cobra, same beaded headband, same striped blue and gold wig, same beaded collar, same pixel art style and colors, same framing, same size, same strict side profile with the muzzle pointing to the right and only one eye visible, same plain flat light grey background. Add nothing else. Change only the expression: $2" > /opt/sd/out/sekhmet_$1.log 2>&1; garde $O/sekhmet_$1.png; }
v pouvoir "a tremendous lioness roar, jaws wide open showing long white fangs and dark red mouth, the eye glows bright orange like fire, wrinkled muzzle."
v effort "she attacks, furious, narrowed eye, ear flattened, wrinkled muzzle, lips curled up showing clenched white fangs."
v douleur "she is hurt, eye squeezed shut, ear folded backwards, jaws half open with a grimace of pain."
