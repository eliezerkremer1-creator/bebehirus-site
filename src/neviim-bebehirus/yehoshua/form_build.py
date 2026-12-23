import re
src=open('/home/claude/sp/vayishlach/print/print2.py',encoding='utf8').read()
ns={}
for l in src.split('\n'):
    if re.match(r'^(FD|FA|FS)=',l): exec(l,ns)
FD,FA,FS=ns['FD'],ns['FA'],ns['FS']
css='''
@font-face{font-family:FR;font-weight:400;src:url(file://FRH4),url(file://FRL4)}
@font-face{font-family:FR;font-weight:700;src:url(file://FRH7),url(file://FRL7)}
@font-face{font-family:AS;font-weight:400;src:url(file://ASH4),url(file://ASL4)}
@font-face{font-family:AS;font-weight:700;src:url(file://ASH7),url(file://ASL7)}
@font-face{font-family:SZ;src:url(file://SUEZ)}
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;direction:rtl;font-family:FR,serif;color:#111}
.pg{width:210mm;height:297mm;padding:14mm 17mm 12mm;page-break-after:always;position:relative;overflow:hidden}
.fr{position:absolute;inset:8mm;border:1.2pt solid #9a7b2f;outline:.5pt solid #9a7b2f;outline-offset:-2mm}
.top{font-family:AS;font-size:9pt;color:#1f2a44;display:flex;justify-content:space-between;border-bottom:.6pt solid #9a7b2f;padding-bottom:1.2mm}
h1{font-family:SZ;font-weight:400;color:#1f2a44;font-size:20pt;text-align:center;margin:3mm 0 0}
.sub{font-family:AS;text-align:center;color:#9a7b2f;font-size:11pt;margin-bottom:2.5mm}
.who{font-family:AS;font-size:10.5pt;display:flex;gap:8mm;margin:0 1mm 2.5mm}
.who span{flex:1;border-bottom:.6pt solid #555;padding-bottom:.5mm}
.who span.s{flex:0 0 38mm}
.how{font-family:AS;font-size:9.3pt;color:#333;margin:0 1mm 2mm;line-height:1.4}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th{font-family:AS;font-weight:700;font-size:10pt;color:#fff;background:#1f2a44;padding:1.2mm 1mm;border:.6pt solid #1f2a44}
td{border:.5pt solid #8a8a8a;height:9.4mm}
col.a{width:14mm} col.b{width:14mm} col.c{width:16mm}
.ft{position:absolute;bottom:10mm;left:0;right:0;text-align:center;font-family:AS;font-size:8.5pt;color:#1f2a44}
'''
for k,v in {'FRH4':FD%('hebrew','400'),'FRL4':FD%('latin','400'),'FRH7':FD%('hebrew','700'),'FRL7':FD%('latin','700'),'ASH4':FA%('hebrew','400'),'ASL4':FA%('latin','400'),'ASH7':FA%('hebrew','700'),'ASL7':FA%('latin','700'),'SUEZ':FS}.items(): css=css.replace(k,v)
def page(n,rows,first):
    h='<div class="pg"><div class="fr"></div><div class="top"><span>נביאים בבהירות · ספר יהושע</span><span>דף הערות</span></div>'
    if first:
        h+='<h1>דף הערות</h1><div class="sub">נביאים בבהירות · ספר יהושע</div>'
        h+='<div class="who"><span>שם:</span><span class="s">תאריך:</span><span class="s">דף מס׳:</span></div>'
        h+='<div class="how">בכל שורה: הפרק, הפסוק, ומספר ההערה אם ההערה היא על הערת שוליים (אם היא על גוף הביאור, להשאיר ריק). הערה ארוכה אפשר להמשיך בשורות הבאות.</div>'
    h+='<table><colgroup><col class="a"><col class="b"><col class="c"><col></colgroup><tr><th>פרק</th><th>פסוק</th><th>הערה מס׳</th><th>ההערה</th></tr>'
    h+='<tr><td></td><td></td><td></td><td></td></tr>'*rows
    h+='</table><div class="ft">%s</div></div>'%('המשך מעבר לדף' if first else 'נא לצלם את שני צדי הדף')
    return h
body=page(1,22,True)+page(2,26,False)

html=f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'
open('f.html','w',encoding='utf8').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sp/yehoshua/form/f.html');pg.wait_for_timeout(900)
    print(pg.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const t=p.querySelector('table');return [Math.round(t.getBoundingClientRect().bottom-p.getBoundingClientRect().top),p.clientHeight]})"))
    pg.pdf(path='דף הערות - יהושע.pdf',prefer_css_page_size=True,print_background=True)
    pg.set_viewport_size({'width':794,'height':1123}); pg.screenshot(path='p1.png',clip={'x':0,'y':0,'width':794,'height':1123})
    b.close()
