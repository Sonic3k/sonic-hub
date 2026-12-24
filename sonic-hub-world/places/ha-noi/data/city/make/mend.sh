#!/bin/sh
# a change to the streets that touches a few squares only: BOX = the squares made again (metres), the houses round them from WIDE
set -e; cd /home/claude/hn/make; BOX=$1; WIDE=$2; rm -f ../out/mend.done
[ -n "$NOROADS" ] || python3 roads.py > ../out/roads.log 2>&1
[ -n "$NOROADS" ] || python3 fronts.py > ../out/fronts.log 2>&1
cp ../out/lots.pkl ../out/lots_all.pkl
python3 lots.py $WIDE > ../out/lots_bit.log 2>&1 && python3 seen.py > ../out/seen_bit.log 2>&1
rm -rf ../citybit && python3 tiles.py ../citybit $BOX > ../out/tiles_bit.log 2>&1; mv ../out/lots_all.pkl ../out/lots.pkl
python3 pack.py --mend ../cityall ../citybit
rm -rf ../cityfull.new && python3 pack.py ../cityall ../cityfull.new > ../out/pack.log 2>&1 && rm -rf ../cityfull && mv ../cityfull.new ../cityfull
echo ok > ../out/mend.done
