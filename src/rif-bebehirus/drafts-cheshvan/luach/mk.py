import json, html, sys
sys.path.insert(0,'/home/claude/rif')
from weasyprint import HTML
rows=json.load(open('rows2.json'))
FR=open('/home/claude/rif/covers.py',encoding='utf-8').read()
ns={}; exec(FR.split('CSS = """')[0], ns)
ORN=ns['ORN']; FRAME=ns['FRAME']
# luach
tr=''.join(f"<tr class='{'sh' if r[1]=='שבת' else ''}'><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td class='l'>{html.escape(r[3])}</td><td class='l'>{html.escape(r[4])}</td></tr>" for r in rows)
css="""@page{size:A4;margin:16mm 15mm 16mm 15mm;@bottom-center{content:counter(page);font:9pt 'Frank Ruhl Libre'}}
html{direction:rtl}body{font-family:'Frank Ruhl Libre';color:#1a2a4a}
h1{text-align:center;font-size:24pt;margin:0}h2{text-align:center;font-size:13pt;font-weight:400;margin:2mm 0 4mm}
.orn{display:block;width:60mm;height:7mm;margin:2mm auto}
.cols{}
table{width:100%;border-collapse:collapse;font-size:10.5pt}th{background:#1a2a4a;color:#fff;padding:1mm}
td{white-space:nowrap;border-bottom:.4pt solid #ccc;padding:.6mm 1mm;text-align:center}td.l{text-align:right}td.g{direction:ltr;font-size:8.5pt;color:#555}
tr.sh td{background:#f3ead6}"""
head="<tr><th>יום</th><th></th><th>תאריך</th><th>מתחילים</th><th>עד</th></tr>"
doc=f"""<html dir='rtl'><head><meta charset='utf-8'><style>{css}</style></head><body>
<h1>לוח לימוד רי״ף בבהירות</h1><h2>כל הרי״ף על סדר הש״ס בשנה אחת · מכ׳ חשון תשפ״ז עד י״ט חשון תשפ״ח</h2>{ORN}
<div class='cols'><table><thead>{head}</thead><tbody>{tr}</tbody></table></div></body></html>"""
HTML(string=doc).write_pdf('luach_rif.pdf')
# dedication
ded=f"""<html dir='rtl'><head><meta charset='utf-8'><style>
@page{{size:A4;margin:20mm}}html{{direction:rtl}}body{{margin:0;font-family:'Frank Ruhl Libre';color:#1a2a4a}}
.pg{{position:relative;width:170mm;height:257mm}}.frame{{position:absolute;inset:0;width:170mm;height:257mm}}
.in{{position:absolute;left:14mm;width:142mm;top:52mm;text-align:center}}.orn{{display:block;width:70mm;height:8mm;margin:7mm auto}}
.a{{font-size:22pt;font-weight:700}}.n{{font-size:19pt;font-weight:700;line-height:2.1}}.y{{font-size:17pt;font-weight:700;margin-top:4mm;color:#9a7b2f}}
</style></head><body><div class='pg'>{FRAME}<div style='position:absolute;top:20mm;left:0;width:170mm;text-align:center'><div style='font-size:15pt;font-weight:700;color:#9a7b2f;letter-spacing:1pt'>מהדורה מיוחדת</div><div style='font-size:19pt;font-weight:700;margin-top:2mm'>לכבוד מורנו הרב שליט״א</div></div><div class='in'>
<div class='a'>לעילוי נשמת הקדושים</div>{ORN}
<div class='n'>רחל עלקא בת ר׳ יצחק שלמה<br>נתנאל יום טוב בן אליעזר מרדכי ורחל<br>רפאל בן אליעזר מרדכי ורחל<br>אפרים יעקב בן אליעזר מרדכי ורחל</div>
{ORN}<div class='y'>ה׳ יקום דמם</div><div class='a' style='margin-top:6mm'>ת.נ.צ.ב.ה.</div></div><div style='position:absolute;bottom:16mm;left:0;width:170mm;text-align:center;font-size:10.5pt'>להערות ותיקונים: <span style='direction:ltr;unicode-bidi:embed;font-weight:700'>eliezerkremer1@gmail.com</span></div></div></body></html>"""
HTML(string=ded).write_pdf('dedication.pdf')
print('ok')
