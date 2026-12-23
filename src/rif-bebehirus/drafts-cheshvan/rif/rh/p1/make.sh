#!/bin/bash
cd "$(dirname "$0")"
E=$' '
export RIF_TITLE="רי״ף${E}${E}$1${E}${E}פרק $2${E}${E}ראש השנה"
timeout 1200 python3 build2.py rif$3.txt body.pdf 2>&1 | grep -v "^{" | tail -4
rm -rf pv; mkdir pv; pdftoppm -r 60 -png body.pdf pv/b
