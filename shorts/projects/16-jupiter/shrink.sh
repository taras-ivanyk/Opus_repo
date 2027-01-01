#!/bin/sh
# final.mp4 of compose.py is above 95 MB (fine cloud texture): same picture, limited rate, sound copied
ffmpeg -y -v error -i final.mp4 -c:v libx264 -preset medium -crf 20 -maxrate 7600k -bufsize 15000k -pix_fmt yuv420p -threads 3 -c:a copy -movflags +faststart f2.mp4 && mv f2.mp4 final.mp4
