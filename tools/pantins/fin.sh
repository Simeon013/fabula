cd /opt/sd; while pgrep -f refaits.sh >/dev/null || pgrep -x sd-cli >/dev/null; do sleep 3; done
B="stable-diffusion.cpp/build/bin/sd-cli --diffusion-model m/klein.gguf --vae m/flux2vae.safetensors --llm m/qwen3.gguf --cfg-scale 1 --steps 4 -t 4"
[ -f v/dan_sans_patte.png ] || $B -s 91 -W 576 -H 768 -r v/dan_dieu.png -o v/dan_sans_patte.png -p "Same giant rainbow serpent, same head, same horns, same colors, same pose, same pixel art style, same framing. Remove the legs completely: it is a true snake with no legs, no arms, no feet. Where the front legs were, show only the smooth thick scaly snake body rising out of its coils." > v/dan_sans_patte.log 2>&1
r(){ [ -f v/$1_$2.png ] || $B -s 5 -W 384 -H 384 -r v/$1_tete.png -o v/$1_$2.png -p "Same man, same hat, same beard, same necklace, same pixel art style and colors, same framing. Change only his facial expression: $3" > v/$1_$2.log 2>&1; }
D="he is hurt, both eyes squeezed shut, eyebrows pinched together, mouth open in a dark grimace, no visible teeth."
P="he unleashes divine power, eyes wide open glowing bright, eyebrows frowning, mouth open shouting a command."
F="he strikes, determined, eyebrows strongly lowered, eyes narrowed, mouth closed tight."
for k in legba gu sakpata; do r $k douleur "$D"; r $k pouvoir "$P"; r $k effort "$F"; done
