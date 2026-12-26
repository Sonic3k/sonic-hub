#!/bin/bash
# bakeall.sh <folder> [hours]: every set in the three hours; indoors, where little light comes in, more rays and a second gathering
cd "$(dirname "$0")"; out=${1:?folder}; mkdir -p "$out"
for h in ${2:-sang chieu toi}; do
  [ -n "$SKIP_IN" ] && [ "$h" = "$SKIP_IN" ] || python3 bake.py trong $h 160 "$out" --second=224 >> "$out.log" 2>&1 || echo "FAILED trong $h" >> "$out.log"
  # and a last look at stairs, corridor and room, the stairs through their own openings (bake.py: SHADY)
  python3 bake.py trong $h 48 "$out" --corners=1024 --page=320 >> "$out.log" 2>&1 || echo "FAILED trong $h again" >> "$out.log"
  python3 bake.py chung,cay,xua,cu,xe,dang,moi,oa,ob,oc,od $h 48 "$out" >> "$out.log" 2>&1 || echo "FAILED $h" >> "$out.log"
  # out of doors: a second look for the corners, and for the page where the arcade lies on it. The trees do without: four corners a leaf are evened out
  python3 bake.py chung $h 48 "$out" --corners=192 --page=64 >> "$out.log" 2>&1 || echo "FAILED chung $h again" >> "$out.log"
  python3 bake.py xua,cu,xe,dang,moi,oa,ob,oc,od $h 48 "$out" --corners=192 >> "$out.log" 2>&1 || echo "FAILED $h again" >> "$out.log"
done; echo done >> "$out.log"
