#!/bin/sh
# render, then the same picture at a limited rate (compose.py alone gives over 300 MB here), then the checks. From shorts/: sh work/28-hole/finish.sh
.cache/venv/bin/python tools/compose.py work/28-hole | tail -1
cd work/28-hole && ffmpeg -y -v error -i final.mp4 -c:v libx264 -preset medium -crf 19 -maxrate 8600k -bufsize 17000k -pix_fmt yuv420p -threads 3 -af 'aresample=192000,alimiter=limit=0.79:attack=2:release=40:level=false,aresample=48000' -c:a aac -b:a 256k -movflags +faststart f2.mp4 && mv f2.mp4 final.mp4; cd ../..
.cache/venv/bin/python tools/qa.py work/28-hole
.cache/ai/bin/python tools/listen.py work/28-hole
.cache/ai/bin/python tools/hear.py work/28-hole
echo ALLDONE
