import re,sys
src=open('/home/claude/sp/vayishlach/print/print2.py',encoding='utf8').read()
ns={}
for l in src.split('\n'):
    if re.match(r'^(FD|FA|FS)=',l): exec(l,ns)
FD,FA,FS=ns['FD'],ns['FA'],ns['FS']
QF=float(sys.argv[1]) if len(sys.argv)>1 else 11.2
AF=float(sys.argv[2]) if len(sys.argv)>2 else 10.4
css='''
@font-face{font-family:FR;font-weight:400;src:url(file://FRH4),url(file://FRL4)}
@font-face{font-family:FR;font-weight:700;src:url(file://FRH7),url(file://FRL7)}
@font-face{font-family:AS;font-weight:400;src:url(file://ASH4),url(file://ASL4)}
@font-face{font-family:AS;font-weight:700;src:url(file://ASH7),url(file://ASL7)}
@font-face{font-family:SZ;src:url(file://SUEZ)}
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;direction:rtl;font-family:FR,serif;color:#111}
.pg{width:210mm;height:297mm;padding:15mm 19mm 14mm;page-break-after:always;position:relative;overflow:hidden}
.fr{position:absolute;inset:8mm;border:1.2pt solid #9a7b2f;outline:.5pt solid #9a7b2f;outline-offset:-2mm}
.top{font-family:AS;font-size:9pt;color:#1f2a44;display:flex;justify-content:space-between;border-bottom:.6pt solid #9a7b2f;padding-bottom:1.2mm}
h1{font-family:SZ;font-weight:400;color:#1f2a44;font-size:23pt;text-align:center;margin:3.5mm 0 0}
.sub{font-family:AS;text-align:center;color:#9a7b2f;font-size:11.5pt;letter-spacing:.5pt;margin-bottom:3mm}
h2{font-family:SZ;font-weight:400;font-size:14.5pt;text-align:center;color:#111;margin:0 0 2mm}
h2 span{font-family:AS;font-weight:700;font-size:10pt;color:#9a7b2f;display:block;margin-bottom:.5mm}
h3{font-family:AS;font-weight:700;font-size:FHpt;color:#1f2a44;margin:2mm 0 .6mm}
p{font-size:FZpt;line-height:1.45;text-align:justify;margin:0 0 1.2mm}
.q{margin:.8mm 6mm 1.2mm;padding:.4mm 3.5mm;border-right:1.5pt solid #9a7b2f;font-size:FZpt;line-height:1.43;color:#222;text-align:justify}
.sep{border:0;border-top:.6pt solid #9a7b2f;margin:3mm 25mm 3mm}
.ft{position:absolute;bottom:10.5mm;left:0;right:0;text-align:center;font-family:AS;font-size:9pt;color:#1f2a44}
'''
for k,v in {'FRH4':FD%('hebrew','400'),'FRL4':FD%('latin','400'),'FRH7':FD%('hebrew','700'),'FRL7':FD%('latin','700'),'ASH4':FA%('hebrew','400'),'ASL4':FA%('latin','400'),'ASH7':FA%('hebrew','700'),'ASL7':FA%('latin','700'),'SUEZ':FS}.items(): css=css.replace(k,v)
exec(open('content.py',encoding='utf8').read())
ft='<div class="ft">%s</div>'
F='התירוצים – בדף התירוצים'
S='<hr class="sep">'
Q4=Q4.replace('קושיא ז · חנוכה','קושיא ה · חנוכה');Q8=Q8.replace('קושיא ח · חנוכה','קושיא ו · חנוכה')
A4=A4.replace('תירוץ לקושיא ז','תירוץ לקושיא ה');A8=A8.replace('תירוץ לקושיא ח','תירוץ לקושיא ו')
EM='לקבלת הגיליון בכל שבוע בדוא״ל: <span dir="ltr">bebehirus@gmail.com</span>'
pages=[('q',top('הקושיות על הפרשה · אגדה',True)+Q1+S+Q5+ft%(F+' · '+EM)),('q',top('הקושיות על הפרשה · הלכה')+Q2+S+Q6+ft%F),
 ('a',top('התירוצים על הפרשה · אגדה')+A1+S+A5),('a',top('התירוצים על הפרשה · הלכה')+A2+S+A6),
 ('q',top('הקושיות על חנוכה')+Q4+S+Q8+ft%F),('a',top('התירוצים על חנוכה')+A4+S+A8+ft%EM)]
body=''
FS=[10.4,10.3,10.6,10.8,12.8,12.7]
for i,(k,h) in enumerate(pages):
    f=FS[i]
    body+='<div class="pg%s" style="--f:%s">'%(' tight' if i==2 else '',f)+h.replace('FZ',str(f))+'</div>'
css+='.pg.tight{padding:13mm 14mm 13mm}.pg.tight .q{margin:.5mm 2.5mm .8mm;line-height:1.38}.pg.tight p{margin-bottom:.8mm;line-height:1.4}.pg.tight h3{margin:1.3mm 0 .4mm}.pg.tight h2{margin-bottom:1.2mm}.pg.tight .sep{margin:2mm 25mm 2mm}'
css=css.replace('font-size:FZpt','font-size:calc(var(--f)*1pt)').replace('FHpt','10.6pt')
html=f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'
open('r.html','w',encoding='utf8').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sp/miketz/rischa/r.html');pg.wait_for_timeout(900)
    print(pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const k=[...p.children].filter(e=>!e.classList.contains('ft')&&!e.classList.contains('fr'));const l=k[k.length-1];return [Math.round(l.getBoundingClientRect().bottom-p.getBoundingClientRect().top),p.clientHeight]})"))
    pg.pdf(path='דפי ריתחא דאורייתא - מקץ.pdf',prefer_css_page_size=True,print_background=True)
    b.close()
