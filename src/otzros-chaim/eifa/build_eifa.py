import html,re
from weasyprint import HTML
t=open('eifa/eifa-shleima.txt',encoding='utf8').read().split('\n')
out=[]
for l in t[2:]:
    l=l.strip()
    if not l: continue
    if l.startswith('==='): out.append('<h3>'+html.escape(l.strip('= '))+'</h3>'); continue
    h=html.escape(l).replace('[?]','<span class="q">[?]</span>')
    h=re.sub(r'^([א-ת]{1,2}\)) (ד&quot;ה)',r'<b>\1 \2</b>',h)
    out.append('<p>'+h+'</p>')
doc=f'''<html lang="he" dir="rtl"><meta charset="utf-8"><style>
@font-face{{font-family:K;src:url(fonts/KeterYG-Medium.ttf)}}@font-face{{font-family:K;font-weight:bold;src:url(fonts/KeterYG-Heavy.ttf)}}
@page{{size:A5;margin:15mm 14mm 16mm;@bottom-center{{content:counter(page);font-family:K;font-size:9pt}}}}
body{{font-family:K;font-size:12pt;line-height:1.45;text-align:justify}}
h1{{text-align:center;font-size:24pt;font-weight:normal;margin:0}} .s{{text-align:center;font-size:10.5pt;margin:1mm 0 4mm}}
h3{{font-size:11pt;text-align:center;margin:5mm 0 2mm;border-top:0.5pt solid #000;padding-top:2mm}}
p{{margin:0 0 2.5mm}} .q{{font-size:9pt}}
</style><body><h1>איפה שלימה</h1><div class="s">על אוצרות חיים, שער העיגולים ושער טנת"א · הקלדה מדפוס ירושלים, כלשונו ובראשי התיבות שלו<br>טיוטה: [?] מסמן תיבה שקריאתה מסופקת</div>{''.join(out)}</body></html>'''
d=HTML(string=doc,base_url='.').render(); d.write_pdf('eifa/eifa-shleima.pdf'); print(len(d.pages))
