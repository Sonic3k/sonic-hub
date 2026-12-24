#!/bin/sh
# after city.sh: what stands on the pavements for those squares, the kit beside them, the atlas's spots tried on them, the light the streets' lamps throw into the estate; then all of it into the repo's tree, and built
set -e; H=/home/claude/hn; W=$H/repo/sonic-hub-world; cd $H/make
nice -n 5 python3 st_all.py
sh $H/web2/pack.sh cityfull > /dev/null; cp $H/kit/street* $H/cityfull/; cp $H/kit/traffic.* $H/cityfull/ 2>/dev/null || true; python3 sleeves.py $H/cityfull                 # (long sleeves for winter)
cd $H && node make/atlas_feet.mjs; cd $H/make && python3 atlas_in.py
[ -n "$NOSEAM" ] || nice -n 5 python3 seam.py ../cityall ../bak/world $W/places/ha-noi/world                      # (NOSEAM=1: nothing changed near the estate)
cp $H/out/ghost.json $H/cityfull/
$H/sync.sh cityfull; cd $W && node build.mjs | tail -1 | cut -c1-80; du -sh $W/places/ha-noi/world/city
