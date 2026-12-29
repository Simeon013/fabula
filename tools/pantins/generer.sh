#!/bin/bash
# gen.sh modele sortie graine largeur hauteur "description"
B=/opt/sd/stable-diffusion.cpp/build/bin/sd-cli; M=/opt/sd/m
if [ $1 = z ]; then A="--diffusion-model $M/zimage.gguf --vae $M/ae.safetensors --steps 8"; else A="--diffusion-model $M/klein.gguf --vae $M/flux2vae.safetensors --steps 4"; fi
$B $A --llm $M/qwen3.gguf --cfg-scale 1.0 -s $3 -W $4 -H $5 -t 4 -o $2 -p "$6"
