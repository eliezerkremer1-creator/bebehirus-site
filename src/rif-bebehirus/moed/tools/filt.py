import re,sys
name=sys.argv[1]
L=open(name+'_report.txt').read().split('## RIF DIFF (non-routine)')[1].split('## FLAGGED')[0].split('\n')
names=[];other=[]
for l in L:
    m=re.match(r'\[(.*?) => (.*?)\] (.*)',l)
    if not m: continue
    a,c,rest=m.groups()
    a2=re.sub(r'\bדף\b','',a).strip(); a2=re.sub(r"^(מתני'|גמ') ?",'',a2)
    if a2==c or a2.replace("וכו'",'')==c.replace("'וכו",'') or (a2=="" and re.fullmatch(r"[א-ת\"' ]{0,16}",c)): continue
    if re.search(r'[א-ת] [א-ת]{1,2} [א-ת]{1,2}',c): continue
    if a in('סליקו להו','סליקא להו','סלקא להו','הדרן עלך'): continue
    if re.search(r'(סנהדרין|כתובות|שבת|ברכות|מו"ק|ביצה|יומא|סוכה|תענית|מגילה|חולין|ב"ב|ב"מ|ב"ק|ע"ז|נדה|גיטין|קידושין|יבמות|נדרים|עירובין|פסחים|ר"ה|חגיגה|מנחות|זבחים|בכורות|ערכין|שבועות|מכות|הוריות)',a+c) and len(a+c)<30: continue
    if '"' in a2 or "'" in a2:
        names.append((a2,c,rest[:150]))
    else: other.append(l[:230])
print('OTHER',len(other))
for l in other: print(l)
import collections
cnt=collections.Counter((a,c) for a,c,_ in names)
print('ABBR',len(names))
amb=[(a,c,r) for a,c,r in names if re.search(r'^(ו|ד|ל|כ|ב|ש|א|וא|דא)?(ר"[אילחהנפזבדטכמ]|אר"[א-ת]|א"ר|ר\')$',a) and not (a.endswith("ר'") and c.endswith('רבי'))]
for a,c,r in amb: print(f'  [{a} => {c}] {r}')
print('other abbr pairs:',[(a,c,n) for (a,c),n in cnt.items() if not re.search(r'ר"|א"ר|ר\'',a)])
