#!/bin/bash
# bakeall.sh <folder> [hours]: every set in the three hours; indoors, where little light comes in, more rays and a second gathering
cd "$(dirname "$0")"; out=${1:?folder}; mkdir -p "$out"
for h in ${2:-sang chieu toi}; do
  [ -n "$SKIP_IN" ] && [ "$h" = "$SKIP_IN" ] || python3 bake.py trong $h 160 "$out" --second=224 >> "$out.log" 2>&1 || echo "FAILED trong $h" >> "$out.log"
  python3 bake.py chung,cay,xua,cu,xe,dang,moi,oa,ob,oc,od $h 48 "$out" >> "$out.log" 2>&1 || echo "FAILED $h" >> "$out.log"
done; echo done >> "$out.log"
