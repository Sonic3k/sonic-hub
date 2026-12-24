#!/bin/bash
# the sets one after another; what fails is told and passed over
cd /home/claude/vm/make
for s in "$@"; do python3 bake.py $s sang,chieu,toi ${SPP:-40} > log2/$s.txt 2>&1 || echo "$s FAILED" >> log2/chain.txt; echo "$s $(date +%H:%M)" >> log2/chain.txt; done
