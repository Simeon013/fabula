#!/bin/bash
# Essai : illustrations peintes avec l'outil local, sans quota. Image 1 = personnage du jeu, image 2 = style de la série « lumière des anciennes »
cd "$(dirname "$0")"
eval "$(sed -n '/^cd .*M=/p;/^B=/p;/^garde()/,/^Claude/p' orishas.sh | sed 's/^cd "$(dirname "$0")"; //')"
p(){ [ -f $O/loc_$1.png ] && return; while ps -C sd-cli -o stat= | grep -qv Z; do sleep 1; done; python3 -c "
from PIL import Image
a=Image.open('$2').convert('RGBA');f=Image.new('RGBA',a.size,(40,32,36,255));f.alpha_composite(a);f=f.convert('RGB');b=f.crop((0,0,f.width,int(f.height*.62)));b.thumbnail((640,640),Image.LANCZOS);b.save('/opt/sd/v/loc1_$1.png')
Image.open('$O/or_shango.webp').convert('RGB').resize((480,640),Image.LANCZOS).save('/opt/sd/v/loc2.png')"
$B -s $3 -W 576 -H 768 -r /opt/sd/v/loc1_$1.png -r /opt/sd/v/loc2.png -o $O/loc_$1.png -p "$4" > /opt/sd/out/loc_$1.log 2>&1; garde $O/loc_$1.png; }
T="A realistic digital oil painting in exactly the same painting style, same brushwork, same realistic face rendering, same strong golden rim light and same dark dramatic mood as image 2. Not pixel art, not a cartoon, no outlines. The subject is the character of image 1, not the man of image 2:"
F="Seen from the front, head to waist, looking at the viewer, filling the frame. Exactly two arms, natural hands, no text, no frame."
p esu $O/esu_dieu.png 401 "$T a lean young West African trickster god, very dark black skin, realistic face, sly knowing half smile, short kinky black locks, a soft cloth cap half red and half black, cowrie shell necklaces, a sleeveless tunic half red half black, one raised hand holds a carved wooden staff with a hooked top. Background: a dusty crossroads at night with small torches. $F"
