#!/bin/bash
# bakeout.sh <folder> [hours]: everything out of doors in the three hours (bakeall.sh without the corridor, the stairs and the rooms, whose shapes and light stay when nothing of theirs was changed), the sun on the ground last
cd "$(dirname "$0")"; out=${1:?folder}; mkdir -p "$out"; H=chung,xua,cu,dang,moi; S=xe,oa,ob,oc,od
for h in ${2:-sang chieu toi}; do
  python3 bake.py $H,cay,$S $h 48 "$out" >> "$out.log" 2>&1 || echo "FAILED $h" >> "$out.log"
  # a second look for the corners, and for the whole page of what has plain walls. The trees do without: four corners a leaf are evened out
  python3 bake.py $H $h 48 "$out" --corners=192 --page=64 --whole >> "$out.log" 2>&1 || echo "FAILED $h again" >> "$out.log"
  python3 bake.py $S $h 48 "$out" --corners=192 >> "$out.log" 2>&1 || echo "FAILED $h again" >> "$out.log"
  [ $h = toi ] || python3 sol.py "$out" cu,dang,moi $h 36 >> "$out.log" 2>&1 || echo "FAILED sun $h" >> "$out.log"
  echo "$h done $(date +%H:%M:%S)" >> "$out.log"
done; echo done >> "$out.log"
