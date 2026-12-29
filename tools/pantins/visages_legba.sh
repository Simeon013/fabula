cd /opt/sd; while pgrep -f refaits.sh >/dev/null || pgrep -f dieux.sh >/dev/null || pgrep -x sd-cli >/dev/null; do sleep 3; done
r(){ [ -f v/$1.png ] || stable-diffusion.cpp/build/bin/sd-cli --diffusion-model m/klein.gguf --vae m/flux2vae.safetensors --llm m/qwen3.gguf --cfg-scale 1 --steps 4 -t 4 -s 5 -W 384 -H 384 -r v/legba_tete.png -o v/$1.png -p "Same man, same straw hat, same white beard, same collar, same pixel art style and colors, same framing. Change only his facial expression: $2" > v/$1.log 2>&1; }
r legba_effort "he strikes, determined, eyebrows strongly lowered, glowing white eyes narrowed, mouth closed tight."
r legba_pouvoir "he unleashes divine power, glowing white eyes wide open shining brightly, eyebrows raised high, mouth open commanding with authority."
r legba_douleur "he is hurt, both eyes squeezed shut, eyebrows pinched together, mouth open in a dark grimace, no visible teeth."
