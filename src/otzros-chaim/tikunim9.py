import html,json
from weasyprint import HTML
from fix9 import W
V=[('חלק א','haigulim tanta akudim'),('חלק ב','nekudim brudim atik'),('חלק ד','rapach anach leida'),('חלק ה','muchin tzelem iburim'),('חלק ז','yaakov rachel')]
N=dict(akudim='עקודים',nekudim='נקודים',brudim='ברודים',atik='עתיק',rapach='רפ"ח ניצוצין',anach='אנ"ך',muchin='המוחין',iburim='העיבורים',rachel='רחל ולאה')
L=[(k,a,b,w) for k,a,b,w in W]+[(k,a,b,'התאמת המספר לשם') for k,a,b in json.load(open('fix9-num.json',encoding='utf8'))]
h=''
for v,s in V:
    r=[x for x in L if x[0].rstrip('*') in s.split()]
    h+=f'<h2>{v}</h2><table><tr><th>היה</th><th>תוקן</th><th>מקום וטעם</th></tr>'+''.join(f'<tr><td>{html.escape(a)}</td><td><b>{html.escape(b)}</b></td><td class=w>שער {html.escape(N[k.rstrip("*")])}{", איפה שלימה" if k.endswith("*") else ""}: {html.escape(w)}</td></tr>' for k,a,b,w in r)+'</table>'
css='''@font-face{font-family:K;src:url(fonts/KeterYG-Medium.ttf)}@font-face{font-family:K;font-weight:bold;src:url(fonts/KeterYG-Heavy.ttf)}@page{size:A4;margin:15mm}body{direction:rtl;font-family:K;font-size:11.5pt}h1{text-align:center;font-size:18pt;margin:0 0 3mm}h2{font-size:14pt;margin:5mm 0 2mm;break-after:avoid}table{width:100%;border-collapse:collapse}td,th{border:.4pt solid #777;padding:1mm 2mm;text-align:right;width:33%}tr{break-inside:avoid}.w{font-size:10pt}'''
HTML(string=f'<html lang=he dir=rtl><style>{css}</style><body><h1>אוצרות חיים – תיקוני הבדיקה הכללית</h1>{h}</body></html>',base_url='.').write_pdf('tikunim9.pdf'); print(len(L))
