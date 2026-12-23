#!/bin/bash
for p in 1 2 3 4 5 6 7 8; do
  cd /home/claude/rif/shabbos/p$p
  T=$(python3 -c "import re;t=open('body.html').read();print(re.search(r'@top-center \{ content: \"([^\"]*)\"',t).group(1))")
  B=/home/claude/rif/build2.py; [ -f build2.py ] && B=build2.py
  PDF=$(ls rif_shabbos_perek$p.pdf)
  RIF_TITLE="$T" PYTHONPATH=/home/claude/rif RIF_ITERS=20 python3 $B rif$p.txt body.pdf > work_sweepA2.log 2>&1
  C=$(python3 /home/claude/rif/shabbos/p1/work/sweepA/chk.py body.html 2>&1)
  A=$(/home/claude/rif/assemble.sh . /home/claude/rif/shabbos/p$p/$PDF 2>&1)
  echo "p$p [$T] $(grep -v ^iter work_sweepA2.log|tail -n1) | $C | $A | $(grep -c 'NOT FOUND' work_sweepA2.log) notfound" >> /home/claude/rif/shabbos/p1/work/sweepA2/all.out
done
echo ALLDONE >> /home/claude/rif/shabbos/p1/work/sweepA2/all.out
