#!/bin/bash
# usage: bld.sh <perek#> <outdir-rel-to-perek> [FORCE]
cd /home/claude/rif/shabbos/p$1
export PYTHONPATH=/home/claude/rif
T=$(python3 -c "import re;t=open('body.html').read();print(re.search(r'@top-center \{ content: \"([^\"]*)\"',t).group(1))")
B=/home/claude/rif/build2.py; [ -f build2.py ] && B=build2.py
mkdir -p $2
RIF_TITLE="$T" RIF_FORCE="$3" RIF_ITERS=20 python3 $B rif$1.txt $2/body.pdf > $2/log 2>&1
python3 /home/claude/rif/shabbos/p1/work/sweepA/chk.py $2/body.html > $2/chk 2>&1
echo "p$1 $2 F=$3: $(grep -v ^iter $2/log|tail -n1) | $(grep ^iter $2/log|tail -n1|grep -o '\[.*\]$') | $(cat $2/chk)"
