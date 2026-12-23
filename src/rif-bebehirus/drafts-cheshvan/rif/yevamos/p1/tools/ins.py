import sys,re
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
spec=open(sys.argv[2],encoding='utf-8').read().split('\n')
bad=0
for l in spec:
    if not l.strip() or l.startswith('//'): continue
    anc,ins=l.split('\t',1)
    occ=1
    m=re.match(r'^(\d+)~(.*)$',anc)
    if m: occ=int(m.group(1)); anc=m.group(2)
    idx=[x.start() for x in re.finditer(re.escape(anc),s)]
    if len(idx)<occ or (len(idx)>1 and not m):
        print('ANCHOR',len(idx),anc); bad+=1; continue
    p=idx[occ-1]+len(anc)
    s=s[:p]+ins+s[p:]
open(f,'w',encoding='utf-8').write(s)
print('bad',bad)
