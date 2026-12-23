# Builds the plain Otzros Chaim booklets (A5 pages; print as a booklet, 2 pages per side of A4).
# usage: python3 build.py haigulim | tanta
import html, sys
from weasyprint import HTML
CFG={
 'haigulim':dict(title='שער העיגולים',sub='דרוש אדם קדמון',open='הקדמה',out='shaar-haigulim.pdf',first=True),
 'tanta':dict(title='שער טנת"א',sub='פרק א',open='ונבאר',out='shaar-tanta-perek-1.pdf',first=False),
}
k=sys.argv[1]; c=CFG[k]
t=open(f'{k}/text.txt',encoding='utf8').read()
paras=[p.strip() for p in t.split('\n\n') if p.strip()]
circles=''.join(f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#000" stroke-width="0.6"/>' for r in range(14,96,9))
fig=f'<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="52mm" height="52mm">{circles}<line x1="100" y1="5" x2="100" y2="104" stroke="#000" stroke-width="1.6"/></svg></div>'
def esc(s):
    h=html.escape(s,quote=False)
    h=h.replace('@@S@@','<span class="sm">').replace('@@/S@@','</span>')
    for x in ['(ס"א נאצל)',"(פי' ולא עד בכלל)"]: h=h.replace(x,f'<span class="sm">{x}</span>')
    return h
out=[]
for i,p in enumerate(paras):
    if p=='@@FIG@@': out.append(fig); continue
    if p.startswith('@@C@@'):
        out.append('<div class="cen">'+'<br>'.join(esc(l.replace('@@C@@','')) for l in p.split('\n'))+'</div>'); continue
    h=esc(p)
    if i==0 and h.startswith(c['open']): h=f'<span class="open">{c["open"]}</span>'+h[len(c['open']):]
    out.append(f'<p class="{"first" if i==0 else ""}">{h}</p>')
head=('<h1>אוצרות חיים</h1><div class="sub">לרבינו חיים ויטאל זלה"ה, מפי רבו האר"י ז"ל</div><div class="rule"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 2" width="30mm" height="0.6mm"><line x1="0" y1="1" x2="100" y2="1" stroke="#000" stroke-width="1"/></svg></div>' if c['first'] else '')
doc=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:K;src:url(fonts/KeterYG-Medium.ttf)}}
@page{{size:A5;margin:16mm 15mm 18mm 15mm;@bottom-center{{content:counter(page);font-family:K;font-size:10pt}}
 @top-center{{content:"אוצרות חיים – {c['title'].replace(chr(34),chr(92)+chr(34))}";font-family:K;font-size:9.5pt}}}}
@page:first{{@top-center{{content:none}}}}
body{{font-family:K;font-size:13.5pt;line-height:1.5;text-align:justify;direction:rtl}}
h1{{font-size:30pt;text-align:center;margin:2mm 0 1mm;font-weight:normal}}
.sub{{text-align:center;font-size:10.5pt;margin:0 0 5mm}}
.rule{{text-align:center;margin:0 0 5mm;line-height:1}}
h2{{font-size:21pt;text-align:center;margin:0;font-weight:normal}}
.sub2{{text-align:center;font-size:14pt;margin:1mm 0 7mm}}
p{{margin:0 0 2.2mm;text-indent:1.2em;orphans:2;widows:2}}
p.first{{text-indent:0}}
.open{{font-size:17pt}}
.sm{{font-size:10.5pt}}
.cen{{text-align:center;margin:1.5mm 0 3mm;line-height:1.45}}
.fig{{text-align:center;margin:3mm 0}}
</style></head><body>
{head}<h2>{c['title']}</h2><div class="sub2">{c['sub']}</div>
{''.join(out)}
<div class="rule" style="margin-top:7mm"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 2" width="30mm" height="0.6mm"><line x1="0" y1="1" x2="100" y2="1" stroke="#000" stroke-width="1"/></svg></div>
</body></html>'''
d=HTML(string=doc,base_url='.').render(); d.write_pdf(c['out']); print(c['out'],'pages',len(d.pages))
