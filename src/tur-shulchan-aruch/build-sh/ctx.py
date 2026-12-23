import re,glob,os,collections,pickle,sys
def toks(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[\u0591-\u05c7]','',t)
    return re.findall(r'[א-ת]+',t)
C1=collections.Counter(); C2=collections.Counter()
if os.path.exists('/tmp/al/corp.pkl'): C1,C2=pickle.load(open('/tmp/al/corp.pkl','rb'))
else:
    fs=[f for d in('src','yd/src','eh/src','cm/src') for f in glob.glob(d+'/*.txt')+glob.glob(d+'/rambam/*')]
    seen=set()
    for f in fs:
        b=os.path.basename(f)
        if b=='טור.txt' or (b,os.path.getsize(f)) in seen or os.path.isdir(f): continue
        seen.add((b,os.path.getsize(f)))
        w=toks(open(f,encoding='utf8',errors='ignore').read())
        C1.update(w); C2.update(zip(w,w[1:]))
    C2=collections.Counter({k:v for k,v in C2.items() if v>=2})
    pickle.dump((C1,C2),open('/tmp/al/corp.pkl','wb'))
print(len(C1),len(C2),file=sys.stderr)
conf=[('ה','ח'),('ב','כ'),('נ','ג'),('ד','ר'),('ו','ז'),('ם','ס'),('ת','ח'),('ה','ת'),('ו','ן'),('י','ו'),('כ','נ'),('ט','מ'),('ע','צ'),('ך','ד'),('ך','ר')]
cm=collections.defaultdict(set)
for a,b in conf: cm[a].add(b); cm[b].add(a)
def variants(w):
    for i,ch in enumerate(w):
        for r in cm.get(ch,()):
            yield w[:i]+r+w[i+1:]
files=[l.strip().replace('/home/claude/tur/','') for i in range(1,11) for l in open(f'tmp/src_{i}.txt')]+sorted(glob.glob('yd/data/*.txt'))+sorted(glob.glob('eh/data/*.txt'))+sorted(glob.glob('cm/data/*.txt'))
out=[]
for f in files:
    if not os.path.exists(f): continue
    for n,l in enumerate(open(f,encoding='utf8'),1):
        if l.startswith('#SA'): break
        if not l.startswith('L '): continue
        t=l[2:].split('@@')[0]; w=toks(t)
        for i,x in enumerate(w):
            if len(x)<2: continue
            L_=w[i-1] if i else None; R_=w[i+1] if i+1<len(w) else None
            sw=(C2.get((L_,x),0) if L_ else 0)+(C2.get((x,R_),0) if R_ else 0)
            if sw>0 and C1.get(x,0)>=30: continue
            best=None
            for v in variants(x):
                if C1.get(v,0)<5: continue
                sv=(C2.get((L_,v),0) if L_ else 0)+(C2.get((v,R_),0) if R_ else 0)
                if (sw==0 and sv>=4) or (C1.get(x,0)==0 and C1[v]>=20):
                    if not best or sv>best[1]: best=(v,sv)
            if best: out.append((f,n,x,best[0],sw,best[1],C1.get(x,0),' '.join(w[max(0,i-3):i+4])))
pickle.dump(out,open('/tmp/al/ctxout.pkl','wb'))
print(len(out))
