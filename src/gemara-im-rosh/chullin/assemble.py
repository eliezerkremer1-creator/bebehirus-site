import sys
from pypdf import PdfReader, PdfWriter
out, parts = sys.argv[1], sys.argv[2:]
w = PdfWriter(); n = 0
for f in parts:
    for p in PdfReader(f).pages: w.add_page(p); n += 1
while n % 4: w.add_blank_page(width=595.28, height=841.89); n += 1
w.write(out); print(out, n, 'pages')
