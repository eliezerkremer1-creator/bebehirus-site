import re
O='מקורות/אוצריא/'
def nk(s): return re.sub(r'[֑-ׇ]','',s)
def clean(s): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
def daf(f,d):
    out,on=[],False
    for l in open(O+f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('<h2>'): on=(l==f'<h2>{d}</h2>'); continue
        if on and not l.startswith('<h3>'): out.append(clean(l))
    return out
def grep(f,key,before=0,after=1):
    L=[clean(x) for x in open(O+f,encoding='utf8').read().split('\n')]
    heads=[]; res=[]
    for i,l in enumerate(L):
        if key in nk(l): res.append((i,L[max(0,i-before):i+after]))
    return res
def verse(book,ch,v):
    p={'בראשית':'תנך/תורה/בראשית.txt','שמות':'תנך/תורה/שמות.txt','במדבר':'תנך/תורה/במדבר.txt','ויקרא':'תנך/תורה/ויקרא.txt','איכה':'תנך/כתובים/איכה.txt','תהלים':'תנך/כתובים/תהילים.txt'}[book]
    t=open(O+p,encoding='utf8').read()
    heb=' אבגדהוזחטיכלמנסעפצקרשת'
    def H(n):
        s=''
        for val,ch_ in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
            while n>=val:
                if n in (15,16): s+= 'טו' if n==15 else 'טז'; n=0; break
                s+=ch_; n-=val
        return s
    seg=t[t.index(f'<h2>פרק {H(ch)}</h2>'):]
    m=re.search(r'\('+H(v)+r'\)(.*?)\n',seg)
    x=m.group(1)
    x=re.sub(r'<[^>]+>','',x); x=re.sub(r'&[a-z]+;',' ',x); x=re.sub(r'\{[^}]*\}','',x)
    x=re.sub(r'[֑-ֽ֯]','',x).replace('׀','').replace('׀','')
    return re.sub(r'\s+',' ',x).strip()

_C = {}
def _map(text):
    k = id(text)
    if k not in _C:
        idx = [i for i, c in enumerate(text) if not ('֑' <= c <= 'ׇ')]
        _C[k] = (nk(text), idx + [len(text)])
    return _C[k]
def ctx(text, key, before=300, after=800, maxn=3):
    n, idx = _map(text); out = []
    for m in list(re.finditer(re.escape(nk(key)), n))[:maxn]:
        out.append(text[idx[max(0, m.start() - before)]:idx[min(len(idx) - 1, m.start() + after)]])
    return out
def between(text, a, b, occ=0):
    n, idx = _map(text); a, b = nk(a), nk(b)
    i = -1
    for _ in range(occ + 1): i = n.find(a, i + 1)
    assert i >= 0, a
    j = n.find(b, i); assert j >= 0, b
    return text[idx[i]:idx[j + len(b)]].strip()
def load(p): return clean(re.sub(r'<i [^>]*></i>', '', open(O + p, encoding='utf8').read()))
