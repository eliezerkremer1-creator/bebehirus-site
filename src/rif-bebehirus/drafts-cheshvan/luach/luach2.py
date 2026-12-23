import re, json, html
from pyluach import dates
R='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rifall/'
order=['ברכות','שבת','עירובין','פסחים','ראש השנה','יומא','סוכה','ביצה','תענית','מגילה','מועד קטן','יבמות','כתובות','נדרים','גיטין','קידושין','בבא קמא','בבא מציעא','בבא בתרא','סנהדרין','שבועות','מכות','עבודה זרה','חולין']
def clean(s):
    s=re.sub(r'<i [^>]*></i>|<sup[^>]*>.*?</sup>','',s)
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'\((?:דף|שם)[^)]*\)','',s)
    s=re.sub(r'\([^)]*[׳״:][^)]*\)','',s)   # pasuk refs like (נחמיה ד׳:ט״ו)
    return s
segs=[]  # (masechta, startdaf, enddaf, words list)
for m in order:
    t=open(R+'ריף '+m+'.txt').read()
    parts=re.split(r'<h2>דף (.+?)</h2>',t)
    cur=None
    for i in range(1,len(parts),2):
        daf=parts[i].strip()
        for k,ln in enumerate(parts[i+1].split('\n')):
            w=clean(ln).split()
            if not w: continue
            if cur is None: cur=[m,daf,daf,[]]
            cur[2]=daf; cur[3]+=w
            if ln.rstrip().endswith(':') or ln.rstrip().endswith('</b>') and 'הדרן' in ln:
                segs.append(cur); cur=None
    if cur: segs.append(cur); cur=None
total=sum(len(s[3]) for s in segs); N=385
days=[];k=0;cum=0
for d in range(N):
    target=total*(d+1)/N; first=k
    while k<len(segs) and (cum+len(segs[k][3])/2<=target or k==first):
        cum+=len(segs[k][3]); k+=1
    if d==N-1: k=len(segs)
    days.append(segs[first:k])
def q(ws,head=True):
    ws=[w for w in ws if w not in ("גמ'","מתני'")]
    x=' '.join(ws[:4] if head else ws[-4:])
    return x.rstrip(':')
start=dates.GregorianDate(2026,10,31)
rows=[]
for i,dd in enumerate(days):
    g=start+i; h=g.to_heb()
    dow=['שני','שלישי','רביעי','חמישי','שישי','שבת','ראשון'][g.to_pydate().weekday()]
    a,b=dd[0],dd[-1]
    fr=f"{a[0]} {a[1]} ״{q(a[3])}״"
    to=(f"{b[0]} " if b[0]!=a[0] else "")+f"{b[2]} ״{q(b[3],False)}״"
    rows.append((i+1,dow,' '.join(h.hebrew_date_string().split()[:-1]),fr,to,sum(len(s[3]) for s in dd)))
json.dump(rows,open('rows2.json','w'),ensure_ascii=False)
for r in rows[:5]+rows[-2:]: print(r)
print(min(r[5] for r in rows),max(r[5] for r in rows))
