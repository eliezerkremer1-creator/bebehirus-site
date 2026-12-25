# משווה את תחתית שני הטורים בהקדמה הארוכה: מוסיף שורות רווח לפני כותרות ופסקאות בטור הקצר -> hakdama/space.json
import json,subprocess,os,re,collections,warnings
warnings.simplefilter('ignore')
heads=set()
SPF='hakdama/space.json'; sp={}
def build():
    json.dump(sp,open(SPF,'w')); subprocess.run(['python3','build.py'],env={**os.environ,'PART':'K'},check=True,stdout=subprocess.DEVNULL)
    o=subprocess.run(['python3','-W','ignore','colchk.py','kerech-plain.pdf'],capture_output=True,text=True).stdout
    return {int(m[0]):float(m[1]) for m in re.findall(r'^(\d+) \((-?[\d.]+),',o,re.M)}, json.load(open('/tmp/anch.json'))
import kerech
P,_=kerech.headings([p for p in open('hakdama/open.txt',encoding='utf8').read().split('\n\n') if p.strip()])
H={str(i) for i,p in enumerate(P) if p.startswith('@@T@@')}; AFT={str(int(i)+1) for i in H}
for it in range(40):
    d,an=build(); pages={p+1 for _,p,_,_ in an}; first=min(pages)
    bad=[p for p in sorted(pages) if abs(d.get(p,0))>1]
    print(it,bad,sp,flush=True)
    if not bad: break
    p=bad[0]; k=round(abs(d[p])/16.8) or 1; left=d[p]>0; mid=148/25.4*96/2
    c=[(y,a) for a,pn,x,y in an if pn+1==p and (x<mid)==left]
    top=80 if p!=first else 175
    c=[a[2:] for y,a in sorted(c) if y>top and a[2:] not in AFT]
    if any(a in H for a in c): c=[a for a in c if a in H] if k<=2*sum(a in H for a in c) else c
    if not c: print('no place on',p,left,d[p]); break
    for j in range(k):
        a=min(c,key=lambda a:sp.get(a,0)); sp[a]=sp.get(a,0)+1
