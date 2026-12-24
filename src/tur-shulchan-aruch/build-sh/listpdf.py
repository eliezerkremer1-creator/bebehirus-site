import re,os,difflib,glob,html,sys
sys.argv=['x']; exec(open('/tmp/pv.py').read().split('tot={}')[0])
G='אבגדהוזחטיכלמנסעפצקרשת'
def heb(n):
    out=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: out+=c; n-=v
    out=out.replace('יה','טו').replace('יו','טז')
    return out[:-1]+'״'+out[-1] if len(out)>1 else out+'׳'
rows=[]
def sim(f):
    for l in open(f,encoding='utf8'):
        if l.startswith('#T '): return l[3:].strip()
        if l.startswith('#SIMAN '): return l[7:].strip()
    m=re.search(r'(\d+)',os.path.basename(f)); return heb(int(m.group(1))) if m else f
sets=[('אורח חיים',[l.strip().replace('/home/claude/tur/','') for i in range(1,11) for l in open(f'tmp/src_{i}.txt')]),('יורה דעה',sorted(glob.glob('yd/data/*.txt'))),('אבן העזר',sorted(glob.glob('eh/data/*.txt'))),('חושן משפט',sorted(glob.glob('cm/data/*.txt')))]
for part,files in sets:
    for f in files:
        o='/tmp/pbk/'+f
        if not os.path.exists(o) or not os.path.exists(f): continue
        a=words(o); b=words(f)
        for nm,x,y in (('טור',a[0],b[0]),('שו״ע',a[1],b[1])):
            if x==y: continue
            m=difflib.SequenceMatcher(None,x,y,autojunk=False)
            for t,i1,i2,j1,j2 in m.get_opcodes():
                if t=='equal': continue
                old=' '.join(x[i1:i2]); new=' '.join(y[j1:j2])
                if len(old)>90: old=old[:60]+' … (נמחקה כפילות)'
                ctx=' '.join(y[max(0,j1-3):j1])
                rows.append((part,sim(f),nm,ctx,old or '—',new or '—'))
E=html.escape
parts=[]
for p,_ in sets:
    r=[x for x in rows if x[0]==p]
    if not r: continue
    parts.append(f'<h2>{p} – {len(r)} מקומות</h2><table><tr><th>סימן</th><th></th><th>אחרי המילים</th><th>היה</th><th>תוקן</th></tr>'+''.join(f'<tr><td>{E(s)}</td><td>{nm}</td><td class=c>{E(c)}</td><td>{E(o)}</td><td><b>{E(n)}</b></td></tr>' for _,s,nm,c,o,n in r)+'</table>')
H=f'''<html dir=rtl><meta charset=utf8><style>@page{{size:A4;margin:14mm}}body{{font-family:"Frank Ruhl Libre","David Libre",serif;font-size:10.5pt}}h1{{font-size:17pt;text-align:center}}h2{{font-size:13pt;margin:5mm 0 2mm}}table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:.3pt solid #999;padding:.6mm 1.5mm;text-align:right;vertical-align:top}}.c{{color:#555}}tr{{break-inside:avoid}}p{{font-size:10pt}}</style>
<h1>טור שולחן ערוך בבהירות<br>רשימת שינויי המילים – בדיקת הפיסוק, ראשי התיבות וטעויות הסריקה</h1>
<p>ברשימה: כל מקום שבו השתנתה מילה (לא פיסוק ולא חלוקת שורות) מאז הגיבוי שלפני בדיקת הפיסוק. סך הכול {len(rows)} מקומות. "טור" – לשון הטור; "שו״ע" – תיבת השולחן ערוך והרמ״א.</p>{''.join(parts)}</html>'''
open('/tmp/al/list.html','w',encoding='utf8').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('file:///tmp/al/list.html'); pg.pdf(path='build/רשימת שינויי מילים - בדיקת הפיסוק.pdf',format='A4',print_background=False); b.close()
print(len(rows),[ (p,sum(1 for x in rows if x[0]==p)) for p,_ in sets])
