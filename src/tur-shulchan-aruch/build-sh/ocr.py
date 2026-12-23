import re,glob,collections,json
files=[l.strip() for i in range(1,11) for l in open(f'tmp/src_{i}.txt') if l.strip()]
files+=sorted(glob.glob('yd/data/*.txt'))+sorted(glob.glob('eh/data/*.txt'))+sorted(glob.glob('cm/data/*.txt'))
def words(s): return re.findall(r'[א-ת]+(?:[״׳"\'][א-ת]+)*',re.sub(r'[\u0591-\u05C7]','',s))
cnt=collections.Counter(); occ=collections.defaultdict(list)
for f in files:
    for n,l in enumerate(open(f).read().split('\n'),1):
        if l.startswith('#SA'): break
        if l.startswith('L '):
            for w in words(l[2:].split(' @@ ')[0]): cnt[w]+=1; occ[w].append((f,n))
# also SA text vocabulary for support
sacnt=collections.Counter()
for f in files:
    t=open(f).read(); i=t.find('#SA')
    if i>=0:
        for w in words(t[i:]): sacnt[w]+=1
tot=cnt+sacnt
pairs=[('ה','ח'),('ח','ה'),('ג','נ'),('נ','ג'),('ד','ר'),('ר','ד'),('ב','כ'),('כ','ב'),('ו','ז'),('ז','ו'),('ס','ם'),('ם','ס'),('ת','ה'),('ה','ת'),('ו','י'),('י','ו'),('ט','מ'),('מ','ט'),('ע','צ'),('צ','ע'),('ך','ן'),('ן','ך')]
out=[]
for w,c in cnt.items():
    if tot[w]>2 or len(w)<3: continue
    best=None
    for i,ch in enumerate(w):
        for a,b in pairs:
            if ch==a:
                v=w[:i]+b+w[i+1:]
                if tot[v]>=8 and (best is None or tot[v]>tot[best]): best=v
    if best: out.append((w,best,tot[w],tot[best],occ[w]))
print(len(out))
json.dump(out,open('/tmp/ocr_cand.json','w'),ensure_ascii=False)
for o in out[:40]: print(o[0],'->',o[1],o[2],o[3])
