#!/bin/sh
# the whole city from June 2013's heights on: each step's words in out/<step>.log; out/city.done holds "ok" or the step that failed. steps to skip: FROM=<step>
cd /home/claude/hn/make && rm -f ../out/city.done; go=${FROM:-years}; on=0
run() { n=$1; shift; [ "$n" = "$go" ] && on=1; [ $on = 1 ] || return 0; s=$(date +%s); "$@" > ../out/$n.log 2>&1 || { echo "failed: $n" > ../out/city.done; exit 1; }; echo "$n $(( $(date +%s) - s )) s" >> ../out/city.times; }
: > ../out/city.times
run years python3 years.py
run houses python3 houses.py
run roads python3 roads.py
run fill python3 fill.py
run gone python3 gone.py
run clear python3 clear.py
run fronts python3 fronts.py
run lots python3 lots.py
run seen python3 seen.py
run tiles sh -c 'rm -rf ../cityall.new && python3 tiles.py ../cityall.new -7600,-7600,7600,7600 && rm -rf ../cityall && mv ../cityall.new ../cityall'
run pack sh -c 'rm -rf ../cityfull.new && python3 pack.py ../cityall ../cityfull.new && rm -rf ../cityfull && mv ../cityfull.new ../cityfull'
run far python3 far.py
run names python3 names.py
echo ok > ../out/city.done
