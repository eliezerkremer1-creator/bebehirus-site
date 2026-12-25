# הוראות והנהגות הגר"א על סדר אזור אליהו, בלשון המקורות (מעשה רב) או בניסוח מחדש עם ציון המקור.
# הרשימה: ae_notes.json (נבנית ב-notes/). כל הערה מעוגנת לפי הטקסט שלידה. הרצה חוזרת אינה מכפילה.
import json,re,unicodedata
def cl(s): return re.sub(r'\s+',' ',re.sub(r'[^\u05d0-\u05ea ]','',unicodedata.normalize('NFD',s.replace('\u05be',' ')))).strip()
def tx(e): return cl(e[1] if isinstance(e[1],str) else ' / '.join(e[1]))
A=json.load(open('ae_notes.json')); bad=0
for s in sorted({a['sec'] for a in A}):
    D=json.load(open(f'sec{s}.json')); have={e[1] for e in D if e[0]=='note' and isinstance(e[1],str)}
    last={}
    for a in [a for a in A if a['sec']==s]:
        if a['txt'] in have: continue
        if a['pos']=='end': D.append(['note',a['txt']]); continue
        k=(a['type'],a['key'],a['occ'],a['pos'])
        if k in last: j=last[k]+1                      # המשך אותו גוש: מיד אחרי ההערה הקודמת
        else:
            c=[n for n,e in enumerate(D) if e[0]==a['type'] and tx(e)[:60]==a['key']]
            if len(c)<=a['occ']: bad+=1; print('לא נמצא עוגן:',a['id'],a['key'][:30]); continue
            j=c[a['occ']]+(1 if a['pos']=='after' else 0)
        D.insert(j,['note',a['txt']]); last[k]=j
        for kk in last:
            if kk!=k and last[kk]>=j: last[kk]+=1
    json.dump(D,open(f'sec{s}.json','w'),ensure_ascii=False)
print('ae_notes: הוכנסו',len(A)-bad)
