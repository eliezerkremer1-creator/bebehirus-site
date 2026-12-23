#!/bin/bash
# make.sh <srcN> <N> <name> <perek-heb> <mas-heb> <mas-file> <MAS for rashi>
cd "$(dirname "$0")"
E=$' '
python3 /home/claude/rif/yoma/tools/fill.py "$7" src$2.txt rif$2.txt || exit 1
export RIF_TITLE="רי״ף${E}${E}$3${E}${E}פרק $4${E}${E}$5"
timeout 1800 python3 build2.py rif$2.txt body.pdf 2>&1 | grep -v "^{" | grep -v WARN | tail -5
RIF_MAS="מסכת $5" RIF_PRK="פרק $4 · $3" python3 /home/claude/rif/covers.py >/dev/null 2>&1
/home/claude/rif/assemble.sh . $PWD/rif_$6_perek$2.pdf
rm -rf pv; mkdir pv; pdftoppm -r 70 -png body.pdf pv/b
