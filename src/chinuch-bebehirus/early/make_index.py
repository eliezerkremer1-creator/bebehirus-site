# Adds two indexes (מפתח המצוות לפי הסדר + מפתח לפי נושאים) before the back cover of each volume PDF.
import json, re, sys
from weasyprint import HTML
from pypdf import PdfReader, PdfWriter

L = json.load(open('mitzvos_list.json'))
TOP = json.load(open('topics.json'))
title = {m['n']: m['title'] for m in L}
VOLN = {'1': 'חלק א', '2': 'חלק ב'}

def heb(n):
    U=[(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]
    r=''
    for v,c in U:
        while n>=v: r+=c; n-=v
    r=r.replace('יה','טו').replace('יו','טז')
    return (r[:-1]+'״'+r[-1]) if len(r)>1 else r+'׳'

def build(vol, fmt):
    pages = {v: json.load(open(f'pages_vol{v}_{fmt}.json')) for v in ('1', '2')}
    where = {}
    for v in ('1', '2'):
        for n, p in pages[v].items(): where[n] = (v, p)
    meta = json.load(open(f'meta_vol{vol}_{fmt}.json'))
    start = meta['body_end'] + 1
    A4 = fmt == 'a4'
    css = '''@page{size:%s;margin:%s;@bottom-center{content:counter(page);font:10pt "Frank Ruhl Libre"}}
    html{counter-reset:page %d}
    body{font-family:"Frank Ruhl Libre",serif;direction:rtl;font-size:%s;line-height:1.45;color:#111;margin:0}
    h1{font-size:%s;text-align:center;color:#7d1d14;margin:0 0 4mm;page-break-before:always;column-span:all}
    h1:first-child{page-break-before:avoid}
    .intro{text-align:center;font-size:.9em;color:#555;margin-bottom:4mm;column-span:all}
    .cols{column-count:%d;column-gap:8mm;column-rule:.3mm solid #ccc}
    h2{font-size:1.15em;color:#1d2d4d;margin:3mm 0 1mm;border-bottom:.3mm solid #b08a2e;break-after:avoid}
    h3{font-size:1em;color:#7d1d14;margin:2mm 0 .5mm;break-after:avoid}
    .e{display:flex;gap:2mm;break-inside:avoid;padding:.2mm 0}
    .e .n{flex:none;width:9mm;font-weight:700;color:#1d2d4d}
    .e .t{flex:1}
    .e .p{flex:none;font-weight:700;color:#7d1d14;white-space:nowrap}
    ''' % ('A4' if A4 else 'A5', '16mm 15mm 16mm 15mm' if A4 else '16mm 14mm 16mm 14mm', start - 1,
           '10pt' if A4 else '9.5pt', '20pt' if A4 else '16pt', 2 if A4 else 1)
    def ent(n, show_vol=True):
        v, p = where[n]
        pg = (VOLN[v] + ' ' if (show_vol and v != vol) else '') + 'עמ׳ ' + str(p)
        return '<div class="e"><span class="n">%s</span><span class="t">%s</span><span class="p">%s</span></div>' % (n, re.sub(r'\*\*', '', title[n]), pg)
    # 1. index by order, for this volume only
    h = '<h1>מפתח המצוות</h1><div class="intro">כסדר הפרשיות שבחלק זה</div><div class="cols">'
    cur = None
    for m in L:
        if m['n'] not in pages[vol]: continue
        if m['parsha'] != cur:
            cur = m['parsha']; h += '<h2>%s</h2>' % cur
        h += ent(m['n'], False)
    h += '</div>'
    # 2. topical index, whole book
    h += '<h1>מפתח לפי נושאים</h1><div class="intro">לכל ספר החינוך. מצוה שבחלק האחר – מצוין בה מספר החלק</div><div class="cols">'
    for t in TOP:
        h += '<h2>%s</h2>' % t['topic']
        for s in t['sub']:
            if s['name'] and s['name'] != t['topic']: h += '<h3>%s</h3>' % s['name']
            for n in s['mitzvos']: h += ent(n)
    h += '</div>'
    doc = '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>' + css + '</style></head><body>' + h + '</body></html>'
    HTML(string=doc).write_pdf('/tmp/_idx.pdf')
    out = 'ספר_החינוך_בבהירות_' + VOLN[vol].replace(' ', '_') + ('_A4' if A4 else '') + '.pdf'
    r = PdfReader(out); P = r.pages
    w = PdfWriter()
    for p in P[:meta['body_end']]: w.add_page(p)
    for p in PdfReader('/tmp/_idx.pdf').pages: w.add_page(p)
    k = (-(len(w.pages) + 1)) % 4
    for _ in range(k): w.add_blank_page(width=float(P[0].mediabox.width), height=float(P[0].mediabox.height))
    w.add_page(P[-1]); w.write(out)
    print(out, len(w.pages))

for v in ('1', '2'):
    for f in ('a5', 'a4'):
        build(v, f)
