import json,re
L=json.load(open('chk/split.json',encoding='utf8'))
F=set('בחינות ספירות אותיות נקודות פעמים גבורות מדרגות מדריגות ראשונות תחתונות עליונות אחרונות הויו"ת מלכיות מדות הארות אזנים רגלים סיבות'.split())
M=set('אורות ניצוצות ניצוצין מילויים מוחין כלים פרקים פרקין פרצופים מלכים חסדים שלישים מקיפים טעמים מקומות'.split())
m2f={'שני':'שתי','שלשה':'שלש','ארבעה':'ארבע','חמשה':'חמש','ששה':'שש','שבעה':'שבע','תשעה':'תשע','עשרה':'עשר'}; f2m={v:k for k,v in m2f.items()}
out=[];show=[]
for k,a,b,p,q in L:
    if '"' not in a and "'" not in a: continue
    w=b.split(); n=q.split()[0].strip('.,:;') if q.split() else ''
    if not w or not n: continue
    x=re.match(r'^([והבלמשדכ]{0,3}?)('+'|'.join(list(m2f)+list(f2m))+')$',w[-1])
    if not x: continue
    if len(w)>1 and re.search('(עשרים|שלשים|ארבעים|חמשים|ששים|אחת|שתים|שלש|ארבע|חמש|שש|שבע|שמונה|תשע|שנים|אחד|שלשה|ארבעה|חמשה|ששה|שבעה|תשעה)$',w[-2]): continue
    pv=p.split()[-1] if p.split() else ''
    if re.search('(אחת|שתים|שלש|ארבע|חמש|שש|שבע|תשע|שנים|אחד|שלשה|ארבעה|חמשה|ששה|שבעה|תשעה)$',pv) and x[2] in('עשר','עשרה'): continue
    if x[2] in m2f and n in F: nw=m2f[x[2]]
    elif x[2] in f2m and n in M: nw=f2m[x[2]]
    else: continue
    ctx=p.split()[-3:]; aft=q.split()[:2]
    A=ctx+w+aft; B=ctx+w[:-1]+[x[1]+nw]+aft
    out.append((k.replace('/eifa','*'),' '.join(A),' '.join(B))); show.append(f"{k}|{a}| {' '.join(A)} → {x[1]+nw}")
u=[];s=set()
for o in out:
    if o not in s: s.add(o); u.append(o)
json.dump(u,open('fix9-num.json','w'),ensure_ascii=False,indent=0); print('\n'.join(show)); print(len(u))
