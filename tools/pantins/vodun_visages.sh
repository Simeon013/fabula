#!/bin/bash
# Expressions manquantes de Legba, Gu et Sakpata ; après Seth
cd "$(dirname "$0")"; while pgrep -f "^bash egypte_[defghi]\?|^bash \(seth_visages\|osiris_visages\|sobek_tete\).sh" >/dev/null; do sleep 2; done
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
v(){ [ -f $1_visage_$2.png ] && return; while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done; $B -s 6 -W 384 -H 384 -r $O/$1_face_ref.png -o $1_visage_$2.png -p "Exactly the same image: same $3, same clothes, same headdress, same head position and angle, same framing, same size, same pixel art style and colors, same plain flat light grey background. Add nothing else. Change only the facial expression: $4" > /opt/sd/out/$1_visage_$2.log 2>&1; garde $1_visage_$2.png; }
L="old African man with white beard, wide straw hat with cowries"; G="dark skinned African man with short black beard, iron hat with small iron tools"; S="dark brown skinned African man with small white dots painted on the face, cowrie cap with three feathers"
v gu pouvoir "$G" "shouting a war cry, mouth wide open with teeth visible, fierce frowning brow, eyes glowing molten orange."
v gu effort "$G" "clenched teeth visible, hard frowning brow, narrowed eyes, strong effort."
v gu douleur "$G" "he is hurt, eyes squeezed shut, brow furrowed, mouth half open in pain, teeth visible."
v sakpata pouvoir "$S" "speaking a powerful word, mouth open, severe brow, eyes glowing pale gold."
v sakpata effort "$S" "clenched teeth visible, frowning brow, narrowed eyes, strong effort."
v sakpata douleur "$S" "he is hurt, eyes squeezed shut, brow furrowed, mouth half open in pain, teeth visible."
v legba effort "$L" "clenched teeth visible, frowning brow, narrowed eyes, strong effort."
v legba pouvoir "$L" "broad knowing joyful smile, teeth visible, eyebrows raised, eyes glowing white."
v legba douleur "$L" "he is hurt, eyes squeezed shut, brow furrowed, mouth half open in pain, teeth visible."
