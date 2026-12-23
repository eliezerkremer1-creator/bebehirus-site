#!/bin/bash
# build.sh N "<name>" "<ordinal>"
E2=$'  '
RIF_TITLE="רי״ף${E2}$2${E2}פרק $3${E2}כתובות" python3 build2.py rif$1.txt body.pdf 2>&1 | grep -v '^iter' | tail -4
RIF_MAS="מסכת כתובות" RIF_PRK="פרק $3 · $2" python3 /home/claude/rif/covers.py >/dev/null
/home/claude/rif/assemble.sh . $PWD/rif_kesubos_perek$1.pdf
