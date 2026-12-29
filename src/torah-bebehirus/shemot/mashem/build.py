import re,sys
FD='/home/claude/vy/package/files/frank-ruhl-libre-%s-%s-normal.woff2'
FA='/home/claude/tov/dl/x_fontsource-assistant-5.3.1.tgz/package/files/assistant-%s-%s-normal.woff2'
FS='/home/claude/tov/dl/x_fontsource-suez-one-5.3.1.tgz/package/files/suez-one-hebrew-400-normal.woff2'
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
h2{font-family:SZ;font-weight:400;font-size:17pt;text-align:center;color:#111;margin:0 0 2mm}
h2 span{font-family:AS;font-weight:700;font-size:10pt;color:#9a7b2f;display:block;margin-bottom:.5mm}
h3{font-family:AS;font-weight:700;font-size:FHpt;color:#1f2a44;margin:2mm 0 .6mm}
p{font-size:FZpt;line-height:1.45;text-align:justify;margin:0 0 1.2mm}
.q{margin:.8mm 6mm 1.2mm;padding:.4mm 3.5mm;border-right:1.5pt solid #9a7b2f;font-size:FZpt;line-height:1.43;color:#222;text-align:justify}
.sep{border:0;border-top:.6pt solid #9a7b2f;margin:3mm 25mm 3mm}
.cols{display:grid;grid-template-columns:1fr 1fr;column-gap:8mm;align-items:start}
.flow{column-count:2;column-gap:8mm;column-fill:balance}.flow h2{break-after:avoid;margin-top:0 !important;padding-top:3mm}.flow .def{break-after:avoid;break-before:avoid}
.ft{position:absolute;bottom:10.5mm;left:0;right:0;text-align:center;font-family:AS;font-size:9pt;color:#1f2a44}
'''
for k,v in {'FRH4':FD%('hebrew','400'),'FRL4':FD%('latin','400'),'FRH7':FD%('hebrew','700'),'FRL7':FD%('latin','700'),'ASH4':FA%('hebrew','400'),'ASL4':FA%('latin','400'),'ASH7':FA%('hebrew','700'),'ASL7':FA%('latin','700'),'SUEZ':FS}.items(): css=css+'.def{font-family:AS;font-size:calc(var(--f)*.85pt);color:#333;margin:.5mm 0 1mm}'
css=css.replace(k,v)
exec(open('content.py',encoding='utf8').read())
ft='<div class="ft">%s</div>'
F='התירוצים – בדף התירוצים'
S='<hr class="sep">'
EM='לקבלת הגיליון בכל שבוע בדוא״ל: <span dir="ltr">bebehirus@gmail.com</span>'
C=lambda r,l:'<div class="cols"><div>%s</div><div>%s</div></div>'%(r,l)
pages=[('q',top('',True)+P+C(S1,S2)),('q',top('')+'<div class="flow">'+S3+S4+S5+'</div>'+ft%EM)]
body=''
FS=[float(sys.argv[1]),float(sys.argv[2])]
for i,(k,h) in enumerate(pages):
    f=FS[i]
    body+='<div class="pg" style="--f:%s">'%f+h.replace('FZ',str(f))+'</div>'
css=css.replace('line-height:1.45','line-height:1.47').replace('line-height:1.43','line-height:1.55');css=css.replace('font-size:FZpt','font-size:calc(var(--f)*1pt)').replace('FHpt','10.6pt')
html=f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'
open('m.html','w',encoding='utf8').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sp/shemot/mashem/m.html');pg.wait_for_timeout(900)
    print(pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const k=[...p.children].filter(e=>!e.classList.contains('ft')&&!e.classList.contains('fr'));const l=k[k.length-1];return [Math.round(l.getBoundingClientRect().bottom-p.getBoundingClientRect().top),p.clientHeight]})"))
    pg.pdf(path='מה ה אלקינו שואל מעמנו - שמות.pdf',prefer_css_page_size=True,print_background=True)
    for i in range(2): pg.locator('.pg').nth(i).screenshot(path=f'p{i+1}.png')
    b.close()
