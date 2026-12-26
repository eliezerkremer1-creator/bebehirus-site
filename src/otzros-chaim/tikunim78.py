# רשימת התיקונים נגד הדפוס בחלקים ז–ח, לעיון המזמין
import html,re
from weasyprint import HTML
N={'yaakov':'שער יעקב ולאה','rachel':'שער רחל ולאה','hearot':'שער הארות זו"ן','onaah':'שער האונאה'}
R={k:[] for k in N}
for l in open('fix78.tsv',encoding='utf8'):
    f,a,b,k,w=(l.rstrip('\n').split('\t')+['']*5)[:5]
    if k=='דפוס' or k=='קרע': R[f.split('/')[0]].append((a,b,('מקום קרוע בסריקה. ' if k=='קרע' else '')+re.sub('^השלמת מקום קרוע: ','',w),'eifa' in f))
for l in open('fix78-edit.tsv',encoding='utf8'):
    f,a,b,w=l.rstrip('\n').split('\t')
    if 'נשאר מקומה' in a: continue
    R[f.split('-')[0]].append((a.replace(' / ',' '),b.replace(' / ',' '),w,False))
R['yaakov']+= [('ומעלים אותם לא"א לתקנם','ומעלים אותם לאבא ואמא לתקנם','הכוונה לאו"א, לפי הענין',True),('שאם שש קצוות בערך','שהם שש קצוות בערך','לפי הלשון',True)]
R['onaah'].append(('מאלו הה"ה','מאלו הה"ח','לפי הענין',False))
h=''
for k,t in N.items():
    h+=f'<h2>{t}</h2><table><tr><th>בדפוס</th><th>אצלנו</th><th>על פי מה</th></tr>'
    for a,b,w,e in R[k]: h+=f'<tr><td>{html.escape(a)}</td><td><b>{html.escape(b)}</b></td><td class=w>{"(איפה שלימה) " if e else ""}{html.escape(w)}</td></tr>'
    h+='</table>'
css='''@page{size:A4;margin:15mm;@bottom-center{content:counter(page)}}body{direction:rtl;font-family:"Keter YG","Frank Ruhl Libre",serif;font-size:11.5pt}h1{text-align:center;font-size:18pt;margin:0}p{text-align:center}h2{font-size:14pt;margin:6mm 0 2mm;break-after:avoid}table{width:100%;border-collapse:collapse}td,th{border:.4pt solid #777;padding:1.2mm 2mm;text-align:right;width:33%}tr{break-inside:avoid}.w{font-size:10pt}'''
HTML(string=f'<html lang=he dir=rtl><style>{css}</style><body><h1>אוצרות חיים – התיקונים בחלקים ז–ח</h1><p>ע"ח = ספר עץ חיים, במקום המקביל. לשון הדפוס מובאת בראשי התיבות שלו.</p>{h}</body></html>').write_pdf('tikunim78.pdf'); print({k:len(v) for k,v in R.items()})
