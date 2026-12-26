#!/bin/bash
# Junta os trechos com a trilha. Uso: bash motor/juntar.sh <pasta de trechos> <mix.wav> <saida.mp4>
# Saida abaixo de ~45 MB: o GitHub recusa arquivos acima de 100 MB.
set -e
l=$(mktemp); for f in $(ls "$1"/*.mp4 | sort); do echo "file '$(realpath $f)'" >> $l; done
t=$(mktemp --suffix=.mp4); ffmpeg -y -loglevel error -f concat -safe 0 -i $l -c copy $t
n=$(stat -c %s $t); if [ $n -gt 47000000 ]; then V="-c:v libx264 -crf 20 -preset medium -maxrate 5M -bufsize 10M -pix_fmt yuv420p"; else V="-c:v copy"; fi
ffmpeg -y -loglevel error -i $t -i "$2" -map 0:v -map 1:a $V -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$3"
rm $t $l; ffprobe -v error -show_entries stream=codec_type,duration:format=size -of csv=p=0 "$3"
