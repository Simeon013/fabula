cd /opt/sd; while pgrep -x sd-cli >/dev/null; do sleep 3; done
B="stable-diffusion.cpp/build/bin/sd-cli --diffusion-model m/klein.gguf --vae m/flux2vae.safetensors --llm m/qwen3.gguf --cfg-scale 1 --steps 4 -t 4"
[ -f v/mamiwata_reine.png ] || $B -s 92 -W 576 -H 768 -r v/mamiwata_dieu.png -o v/mamiwata_reine.png -p "Same mermaid queen, same face, same coral crown, same braids, same white and red beaded top, same jewelry, same single fish tail, same pose, same pixel art style, same framing. One change only: remove the comb hanging under the mirror; she holds one golden comb in her other lowered hand." > v/mamiwata_reine.log 2>&1
exec bash /opt/sd/fin.sh
