#!/bin/bash
# bakeall.sh <folder> [hours]: every set in the three hours; indoors, where little light comes in, more rays and a second gathering
cd "$(dirname "$0")"; out=${1:?folder}; mkdir -p "$out"
for h in ${2:-sang chieu toi}; do
  [ -n "$SKIP_IN" ] && [ "$h" = "$SKIP_IN" ] || python3 bake.py trong $h 160 "$out" --second=224 >> "$out.log" 2>&1 || echo "FAILED trong $h" >> "$out.log"
  # and a last look at stairs, corridor and room, the stairs through their own openings (bake.py: SHADY)
  python3 bake.py trong $h 48 "$out" --corners=1024 --page=320 >> "$out.log" 2>&1 || echo "FAILED trong $h again" >> "$out.log"
done
./bakeout.sh "$out" "${2:-sang chieu toi}"
