#!/bin/bash
# usage: assemble.sh <dir-with-body.pdf> <out.pdf>   (run covers.py first in that dir with RIF_MAS/RIF_PRK)
cd "$1"
python3 - "$2" <<'PY'
import sys
from pypdf import PdfReader, PdfWriter
w=PdfWriter(); b=PdfReader('body.pdf'); W,H=b.pages[0].mediabox.width,b.pages[0].mediabox.height
w.append('cover_front.pdf'); w.append('/home/claude/rif/dedication.pdf'); w.append('body.pdf')
while (len(w.pages)+1)%4: w.add_blank_page(width=W,height=H)
w.append('cover_back.pdf'); w.write(sys.argv[1]); print(len(w.pages),'pages')
PY
