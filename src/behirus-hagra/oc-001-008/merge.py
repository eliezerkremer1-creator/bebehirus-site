# מאחד את הסימנים לקובץ אחד, עם סימניות לכל סימן
from pypdf import PdfReader, PdfWriter
fs = [('א', 'פלט/שולחן ערוך סימן א - בהירות הגרא.pdf'), ('ב', 'פלט/סימן ב.pdf'), ('ג', 'פלט/סימן ג.pdf'), ('ד', 'פלט/סימן ד.pdf')]
w = PdfWriter(); p = 0
for n, f in fs:
    r = PdfReader(f)
    for pg in r.pages: w.add_page(pg)
    w.add_outline_item('סימן ' + n, p); p += len(r.pages)
w.write('פלט/בהירות הגרא - סימנים א-ד.pdf'); print(p, 'עמודים')
