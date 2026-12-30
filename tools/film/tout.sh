export NODE_PATH=$(npm root -g); pkill -STOP -x sd-cli
for g in "shango ogun oshun" "oya yemoja esu" "ochosi"; do for k in $g; do timeout 150 node film.js $k $PWD/$k & done; wait; done
for g in "shango ogun oshun oya" "yemoja esu ochosi"; do for k in $g; do (timeout 50 node son.js $k | grep -v "cannot resume an offline"; ffmpeg -y -loglevel error -framerate 30 -i $k/%04d.jpg -f s16le -ar 44100 -ac 2 -i $k.pcm -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart -shortest $k.mp4) & done; wait; done
pkill -CONT -x sd-cli; ls -la *.mp4; echo FINI
