# -*- coding: utf-8 -*-
# כל סדר מועד בכרך אחד: שער, תוכן, שתים עשרה מסכתות (כל אחת מתחילה בדף חדש), ראשי התיבות של כל הסדר, מספרי עמודים רצופים.
# Usage: python3 kerech.py   (after layout.py was run on every masechta)
import io, re, html, subprocess as S, os, fitz
R = '/home/claude/mishnah-rav/moed/'; K = R + 'kerech/'
M = [('shabbos', 'שבת'), ('eruvin', 'עירובין'), ('pesachim', 'פסחים'), ('shekalim', 'שקלים'), ('yoma', 'יומא'), ('sukka', 'סוכה'), ('beitza', 'ביצה'),
     ('rh', 'ראש השנה'), ('taanis', 'תענית'), ('megillah', 'מגילה'), ('mk', 'מועד קטן'), ('chagiga', 'חגיגה')]
def gem(n):
    if n in (15, 16): return 'ט' + ('ו' if n == 15 else 'ז')
    return ([''] + list('יכל'))[n // 10] + ([''] + list('אבגדהוזחט'))[n % 10]
idx = lambda s: (R + '../index.html') if s == 'megillah' else R + s + '/index.html'
pp = lambda s, p: (R + '../mishnah-bebehirus-megillah-perek%d-rav.pdf' % p) if s == 'megillah' else R + '%s/perek%d.pdf' % (s, p)
prt = lambda s, p: (R + '../print-p%d.html' % p) if s == 'megillah' else R + '%s/print-p%d.html' % (s, p)
W = lambda t: re.findall('[א-ת]+', re.sub('[֑-ׇ]', '', html.unescape(re.sub('<[^>]+>', ' ', t))))
fonts = re.search(r'(@font-face.*?)\n:root', io.open(idx('shabbos'), encoding='utf8').read(), re.S).group(1).replace('url("fonts/', 'url("../../fonts/')
CSS = fonts + '''
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;direction:rtl;font-family:"David Libre",serif;color:#000}
.pg{width:210mm;height:297mm;padding:16mm 17mm;break-after:page;overflow:hidden;position:relative}.pg:last-child{break-after:auto}
.f{font-family:"Frank Ruhl Libre",serif}
.fr{border:1.6pt solid #000;outline:.6pt solid #000;outline-offset:-2.2mm;height:100%;padding:12mm;text-align:center;display:flex;flex-direction:column;align-items:center}
.fr h1{font-family:"Keter YG";font-size:56pt;margin:44mm 0 6mm;line-height:1.1}.fr h2{font-family:"Frank Ruhl Libre";font-size:36pt;margin:0 0 14mm;font-weight:700}
.fr p{font-size:15pt;line-height:1.6;margin:0}.ru{width:60mm;border-top:1pt solid #000;margin:0 0 10mm}
.toc h2,.srt h2{font-family:"Frank Ruhl Libre";text-align:center;font-size:22pt;margin:0 0 6mm}
.toc .m{display:flex;align-items:baseline;font-family:"Frank Ruhl Libre";font-weight:700;font-size:13.5pt;margin-top:3.4mm}.toc .d{flex:1;border-bottom:.7pt dotted #000;margin:0 2mm}
.toc .p{font-size:10pt;line-height:1.55;margin:.4mm 4mm 0 0}.toc .p span{white-space:nowrap;margin-left:3.2mm}
'''
def chrome(name, body, css=CSS, js=''):
    io.open(K + name + '.html', 'w', encoding='utf8').write('<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body>%s%s</body></html>' % (css, body, js))
    S.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--virtual-time-budget=60000', '--no-pdf-header-footer', '--print-to-pdf=' + K + name + '.pdf', 'file://' + K + name + '.html'], capture_output=True)
    return fitz.open(K + name + '.pdf')
# --- the masechtos
out = fitz.open(); toc = []; marks = []; srt = []; blanks = []
for _ in range(4): out.new_page(width=594.96, height=841.92)          # title + its back, contents + its back
for s, name in M:
    h = io.open(idx(s), encoding='utf8').read(); P = sorted({int(x) for x in re.findall(r'id="p(\d+)-m1"', h)})
    if len(out) % 2: blanks.append(len(out)); out.new_page(width=594.96, height=841.92)      # every masechta begins on a new leaf
    row = []
    for p in P:
        # the printed perek must hold exactly the text of the current page
        q = io.open(prt(s, p), encoding='utf8').read(); q = q[:q.find('<div id="tails">')]
        for c in ('rv', 'guf', 'pk'):
            a = W(' '.join(re.findall(r'<p class="%s"[^>]*>(.*?)</p>' % c, re.sub(r'<span class="(?:mk|num)[^"]*">.*?</span>', '', q), re.S)))
            i = h.find('id="p%d-psk"' % p); i = i if i >= 0 else h.find('id="p%d-m1"' % p)
            b = W(' '.join(re.findall(r'<p class="%s"[^>]*>(.*?)</p>' % c, h[i:h.find('id="p%d-rtp"' % p)], re.S)))
            assert a == b, (s, p, c, len(a), len(b))
        row.append((p, len(out) + 1)); marks.append((2, 'פרק ' + gem(p), len(out) + 1)); d = fitz.open(pp(s, p)); out.insert_pdf(d)
    marks.insert(len(marks) - len(P), (1, 'מסכת ' + name, row[0][1])); toc.append((name, row))
    x = re.search(r'<section class="x" id="rtm">(.*?)</section>', h, re.S).group(1); x = re.search(r'<p class="rt[^"]*">(.*)</p>', x, re.S).group(1); pr = ['<span class="rtl">' + y.strip() for y in x.split('<span class="rtl">')[1:]]
    assert len(pr) == len(P), (s, len(pr)); srt.append((name, pr))
# --- rashei teivos of the whole seder
if len(out) % 2: blanks.append(len(out)); out.new_page(width=594.96, height=841.92)
body = '<div class="srt"><h2>ראשי תיבות של כל סדר מועד</h2>' + ''.join('<h3>מסכת %s</h3>%s' % (n, ''.join('<p class="rt">%s</p>' % x for x in pr)) for n, pr in srt) + '</div>'
css = CSS.replace('@page{size:A4;margin:0}', '@page{size:A4;margin:15mm 15mm 17mm}') + '''.srt h3{font-family:"Frank Ruhl Libre";font-size:13pt;margin:4mm 0 1mm;border-bottom:.6pt solid #777;break-after:avoid}
.rt{margin:0 0 1mm;font-family:"Frank Ruhl Libre",serif;font-size:9.2pt;letter-spacing:.03em;line-height:1.42;text-align:justify;orphans:2;widows:2}
.rtl{font-size:7.2pt;letter-spacing:0;color:#444;border:.6pt solid #777;padding:0 1.2mm;margin:0 .4mm 0 1mm}.rtn{font-weight:700;border:.6pt solid #000;padding:0 1mm;margin-right:.4mm;letter-spacing:0;font-size:8.2pt}'''
d = chrome('srt', body, css); rtp = len(out) + 1; out.insert_pdf(d); marks.append((1, 'ראשי תיבות של כל הסדר', rtp))
if len(out) % 2: out.new_page(width=594.96, height=841.92)
# --- title + contents
ln = lambda a, n: '<div class="m"><span>%s</span><span class="d"></span><span>%d</span></div>' % (a, n)
t = '<div class="pg"><div class="fr"><div class="f" style="align-self:flex-start;font-size:10pt">בס״ד</div><h1>משנה בבהירות</h1><h2>סדר מועד</h2><div class="ru"></div><p>המשנה עם ביאור משולב<br>מדברי רבי עובדיה מברטנורא<br>ופירושו במלואו</p><p style="margin-top:9mm;font-size:13pt">עם פסוקי כל פרק, ראשי תיבות לחזרה בעל פה<br>ולוח חזרות לכל מסכת</p></div></div>'
t += '<div class="pg toc"><h2>תוכן</h2>' + ''.join(ln('מסכת ' + n, r[0][1]) + '<div class="p">' + ' '.join('<span>פרק %s – %d</span>' % (gem(p), a) for p, a in r) + '</div>' for n, r in toc) + ln('ראשי תיבות של כל סדר מועד', rtp) + '</div>'
f = chrome('front', t); assert len(f) == 2, len(f)
# --- final: 3 mm more on the bound side (the right of an odd page, the left of an even one), and page numbers
fin = fitz.open(); N = len(out); SH = 3 * 72 / 25.4; white = {2, 4, N if not out[N-1].get_text().strip() else 0} | {b + 1 for b in blanks}
for i in range(N):
    pg = fin.new_page(width=594.96, height=841.92); n = i + 1
    if n == 1: pg.show_pdf_page(pg.rect, f, 0); continue
    if n == 3: pg.show_pdf_page(pg.rect, f, 1)
    elif n not in white: dx = -SH if n % 2 else SH; pg.show_pdf_page(pg.rect + (dx, 0, dx, 0), out, i)
    if n not in white: w = fitz.get_text_length(str(n), 'tiro', 10); pg.insert_text((297.5 - w / 2, 841.92 - 22), str(n), fontname='tiro', fontsize=10)
fin.set_toc([[l, a, b] for l, a, b in marks]); fin.set_metadata({'title': 'משנה בבהירות – סדר מועד'})
fin.save(K + 'mishnah-bebehirus-seder-moed.pdf', garbage=4, deflate=True)
print('pages', N, 'sheets', (N + 1) // 2, 'blank', sorted(white), 'rt', rtp, [(n, r[0][1]) for n, r in toc])
