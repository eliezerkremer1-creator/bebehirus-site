import re
from pyluach import dates, hebrewcal
R='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rifall/'
order=['ברכות','שבת','עירובין','פסחים','ראש השנה','יומא','סוכה','ביצה','תענית','מגילה','מועד קטן','יבמות','כתובות','נדרים','גיטין','קידושין','בבא קמא','בבא מציעא','בבא בתרא','סנהדרין','שבועות','מכות','עבודה זרה','חולין']
units=[]
for m in order:
    t=open(R+'ריף '+m+'.txt').read()
    parts=re.split(r'<h2>דף (.+?)</h2>',t)
    for i in range(1,len(parts),2):
        units.append((m,parts[i].strip(),len(re.sub(r'<[^>]+>','',parts[i+1]).split())))
start=dates.GregorianDate(2026,10,31)
N=385
total=sum(u[2] for u in units)
days=[];cum=0;k=0
for d in range(N):
    target=total*(d+1)/N
    first=k
    while k<len(units) and (cum+units[k][2]/2<=target or k==first):
        cum+=units[k][2]; k+=1
    if d==N-1:
        while k<len(units): cum+=units[k][2]; k+=1
    days.append(units[first:k])
assert sum(len(x) for x in days)==len(units)
DOW=['ראשון','שני','שלישי','רביעי','חמישי','שישי','שבת']
rows=[]
for i,dd in enumerate(days):
    g=start+i; h=g.to_heb()
    a,b=dd[0],dd[-1]
    if a[0]==b[0]:
        rng=f"{a[0]} {a[1]}" + ("" if a==b else f" – {b[1]}")
    else:
        rng=f"{a[0]} {a[1]} – {b[0]} {b[1]}"
    dow=DOW[g.weekday()%7] if False else ['שני','שלישי','רביעי','חמישי','שישי','שבת','ראשון'][g.to_pydate().weekday()]
    rows.append((i+1,dow,h.hebrew_date_string(),g.to_pydate().strftime('%d/%m/%Y'),rng,sum(u[2] for u in dd)))
import json; json.dump(rows,open('rows.json','w'),ensure_ascii=False)
for r in rows[:8]+rows[-3:]: print(r)
print(len(units),total, min(r[5] for r in rows), max(r[5] for r in rows))
