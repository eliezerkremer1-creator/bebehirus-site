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
.cv{padding:13mm 14mm}.cv .o{height:100%;border:2.2pt solid #000;padding:2mm}.cv .in{height:100%;border:.7pt solid #000;position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:16mm 14mm 14mm}
.cn{position:absolute;width:22mm;height:22mm}.cn.tl{top:3mm;left:3mm}.cn.tr{top:3mm;right:3mm;transform:scaleX(-1)}.cn.bl{bottom:3mm;left:3mm;transform:scaleY(-1)}.cn.br{bottom:3mm;right:3mm;transform:scale(-1,-1)}
.bsd{position:absolute;top:7mm;right:30mm;font-family:"Frank Ruhl Libre";font-size:10pt}
.top{font-family:"Frank Ruhl Libre";font-size:13pt;letter-spacing:.18em;margin-top:14mm}
.cv h1{font-family:"Keter YG";font-weight:700;font-size:74pt;line-height:1.08;margin:14mm 0 9mm}
.orn{width:78mm;height:7mm}
.mas{margin:9mm 0;border-top:1.2pt solid #000;border-bottom:1.2pt solid #000;padding:3.5mm 16mm 4.5mm;position:relative}.mas:before,.mas:after{content:"";position:absolute;left:0;right:0;border-top:.5pt solid #000}.mas:before{top:1.2mm}.mas:after{bottom:1.2mm}
.mas span{display:block;font-family:"Frank Ruhl Libre";font-size:15pt;letter-spacing:.3em;margin-right:-.3em}.mas b{font-family:"Keter YG";font-size:50pt;line-height:1.1}
.d1{font-family:"Frank Ruhl Libre";font-size:16pt;line-height:1.6;margin:9mm 0 0}.d2{font-size:11.5pt;margin:5mm 0 0}
.tos{margin-top:auto;font-family:"Frank Ruhl Libre";font-size:12pt;line-height:1.6;border-top:.7pt solid #000;padding-top:4mm;width:70%}.tos b{font-size:15pt}
.dv{display:flex;height:100%;align-items:center;justify-content:center;flex-direction:column;text-align:center}.dv h2{font-family:"Keter YG";font-size:44pt;margin:0 0 4mm}.dv p{font-family:"Frank Ruhl Libre";font-size:16pt;margin:0 0 5mm}.dv .ad{direction:ltr;font-weight:700;font-size:17pt;margin-top:8mm}'''
def chrome(name, body):
    io.open(K + name + '.html', 'w', encoding='utf8').write('<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, body))
    S.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--virtual-time-budget=30000', '--no-pdf-header-footer', '--print-to-pdf=' + K + name + '.pdf', 'file://' + K + name + '.html'], capture_output=True)
    return fitz.open(K + name + '.pdf')
f = chrome('front', """<div class="pg cv"><div class="o"><div class="in"><svg class="cn tr" viewBox="0 0 60 60"><path d="M4 56V18Q4 4 18 4H56" fill="none" stroke="#000" stroke-width="1.6"/><path d="M10 56V22Q10 10 22 10H56" fill="none" stroke="#000" stroke-width=".7"/><path d="M16 30q0-14 14-14q-9 5-9 14q0-9 -5 0z" fill="#000"/><circle cx="21" cy="21" r="2.2" fill="#000"/></svg><svg class="cn tl" viewBox="0 0 60 60"><path d="M4 56V18Q4 4 18 4H56" fill="none" stroke="#000" stroke-width="1.6"/><path d="M10 56V22Q10 10 22 10H56" fill="none" stroke="#000" stroke-width=".7"/><path d="M16 30q0-14 14-14q-9 5-9 14q0-9 -5 0z" fill="#000"/><circle cx="21" cy="21" r="2.2" fill="#000"/></svg><svg class="cn br" viewBox="0 0 60 60"><path d="M4 56V18Q4 4 18 4H56" fill="none" stroke="#000" stroke-width="1.6"/><path d="M10 56V22Q10 10 22 10H56" fill="none" stroke="#000" stroke-width=".7"/><path d="M16 30q0-14 14-14q-9 5-9 14q0-9 -5 0z" fill="#000"/><circle cx="21" cy="21" r="2.2" fill="#000"/></svg><svg class="cn bl" viewBox="0 0 60 60"><path d="M4 56V18Q4 4 18 4H56" fill="none" stroke="#000" stroke-width="1.6"/><path d="M10 56V22Q10 10 22 10H56" fill="none" stroke="#000" stroke-width=".7"/><path d="M16 30q0-14 14-14q-9 5-9 14q0-9 -5 0z" fill="#000"/><circle cx="21" cy="21" r="2.2" fill="#000"/></svg>
<div class="bsd">בס״ד</div>
<div class="top">ששה סדרי משנה · סדר מועד</div>
<h1>משנה<br>בבהירות</h1>
<svg class="orn" viewBox="0 0 240 20"><path d="M0 10H92M148 10H240" stroke="#000" stroke-width=".9"/><path d="M120 2l8 8-8 8-8-8z" fill="#000"/><path d="M100 10l5-5 5 5-5 5zM130 10l5-5 5 5-5 5z" fill="none" stroke="#000" stroke-width=".9"/><circle cx="92" cy="10" r="1.6"/><circle cx="148" cy="10" r="1.6"/></svg>
<div class="mas"><span>מסכת</span><b>מגילה</b></div>
<svg class="orn" viewBox="0 0 240 20"><path d="M0 10H92M148 10H240" stroke="#000" stroke-width=".9"/><path d="M120 2l8 8-8 8-8-8z" fill="#000"/><path d="M100 10l5-5 5 5-5 5zM130 10l5-5 5 5-5 5z" fill="none" stroke="#000" stroke-width=".9"/><circle cx="92" cy="10" r="1.6"/><circle cx="148" cy="10" r="1.6"/></svg>
<p class="d1">להבנת החידוש שבחוברת זו<br>נא לקרוא את ההקדמה</p>
<div class="tos"><b>ועמה תוספתא בבהירות</b><br>בנוסח כתב יד וינה, עם ביאור משולב</div>
</div></div></div>"""
           '<div class="pg"><div class="dv em"><p><b>הערות ותיקונים</b> – נשמח לשמוע.</p><p><b>לקבלת החוברת</b> – כתבו לנו.</p><p class="ad">bebehirus@gmail.com</p><p style="margin-top:9mm"><b>לקבלת סדר שלם</b> – התקשרו:</p><p class="ad" style="direction:ltr">053-416-3056</p></div></div>')
assert len(f) == 2
out = fitz.open(); white = set(); marks = []
out.new_page(width=W, height=H); out.new_page(width=W, height=H)          # 1 שער, 2 הערות ותיקונים
hk = fitz.open(R + 'hakdama/mishnah-bebehirus-hakdama.pdf'); assert len(hk) == 2, len(hk)
marks.append((1, 'הקדמה', 3)); out.insert_pdf(hk)
marks.append((1, 'משנה', len(out) + 1)); out.insert_pdf(fitz.open(R + 'megillah/mishnah-bebehirus-megillah.pdf'))
marks.append((1, 'תוספתא בבהירות', len(out) + 1)); out.insert_pdf(fitz.open(R + 'tosefta-megillah/mishnah-bebehirus-tosefta-megillah.pdf')); dv = 2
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
