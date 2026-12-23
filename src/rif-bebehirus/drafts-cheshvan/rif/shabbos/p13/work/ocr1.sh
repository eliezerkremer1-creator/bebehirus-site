#!/bin/bash
# usage: ocr1.sh page outdir
P=/mnt/user-data/attachments/ca32e932-7689-5742-a9d3-0581d001dc3a/65b8af4b-Hebrewbooks_org_46683.pdf
export TESSDATA_PREFIX=/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/tess
export OMP_THREAD_LIMIT=1
n=$1; d=$2
[ -f $d/t$n.tsv ] && exit 0
pdftoppm -f $n -l $n -r 300 -gray -png -singlefile $P $d/hi-$n
tesseract $d/hi-$n.png $d/t$n -l heb --psm 3 -c tessedit_create_tsv=1 >/dev/null 2>&1
