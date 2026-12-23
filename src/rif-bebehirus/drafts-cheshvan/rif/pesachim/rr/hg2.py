from hg import get
def apply(path,items,fixes=()):
    L=open(path,encoding='utf-8').read().split('\n')
    for old,new in fixes:
        c=sum(old in l for l in L); assert c==1,(old,c)
        L=[l.replace(old,new) for l in L]
    for anchor,line in items:
        k=0
        if isinstance(anchor,tuple): anchor,k=anchor
        idx=[i for i,l in enumerate(L) if anchor in l and not l.startswith('%')]
        assert len(idx)==1,(anchor,idx)
        i=idx[0]+k
        while i+1<len(L) and L[i+1].startswith('%'): i+=1
        L.insert(i+1,line)
    open(path,'w',encoding='utf-8').write('\n'.join(L))
