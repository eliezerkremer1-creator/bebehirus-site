import sys
sys.path.insert(0,'/home/claude/rif/pesachim/rr')
from q import load,num
def get(k,sim,se,start,end=None):
    t=load(k)[num(str(sim))][num(str(se))]
    i=t.find(start); assert i>=0,(k,sim,se,start)
    if end is None: j=len(t)
    else:
        j=t.find(end,i); assert j>=0,(k,sim,se,end); j+=len(end)
    return t[i:j].strip().rstrip(':').strip()
def apply(path,items,fixes=()):
    L=open(path,encoding='utf-8').read().split('\n')
    for old,new in fixes:
        c=sum(old in l for l in L); assert c==1,(old,c)
        L=[l.replace(old,new) for l in L]
    for anchor,line in items:
        idx=[i for i,l in enumerate(L) if anchor in l and not l.startswith('%')]
        assert len(idx)==1,(anchor,idx)
        i=idx[0]
        while i+1<len(L) and L[i+1].startswith('%'): i+=1
        L.insert(i+1,line)
    open(path,'w',encoding='utf-8').write('\n'.join(L))
