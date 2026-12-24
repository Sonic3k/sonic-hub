#!/bin/bash
cd /home/claude/sch/make
for h in sang chieu toi; do python3 bake.py trong,chung,cay,moi,xua,cu,dang,oa,ob,oc,od $h 64 /home/claude/sch/out/v1 --second=96 >> /home/claude/sch/out/v1.log 2>&1 || echo "FAILED $h" >> /home/claude/sch/out/v1.log; done; echo done >> /home/claude/sch/out/v1.log
