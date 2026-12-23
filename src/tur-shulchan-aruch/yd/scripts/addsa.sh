#!/bin/bash
# usage: addsa.sh n  -> appends SA block to data/NNN.txt
cd /home/claude/tur/yd/src
for s in "$@"; do f=$(printf '../data/%03d.txt' $s)
python3 ../scripts/show.py sa $s $s > ../tmp/s$s.txt && python3 ../scripts/sa2dsl.py ../tmp/s$s.txt > ../tmp/sa$s.dsl && { echo; python3 ../scripts/mksa.py $s; } >> $f || echo FAIL $s
done
