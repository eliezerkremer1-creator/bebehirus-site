#!/bin/bash
# usage: rebuild.sh <perek dir> <rif txt> <out pdf name>
D="$1"; T="$2"; OUT="$3"
cd "$D" || exit 1
export RIF_TITLE="$(grep -o '@top-center { content: "[^"]*"' body.html | head -1 | sed 's/.*content: "//;s/"$//')"
echo "TITLE: $RIF_TITLE"
if [ -n "$BUILDER" ]; then B="$BUILDER"; elif [ -f build2.py ]; then B=build2.py; else B=/home/claude/rif/build2.py; fi
cp body.html /home/claude/rif/eruvin/rr/bak/$(basename $(dirname $D))_$(basename $D)_body.html.old 2>/dev/null
timeout 2400 python3 $B "$T" body.pdf 2>&1 | grep -v '^iter\|^{' | tail -5
python3 /home/claude/rif/eruvin/rr/verify.py body.html
/home/claude/rif/assemble.sh . "$OUT"
