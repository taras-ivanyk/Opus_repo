#!/bin/bash
# all footage of the film, cut from the servers of Pexels and NASA (no download of whole files); run from work/24-atlantic
P="../../.cache/venv/bin/python ../../tools/pexels.py cut"; N="../../.cache/venv/bin/python ../../tools/nasa.py cut"
$P 9431639 0 13 bahia.mp4
$P 14623513 6 14 ggate.mp4
$P 7168745 0.5 11 burjup.mp4
$P 1582317 21.5 5.5 stormpier.mp4
$P 1582318 35.2 4 stormpier2.mp4
$P 5208337 32.6 4.4 trawler.mp4
$P 5208337 8 5 bigwaves.mp4
$P 11980439 10 6 icecoast.mp4
$P 3754337 0 7 under.mp4
$P 856204 0 6 calmsea.mp4
$N GSFC_20180801_Greenland_m13025_Hotspot 4.6 10.4 plates.mp4
echo CUTS DONE
