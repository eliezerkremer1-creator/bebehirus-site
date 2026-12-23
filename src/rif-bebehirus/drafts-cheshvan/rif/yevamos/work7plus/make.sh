#!/bin/bash
# usage: make.sh N "שם" "שמיני"
N=$1; NAME=$2; ORD=$3
D=/home/claude/rif/yevamos/p$N; cd $D || exit 1
cp -n /home/claude/rif/p9/build2.py /home/claude/rif/p9/chk.py /home/claude/rif/p9/pasuk.py . 2>/dev/null
cmp -s /home/claude/rif/p9/build2.py build2.py || cp /home/claude/rif/p9/build2.py .
T=/home/claude/rif/yevamos/work7plus/tools
echo "== wdiff"; python3 $T/wdiff.py rif$N.txt raw$N.txt | tail -40
echo "== selfcheck"; python3 $T/selfcheck.py rif$N.txt | grep -v 'HAGAHA OK'
grep -n 'PASUK\|\*\*[^*]*$' rif$N.txt | grep -v '\*\*.*\*\*' | head
E=$' '
export RIF_TITLE="רי״ף${E}${E}${NAME}${E}${E}פרק ${ORD}${E}${E}יבמות"
python3 build2.py rif$N.txt body.pdf 2>&1 | grep -v '^iter\|^{' 
RIF_MAS="מסכת יבמות" RIF_PRK="פרק ${ORD} · ${NAME}" python3 /home/claude/rif/covers.py >/dev/null
/home/claude/rif/assemble.sh . $D/rif_yevamos_perek$N.pdf
mkdir -p pv; rm -f pv/*; pdftoppm -r 80 -png body.pdf pv/b
