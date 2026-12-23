import re
GV={c:v for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]}
_C={}
def rng(fn,k):
    if fn not in _C:
        L=open(fn).read().split('\n')
        idx=[(i,sum(GV.get(c,0) for c in re.sub(r'<[^>]+>','',l).replace('סימן',''))) for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]
        _C[fn]=(L,idx)
    L,idx=_C[fn]
    for j,(i,v) in enumerate(idx):
        if v==k: return L, i, (idx[j+1][0] if j+1<len(idx) else len(L))
    raise KeyError(k)
