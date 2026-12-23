#!/bin/bash
# usage: mk.sh N "name" "ordinal"
N=$1; NAME=$2; ORD=$3
cd /home/claude/rif/shabbos/p$N
E=$(printf '  ')
RIF_TITLE="רי״ף${E}${NAME}${E}פרק ${ORD}${E}שבת" python3 /home/claude/rif/build2.py rif$N.txt body.pdf 2>&1 | grep -v '^iter'
RIF_MAS="מסכת שבת" RIF_PRK="פרק ${ORD} · ${NAME}" python3 /home/claude/rif/covers.py >/dev/null
/home/claude/rif/assemble.sh . /home/claude/rif/shabbos/p$N/rif_shabbos_perek$N.pdf
