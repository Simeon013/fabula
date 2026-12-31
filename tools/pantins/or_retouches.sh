#!/bin/bash
# Retouches locales des illustrations peintes : manche d'Ogun, garde de l'épée d'Oya
cd "$(dirname "$0")"
eval "$(sed -n '/^O=\|^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done
[ -f $O/or_oya_ret.png ] || $B -s 3 -W 384 -H 512 -r $O/or_oya_ref.png -o $O/or_oya_ret.png -p "Exactly the same painting, same colors, same light, same hand and fist, same position. Only one change: remove the wide crossguard disc of the sword, the copper blade narrows and goes directly into the closed fist." > /opt/sd/out/or_oya.log 2>&1; garde $O/or_oya_ret.png
[ -f $O/or_ogun_ret.png ] || $B -s 3 -W 480 -H 640 -r $O/or_ogun_ref.png -o $O/or_ogun_ret.png -p "Exactly the same painting, same colors, same light, same fist, same iron forearm guard, same palm leaves, same anvil and fire, same position. Only one change: the wooden handle is short and ends just below the fist, there is no pole under the hand, the anvil and dark background are visible there instead." > /opt/sd/out/or_ogun.log 2>&1; garde $O/or_ogun_ret.png
