import json,re,unicodedata as u
N=lambda s:u.normalize('NFD',s)
MK=re.compile('[֑-ׇ]')
def strip_map(x):
    s='';m=[]
    for i,ch in enumerate(x):
        if MK.match(ch): continue
        s+=ch; m.append(i)
    m.append(len(x)); return s,m
def pat(old):
    parts=old.split(' ')
    return r'[\s,.;:־]*'.join(re.escape(p) for p in parts)
def apply(fn,fixes):
    S=json.load(open(fn)); bad=[]
    for old,new in fixes:
        n=0; r=re.compile(pat(old))
        for i,(t,x) in enumerate(S):
            if not isinstance(x,str): continue
            x=N(x); s,m=strip_map(x)
            for mm in reversed(list(r.finditer(s))):
                a=m[mm.start()]; b=m[mm.end()-1]+1
                while b<len(x) and MK.match(x[b]): b+=1
                x=x[:a]+N(new)+x[b:]; n+=1
            S[i]=[t,x]
        if n==0: bad.append(old)
    json.dump(S,open(fn,'w'),ensure_ascii=False)
    for b in bad: print('NOT APPLIED:',b)
