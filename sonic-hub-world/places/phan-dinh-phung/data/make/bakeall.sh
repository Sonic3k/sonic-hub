#!/bin/bash
cd /home/claude/sch/make
for h in sang chieu toi; do python3 bake.py trong,chung,cay,moi,xua,xe,cu,dang,oa,ob,oc,od $h 64 /home/claude/sch/out/v2 --second=96 >> /home/claude/sch/out/v2.log 2>&1 || echo "FAILED $h" >> /home/claude/sch/out/v2.log; done; echo done >> /home/claude/sch/out/v2.log
