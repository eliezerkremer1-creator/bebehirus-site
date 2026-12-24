import json,re,sys
sys.path.insert(0,'.')
from verify_ae import nk,cs,cl,SEC,chunks
o=json.load(open('ae/verify.json'))
res=[]
for s,pg,ours,ae,rest in o['diff_nikud']:
    for c in chunks(ae):
        aw=nk(c).split(); key=[cl(w) for w in aw]
        found=False
        for i in [s]+[k for k in SEC if k!=s]:
            for t,x in SEC[i]:
                if not isinstance(x,str): continue
                xw=nk(x).split(); xk=[cl(w) for w in xw]
                for p in range(len(xk)-len(key)+1):
                    if xk[p:p+len(key)]==key:
                        d=[(xw[p+j],aw[j]) for j in range(len(key)) if xw[p+j]!=aw[j]]
                        if d: res.append((i,pg,d,t))
                        found=True;break
                if found:break
            if found:break
import collections
seen=collections.OrderedDict()
for i,pg,d,t in res:
    for a,b in d: seen.setdefault((a,b),[]).append((i,pg,t))
for (a,b),v in seen.items(): print(a,'|',b,'|',[(x[0],x[1],x[2]) for x in v][:3],len(v))
print('-----')
ALLW=collections.Counter(w for i in SEC for t,x in SEC[i] if isinstance(x,str) and t!='rawsmall' for w in nk(x).split())
for (a,b),v in seen.items():
    if cl(a)!=cl(b) or cs(a)==cs(b): print(a,ALLW[a],'|',b,ALLW[b])
