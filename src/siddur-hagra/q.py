import json,re,sys,collections
MK='[֑-ׇ]'
_L=None
def load():
    global _L
    if _L is None:
        _L=[]
        for i in range(1,12):
            for j,(t,x) in enumerate(json.load(open(f'sec{i}.json'))):
                xs=x if isinstance(x,str) else ' / '.join(x)
                _L.append((i,j,t,xs))
    return _L
def q(pat,w=12):
    C=collections.OrderedDict()
    for i,j,t,x in load():
        s='';m=[]
        for k,ch in enumerate(x):
            if re.match(MK,ch): continue
            if ch=='־': ch=' '
            s+=ch;m.append(k)
        m.append(len(x))
        for mm in re.finditer(pat,s):
            a=max(0,mm.start()-w);b=min(len(s),mm.end()+w)
            key=re.sub('[֑-ֽ֯]','',x[m[a]:m[b]])
            C.setdefault(key,[]).append(f'{i}:{j}')
    print(f'== {pat}: {sum(len(v) for v in C.values())}')
    for k,v in list(C.items())[:8]: print('   ',k,'|',' '.join(v[:6]),'…' if len(v)>6 else '')
if __name__=='__main__':
    w=12
    for p in sys.argv[1:]:
        if p.startswith('-w'): w=int(p[2:]); continue
        q(p,w)
