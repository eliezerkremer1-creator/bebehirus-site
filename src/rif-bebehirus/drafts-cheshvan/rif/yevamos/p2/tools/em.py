import sys,re
f=sys.argv[1]; L=open(f,encoding='utf-8').read().split('\n')
bad=0
for l in open(sys.argv[2],encoding='utf-8').read().split('\n'):
    if not l.strip() or l.startswith('//'): continue
    anc,ins=l.split('\t',1)
    occ=None
    m=re.match(r'^(\d+)~(.*)$',anc)
    if m: occ=int(m.group(1)); anc=m.group(2)
    hits=[i for i,x in enumerate(L) if anc in re.sub(r'<<.*?>>','',x) and not x.startswith(('%','@','#'))]
    if (occ is None and len(hits)!=1) or (occ and len(hits)<occ):
        print('ANCHOR',len(hits),anc); bad+=1; continue
    i=hits[(occ or 1)-1]
    if ins.startswith('%'): L.insert(i+1,ins)
    else: L[i]=L[i]+ins
open(f,'w',encoding='utf-8').write('\n'.join(L))
print('bad',bad)
