import sys
from pypdf import PdfReader, PdfWriter
out, back, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
w = PdfWriter(); n = 0
for f in parts:
    for p in PdfReader(f).pages: w.add_page(p); n += 1
while (n + 1) % 4: w.add_blank_page(width=595.28, height=841.89); n += 1
w.add_page(PdfReader(back).pages[0]); n += 1
w.write(out); print(out, n, 'pages')
