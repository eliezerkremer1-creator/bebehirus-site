#!/bin/bash
# mkpdf.sh LO HI "outname.pdf"
cd "$(dirname "$0")"
python3 - <<PY
import os
from PIL import Image
os.makedirs('imgp',exist_ok=True)
for f in os.listdir('img'):
    s='img/'+f;d='imgp/'+f
    if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(s):
        im=Image.open(s).convert('RGB');im.thumbnail((900,900));im.save(d,'JPEG',quality=66)
PY
sed "s#img/#imgp/#g; s#'book_web.html'#'book_part.html'#" build_web.py > build_web_pdf.py
python3 build_web_pdf.py $1 $2 >/dev/null 2>&1
node pdfp.js >/dev/null 2>&1
mv part.pdf "$3"
ls -la "$3"
