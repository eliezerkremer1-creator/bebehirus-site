#!/bin/bash
# usage: make.sh "<perek name>" "<perek number word>" <N>
cd "$(dirname "$0")"
E=$' '
export RIF_TITLE="רי״ף${E}${E}$1${E}${E}פרק $2${E}${E}מועד קטן"
timeout 1500 python3 build2.py rif$3.txt body.pdf 2>&1 | grep -v "^{" | tail -6
rm -rf pv; mkdir pv; pdftoppm -r 60 -png body.pdf pv/b
