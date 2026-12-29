cd /opt/sd; while pgrep -x sd-cli >/dev/null; do sleep 3; done
M=m; r(){ stable-diffusion.cpp/build/bin/sd-cli --diffusion-model $M/klein.gguf --vae $M/flux2vae.safetensors --llm $M/qwen3.gguf --cfg-scale 1 --steps 4 -t 4 -s 5 -W 384 -H 384 -r out/tete_ref.png -o out/$1.png -p "$2" > $1.log 2>&1; }
r douleur "Same woman, same head-wrap, same pixel art style and colors, same framing. Change only her facial expression: she is hurt, eyes squeezed shut, eyebrows pinched, mouth open with clenched teeth."
r pouvoir "Same woman, same head-wrap, same pixel art style and colors, same framing. Change only her facial expression: she unleashes divine power, eyes wide open glowing bright white, eyebrows frowning, mouth open shouting."
