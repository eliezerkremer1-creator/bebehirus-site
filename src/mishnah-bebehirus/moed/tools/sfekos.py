# -*- coding: utf-8 -*-
# sfekos.py <slug> <perek> <json>  – קובץ בדיקה לאליעזר: הפרק עם מקומות הספק צבועים וממוספרים, ובסופו השאלות.
# json: {"title":..., "items":[[mishnah, gloss-prefix, question], ...], "removed":[text,...]}
import io, re, sys, json, os, shutil, subprocess as S
slug, P, J = sys.argv[1], int(sys.argv[2]), json.load(io.open(sys.argv[3], encoding='utf8'))
R = '/home/claude/mishnah-rav/moed/'; O = R + slug + '-sfekos/'; os.makedirs(O, exist_ok=True)
H = [u'א',u'ב',u'ג',u'ד',u'ה',u'ו',u'ז',u'ח',u'ט',u'י',u'יא',u'יב',u'יג',u'יד',u'טו',u'טז',u'יז',u'יח',u'יט',u'כ']
s = io.open(R + slug + '/index.html', encoding='utf8').read(); rows = []
for n, (k, pre, q) in enumerate(J['items'], 1):
    a = s.index('<section class="m" id="p%d-m%d">' % (P, k)); b = s.index('</section>', a); sec = s[a:b]
    m = re.search(u'<span class="g">(– )?' + re.escape(pre), sec); assert m, (k, pre)
    gl = re.sub('<[^>]+>', '', sec[m.start():sec.index('</span>', m.start())]).strip(u'–. ')
    sec = sec[:m.start()] + u'<span class="sq">%d</span>' % n + sec[m.start():].replace('<span class="g">', '<span class="g sfk">', 1)
    s = s[:a] + sec + s[b:]; rows.append((n, k, gl, q))
io.open(O + 'index.html', 'w', encoding='utf8').write(s)
if os.path.exists(R + slug + '/pesukim.json'): shutil.copy(R + slug + '/pesukim.json', O)
S.run(['python3', R + 'tools/layout.py', slug + '-sfekos', str(P)], capture_output=True)
h = u'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>@page{size:A4;margin:16mm}body{font-family:"Frank Ruhl Libre",serif;font-size:12.5pt;line-height:1.6}h1{font-size:19pt;text-align:center;margin:0 0 2mm}h2{font-size:14pt;margin:7mm 0 1mm;border-bottom:.6pt solid #000}.n{font-weight:700;border:.8pt solid #000;border-radius:3mm;padding:0 1.6mm;background:#ffe96b;-webkit-print-color-adjust:exact}.s{color:#333}p{margin:1.4mm 0}.q{margin:0 8mm 3.5mm 0}</style></head><body><h1>%s – הספקות</h1><p style="text-align:center">המקומות מסומנים בפרק בצהוב ובמספר. כולם כרגע בגוף.</p>' % J['title']
for n, k, gl, q in rows:
    h += u'<p><span class="n">%d</span> משנה %s: <span class="s">״%s״</span></p><p class="q">%s</p>' % (n, H[k-1], gl if len(gl) < 120 else gl[:115] + u'…', q)
if J.get('removed'):
    h += u'<h2>מה שהוצאתי מהגוף בפרק הזה לפי הכללים החדשים</h2>' + u''.join(u'<p>• %s</p>' % x for x in J['removed'])
io.open(O + 'q.html', 'w', encoding='utf8').write(h + u'</body></html>')
S.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + O + 'q.pdf', 'file://' + O + 'q.html'], capture_output=True)
out = R + slug + '/mishnah-bebehirus-%s-perek%d-sfekos.pdf' % (slug, P)
S.run(['qpdf', '--empty', '--pages', O + 'perek%d.pdf' % P, O + 'q.pdf', '--', out], check=True); print(out)
