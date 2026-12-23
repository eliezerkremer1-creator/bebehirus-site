# Builds shaar-haigulim.pdf from text.txt (A5 pages; print 2 per side of A4 as a booklet)
import html, sys
from weasyprint import HTML
t=open('text.txt',encoding='utf8').read()
paras=[p.strip() for p in t.split('\n\n') if p.strip()]
circles=''.join(f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#000" stroke-width="0.6"/>' for r in range(14,96,9))
fig=f'<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="52mm" height="52mm">{circles}<line x1="100" y1="5" x2="100" y2="104" stroke="#000" stroke-width="1.6"/></svg></div>'
out=[]
for i,p in enumerate(paras):
    if p=='@@FIG@@': out.append(fig); continue
    h=html.escape(p,quote=False)
    for s in ['(ס"א נאצל)',"(פי' ולא עד בכלל)"]:
        h=h.replace(s,f'<span class="sm">{s}</span>')
    if i==0: h='<span class="open">הקדמה</span>'+h[len('הקדמה'):]
    out.append(f'<p class="{"first" if i==0 else ""}">{h}</p>')
doc=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:FR;src:url(fonts/FrankRuhlLibre-Regular.ttf);font-weight:400}}
@font-face{{font-family:FR;src:url(fonts/FrankRuhlLibre-Bold.ttf);font-weight:700}}
@page{{size:A5;margin:17mm 15mm 19mm 15mm;@bottom-center{{content:counter(page);font-family:FR;font-size:9.5pt}}
 @top-center{{content:"אוצרות חיים · שער העיגולים";font-family:FR;font-size:9pt}}}}
@page:first{{@top-center{{content:none}}}}
body{{font-family:FR;font-size:13pt;line-height:1.62;text-align:justify;direction:rtl}}
h1{{font-size:27pt;text-align:center;margin:2mm 0 1mm;font-weight:700}}
.sub{{text-align:center;font-size:10pt;margin:0 0 5mm}}
.rule{{width:30mm;border-top:0.4pt solid #000;margin:0 auto 5mm}}
h2{{font-size:19pt;text-align:center;margin:0;font-weight:700}}
.sub2{{text-align:center;font-size:13pt;margin:1mm 0 7mm}}
p{{margin:0 0 2.2mm;text-indent:1.2em;orphans:2;widows:2}}
p.first{{text-indent:0}}
.open{{font-weight:700;font-size:15pt}}
.sm{{font-size:10pt}}
.fig{{text-align:center;margin:3mm 0 3mm}}
</style></head><body>
<h1>אוצרות חיים</h1>
<div class="sub">לרבינו חיים ויטאל זלה"ה, מפי רבו האר"י ז"ל</div>
<div class="rule"></div>
<h2>שער העיגולים</h2>
<div class="sub2">דרוש אדם קדמון</div>
{''.join(out)}
<div class="rule" style="margin-top:6mm"></div>
</body></html>'''
open('shaar-haigulim.html','w',encoding='utf8').write(doc)
d=HTML(string=doc,base_url='.').render()
d.write_pdf('shaar-haigulim.pdf'); print('pages',len(d.pages))
