#!/bin/bash
# usage: build_one.sh <dir> <rif file> <out pdf name>
cd "$1"
T=$(python3 -c "import re;t=open('body.html',encoding='utf-8').read();print(re.search(r'@top-center \{ content: \"([^\"]*)\"',t).group(1))")
B=/home/claude/rif/build2.py; [ -f build2.py ] && B=$PWD/build2.py
RIF_TITLE="$T" python3 $B "$2" body.pdf > /home/claude/rif/pesachim/rr/build_$4.log 2>&1 || { echo FAIL; tail /home/claude/rif/pesachim/rr/build_$4.log; exit 1; }
grep -i "NOT FOUND" /home/claude/rif/pesachim/rr/build_$4.log
/home/claude/rif/assemble.sh . "$3"
python3 /home/claude/rif/pesachim/rr/check.py body.html
