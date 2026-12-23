#!/bin/bash
# bld.sh N : rebuild perek N in its own dir using title from body.html
set -e
D=/home/claude/rif/shabbos/p$1; cd $D
T=$(grep -o '@top-center { content: "[^"]*"' body.html | head -1 | sed 's/.*content: "//;s/"$//')
B=/home/claude/rif/build2.py; [ -f $D/build2.py ] && B=$D/build2.py
echo "title=[$T] build=$B"
RIF_TITLE="$T" python3 $B rif$1.txt body.pdf 2>&1 | tail -5
/home/claude/rif/assemble.sh $D $D/rif_shabbos_perek$1.pdf
