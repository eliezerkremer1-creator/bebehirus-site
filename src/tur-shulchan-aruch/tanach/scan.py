import sys,json,re
sys.path.insert(0,'/home/claude/tanach'); from pes import *
files=[l.strip() for l in open(sys.argv[1]) if l.strip()]
out=[]
STRIP_END=re.compile(r'\s*(וגו[׳\']|וכו[׳\']|וגומר|וכולי)\s*$')
for f in files:
    L=open(f).read().split('\n')
    for li,l in enumerate(L):
        if l.startswith('#SA'): break
        if not l.startswith('L '): continue
        txt=l.split(' @@ ')[0]
        for m in re.finditer('״([^״]+)״',txt):
            q=STRIP_END.sub('',m.group(1)).strip()
            ws=[w for w in re.split(r'[\s־]+',q) if w]
            qk=[key(w) for w in ws]
            qk=[k for k in qk if k]
            if not qk: continue
            r=find(qk) if len(qk)>=1 else []
            ctx=txt[max(0,m.start()-25):m.start()]
            out.append({'f':f,'li':li,'s':m.start(1),'e':m.start(1)+len(m.group(1)),'q':m.group(1),'n':len(qk),'ctx':ctx,
                        'hits':[(ref(vi),i,ex) for vi,i,ex in r[:12]],'nh':len(r)})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
import collections
c=collections.Counter()
for o in out:
    vs={h[0] for h in o['hits']}
    c['none' if not vs else 'unique' if len(vs)==1 else 'multi']+=1
print(len(out),c)
