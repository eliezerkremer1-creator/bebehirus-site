#!/bin/bash
# usage: build_one.sh N
N=$1; D=/home/claude/rif/shabbos/p$N; cd $D
T=$(python3 -c "
import re;t=open('body.html',encoding='utf-8').read();m=re.search(r'@top-center \{ content: \"([^\"]*)\"',t);print(m.group(1))")
B=/home/claude/rif/build2.py; [ -f $D/build2.py ] && B=$D/build2.py
echo "title=[$T] build=$B"
RIF_TITLE="$T" python3 $B rif$N.txt body.pdf 2>&1 | grep -v "^$" | tail -8
/home/claude/rif/assemble.sh $D $D/rif_shabbos_perek$N.pdf
