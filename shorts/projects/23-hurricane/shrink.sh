#!/bin/sh
# final.mp4 of compose.py is above 95 MB (fine cloud texture): same picture, limited rate; sound limited so that the true peak stays below -1 dB
ffmpeg -y -v error -i final.mp4 -c:v libx264 -preset medium -crf 20 -maxrate 7600k -bufsize 15000k -pix_fmt yuv420p -threads 2 -af "aresample=192000,alimiter=limit=0.80:attack=2:release=40:level=false,aresample=48000" -c:a aac -b:a 256k -movflags +faststart f2.mp4 && mv f2.mp4 final.mp4
