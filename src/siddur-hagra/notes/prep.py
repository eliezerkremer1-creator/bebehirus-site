import json,re,unicodedata,collections
def cl(s): return re.sub(r'\s+',' ',re.sub(r'[^\u05d0-\u05ea ]','',unicodedata.normalize('NFD',s.replace('\u05be',' ')))).strip()
G=dict(zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
def gem(s): return sum(G.get(c,0) for c in s)
# מעשה רב
MR={}; cur=None
for l in open('/home/claude/src/maaseh_rav.txt'):
    m=re.match(r'<h2>סימן (.*?)</h2>',l)
    if m: cur=gem(m[1]); MR[cur]=''
    elif cur: MR[cur]+=re.sub('<[^>]+>','',l).strip()+' '
SEC={i:json.load(open(f'sec{i}.json')) for i in range(1,12)}
TX={i:[cl(' / '.join(e[1]) if isinstance(e[1],list) else e[1]) for e in SEC[i]] for i in SEC}
# calibration
CAL=collections.defaultdict(list)
for P in 'ABCD':
    for l in open(f'ae/part_{P}.md'):
        m=re.match(r'\s*sec(\d+):(\d+)[^|]*\|[^|]*\|\s*OURS:\s*(.*?)\s*\|\s*AE:\s*(.*?)\s*\|',l)
        if not m: continue
        s,i=int(m[1]),int(m[2])
        for k in (cl(m[4]),cl(m[3])):
            k=k[:40]
            if len(k)<12: continue
            hit=[j for j,t in enumerate(TX[s]) if k in t]
            if len(hit)==1: CAL[s].append((i,hit[0])); break
            if hit:
                j=min(hit,key=lambda j:abs(j-i)); 
                if abs(j-i)<60: CAL[s].append((i,j)); break
def mapi(s,i):
    c=CAL.get(s)
    if not c: return None
    a,b=min(c,key=lambda x:abs(x[0]-i)); return i+(b-a), abs(a-i)
N=[]; nid=0
for P in 'ABCD':
    page=''
    for l in open(f'ae/part_{P}.md'):
        if l.startswith('## '): page=l[3:].strip()
        if not l.startswith('NOTE'): continue
        p=[x.strip() for x in l.split('|')]
        if len(p)<4: continue
        txt='|'.join(p[3:])
        if 'footnote' in p[2].lower() or re.match(r'\(?(AE )?footnote',txt,re.I): continue
        nid+=1
        m=re.search(r'(before|after|at|inside)\s+sec(\d+):(\d+)',p[2])
        d=dict(id=nid,part=P,pg=p[1],anchor=p[2],head=page,txt=txt)
        if m:
            r=mapi(int(m[2]),int(m[3]))
            if r: d.update(pos=m[1],sec=int(m[2]),idx=r[0],conf=r[1],old=int(m[3]))
        # מעשה רב
        cites=[]
        for mm in re.finditer(r'מע"ר ((?:[א-ת]+"?[א-ת]*(?: ו)?)+)',txt):
            for w in re.findall(r'[א-ת]+"?[א-ת]*',mm[1]):
                g=gem(w.lstrip('ו') if gem(w) not in MR or w.startswith('ו') and gem(w[1:]) in MR and len(w)>2 else w)
                if g in MR: cites.append(g)
        d['mr']=cites
        body=cl(re.sub(r'\([^)]*\)','',txt)).split()
        best=None
        for g in cites:
            mw=set(cl(MR[g]).split())
            ov=sum(w in mw for w in body)/max(1,len(body))
            if not best or ov>best[1]: best=(g,ov)
        if best: d['mrbest']=best
        N.append(d)
json.dump(N,open('notes/raw.json','w'),ensure_ascii=False,indent=0)
print(len(N),sum(len(d['txt']) for d in N))
print('anchored',sum('idx' in d for d in N),'conf<=3',sum(d.get('conf',99)<=3 for d in N))
print('mr cited',sum(bool(d['mr']) for d in N),'quote>=.7',sum(d.get('mrbest',(0,0))[1]>=.7 for d in N),'>=.5',sum(d.get('mrbest',(0,0))[1]>=.5 for d in N))
json.dump(MR,open('notes/mr.json','w'),ensure_ascii=False)
