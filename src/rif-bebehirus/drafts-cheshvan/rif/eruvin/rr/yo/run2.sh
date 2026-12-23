#!/bin/bash
R=/home/claude/rif
for spec in eruvin/p1:1 eruvin/p3:3:X eruvin/p4:4:X eruvin/p5:5:X eruvin/p6:6:X eruvin/p7:7 eruvin/p8:8 eruvin/p9:9 eruvin/p10:10 rh/p1:1 rh/p3:3 rh/p4:4 pesachim/p1:1 pesachim/p2:2 pesachim/p3:3 pesachim/p4:4 pesachim/p10:10; do
  IFS=: read d n x <<< "$spec"
  m=$(basename $(dirname $d)); [ "$m" = . ] && m=$(dirname $d)
  m=${d%%/*}
  echo "=== $d $(date +%T)"
  if [ "$x" = X ]; then export BUILDER=$R/eruvin/rr/build2_x.py; else unset BUILDER; fi
  bash $R/eruvin/rr/rebuild.sh $R/$d rif$n.txt $R/$d/rif_${m}_perek$n.pdf
done
echo ALLDONE $(date +%T)
