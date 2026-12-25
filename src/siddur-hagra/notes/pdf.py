import json,html,re
from weasyprint import HTML
A=json.load(open('ae_notes.json')); F={f['id']:f for f in json.load(open('notes/final.json'))}
NM={1:'השכמת הבוקר וברכות השחר',2:'ציצית, תפילין, ברכות התורה וקרבנות',3:'פסוקי דזמרה',4:'קריאת שמע ושמונה עשרה',5:'תחנון, קריאת התורה וסוף התפילה',6:'מנחה וערבית',7:'ברכות הנהנין וברכת המזון',8:'שבת',9:'ראש חודש, הלל ומועדים',10:'ראש השנה ויום הכפורים',11:'קריאת שמע על המטה'}
SEC={i:json.load(open(f'sec{i}.json')) for i in range(1,12)}
T={a['txt']:a for a in A}
body=''
for s in range(1,12):
    D=SEC[s]; head=''; items=[]; last=None
    for e in D:
        if e[0] in('title','h') and isinstance(e[1],str): head=e[1]
        if e[0]=='note' and e[1] in T:
            a=T[e[1]]; own=F[a['id']]['kind'].startswith('own')
            if head!=last: items.append(f'<h3>{html.escape(head)}</h3>'); last=head
            items.append(f'<p>{"<b>°</b> " if own else ""}{html.escape(e[1])}</p>')
    if items: body+=f'<h2>{NM[s]}</h2>'+''.join(items)
n=len(A); own=sum(1 for a in A if F[a["id"]]["kind"].startswith("own"))
css='''@page{size:A4;margin:14mm 13mm}@font-face{font-family:K;src:url(file:///home/claude/siddur/fonts/KeterYG-Medium.ttf)}@font-face{font-family:K;font-weight:bold;src:url(file:///home/claude/siddur/fonts/KeterYG-Bold.ttf)}
body{font-family:K,'David CLM',serif;direction:rtl;font-size:10.5pt;line-height:1.38}.c{column-count:2;column-gap:9mm}
h1{font-size:17pt;text-align:center;margin:0 0 2mm}h2{font-size:12.5pt;border-bottom:.6pt solid #000;margin:4mm 0 1.5mm;break-after:avoid}h3{font-size:9.5pt;color:#444;margin:2mm 0 .5mm;break-after:avoid}
p{margin:0 0 1.3mm;text-align:justify}.i{font-size:9.5pt;text-align:center;margin-bottom:3mm}'''
h=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><h1>הוראות והנהגות הגר"א שנוספו לסידור</h1><div class="i">על סדר ההוראות שבסידור אזור אליהו · {n} הוראות · ההוראות שממעשה רב הובאו בלשון מעשה רב · {own} ההוראות המסומנות <b>°</b> נוסחו מחדש לפי המקור המצוין בהן, וצריכות בדיקה מול המקור</div><div class="c">{body}</div></body></html>'
HTML(string=h).write_pdf('/mnt/user-data/outputs/Siddur HaGra - horaos added from Azor Eliyahu.pdf')
import subprocess; print(n,own,subprocess.run(['pdfinfo','/mnt/user-data/outputs/Siddur HaGra - horaos added from Azor Eliyahu.pdf'],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0])
