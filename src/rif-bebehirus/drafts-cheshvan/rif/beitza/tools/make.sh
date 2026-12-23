#!/bin/bash
# usage: make.sh <perekdir> "<perek name>" "<perek ordinal word>" "<masechta>" <N> <n|w> <file-masechta-latin>
set -e
D=$1; NAME=$2; ORD=$3; MAS=$4; N=$5; V=$6; LAT=$7
cd $D
cp /home/claude/rif/beitza/tools/build_$V.py build2.py
cp /home/claude/rif/rh/p4/chk.py /home/claude/rif/rh/p4/pasuk.py .
E=$' '
export RIF_TITLE="רי״ף${E}${E}${NAME}${E}${E}פרק ${ORD}${E}${E}${MAS}"
timeout 1500 python3 build2.py rif$N.txt body.pdf 2>&1 | grep -v "^{" | tail -5
RIF_MAS="מסכת ${MAS}" RIF_PRK="פרק ${ORD} · ${NAME}" python3 /home/claude/rif/covers.py
/home/claude/rif/assemble.sh . $D/rif_${LAT}_perek$N.pdf
rm -rf pv; mkdir pv; pdftoppm -r 50 -png body.pdf pv/b
pdfinfo body.pdf | grep Pages
