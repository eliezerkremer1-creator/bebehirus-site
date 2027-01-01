# -*- coding: utf-8 -*-
# מסכת מגילה מוכנה לדפוס: שער, הקדמה, המשנה, התוספתא; כל חלק מתחיל בדף חדש; מספרי עמודים ו-3 מ"מ נוספים בצד הכריכה.
import io, re, subprocess as S, fitz
R = '/home/claude/mishnah-rav/moed/'; K = R + 'megillah-sefer/'; W, H = 594.96, 841.92
fonts = re.search(r'(@font-face.*?)\n:root', io.open(R + 'megillah/index.html', encoding='utf8').read(), re.S).group(1).replace('url("fonts/', 'url("../../fonts/')
CSS = fonts + '''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;direction:rtl;font-family:"David Libre",serif;color:#000}
.pg{width:210mm;height:297mm;padding:16mm 17mm;break-after:page;overflow:hidden}.pg:last-child{break-after:auto}
.fr{border:1.6pt solid #000;outline:.6pt solid #000;outline-offset:-2.2mm;height:100%;padding:12mm;text-align:center;display:flex;flex-direction:column;align-items:center}
.fr h1{font-family:"Keter YG";font-size:56pt;margin:44mm 0 6mm;line-height:1.1}.fr h2{font-family:"Frank Ruhl Libre";font-size:36pt;margin:0 0 14mm;font-weight:700}
.fr p{font-size:15pt;line-height:1.6;margin:0}.ru{width:60mm;border-top:1pt solid #000;margin:0 0 10mm}
.dv{display:flex;height:100%;align-items:center;justify-content:center;flex-direction:column;text-align:center}.dv h2{font-family:"Keter YG";font-size:44pt;margin:0 0 4mm}.dv p{font-family:"Frank Ruhl Libre";font-size:16pt;margin:0}'''
def chrome(name, body):
    io.open(K + name + '.html', 'w', encoding='utf8').write('<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, body))
    S.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--virtual-time-budget=30000', '--no-pdf-header-footer', '--print-to-pdf=' + K + name + '.pdf', 'file://' + K + name + '.html'], capture_output=True)
    return fitz.open(K + name + '.pdf')
f = chrome('front', '<div class="pg"><div class="fr"><div style="align-self:flex-start;font-size:10pt;font-family:\'Frank Ruhl Libre\'">בס״ד</div><h1>משנה בבהירות</h1><h2>מסכת מגילה</h2><div class="ru"></div><p>המשנה עם ביאור משולב<br>מדברי רבי עובדיה מברטנורא<br>ופירושו במלואו</p><p style="margin-top:9mm;font-size:13pt">עם פסוקי כל פרק, ראשי תיבות לחזרה בעל פה<br>ולוח מאה ואחת חזרות</p><p style="margin-top:9mm">ועמה התוספתא<br><span style="font-size:13pt">בנוסח כתב יד וינה, עם ביאור משולב</span></p></div></div>'
           '<div class="pg"><div class="dv"><h2>תוספתא</h2><p>מסכת מגילה</p></div></div>')
assert len(f) == 2
out = fitz.open(); white = set(); marks = []
def blank(): out.new_page(width=W, height=H); white.add(len(out))
def leaf():
    if len(out) % 2: blank()
out.new_page(width=W, height=H); blank()                       # 1 title, 2 its back
marks.append((1, 'הקדמה', 3)); out.insert_pdf(fitz.open(R + 'hakdama/mishnah-bebehirus-hakdama.pdf'))
leaf(); marks.append((1, 'משנה', len(out) + 1)); out.insert_pdf(fitz.open(R + 'megillah/mishnah-bebehirus-megillah.pdf'))
leaf(); dv = len(out) + 1; out.new_page(width=W, height=H); blank(); marks.append((1, 'תוספתא', len(out) + 1)); out.insert_pdf(fitz.open(R + 'tosefta-megillah/mishnah-bebehirus-tosefta-megillah.pdf'))
N = len(out); SH = 3 * 72 / 25.4; fin = fitz.open()
for i in range(N):
    pg = fin.new_page(width=W, height=H); n = i + 1
    if n == 1: pg.show_pdf_page(pg.rect, f, 0); continue
    if n == dv: pg.show_pdf_page(pg.rect, f, 1); continue
    if n in white: continue
    dx = -SH if n % 2 else SH; pg.show_pdf_page(pg.rect + (dx, 0, dx, 0), out, i)
    w = fitz.get_text_length(str(n), 'tiro', 10); pg.insert_text((297.5 - w / 2, H - 22), str(n), fontname='tiro', fontsize=10)
fin.set_toc([[l, a, b] for l, a, b in marks]); fin.set_metadata({'title': 'משנה בבהירות – מסכת מגילה'})
fin.save(K + 'mishnah-bebehirus-megillah-sefer.pdf', garbage=4, deflate=True)
print('pages', N, 'sheets', (N + 1) // 2, 'blank', sorted(white), marks, 'divider', dv)
