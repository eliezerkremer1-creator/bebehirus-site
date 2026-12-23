import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
F={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
_c={}
def load(ch='oc'):
    if ch in _c: return _c[ch]
    t=open(SP+F[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t)
    S={}
    for i in range(1,len(sim),2):
        body=re.sub(r'<i [^>]*></i>','',sim[i+1])
        body=re.sub(r'<[^>]+>','',body)
        segs=re.split(r'\((\S{1,3})\) ',body)
        for j in range(1,len(segs),2):
            S[(sim[i].strip(),segs[j])]=segs[j+1].strip()
    _c[ch]=S; return S
if __name__=='__main__':
    ch=sys.argv[1]; S=load(ch); a=sys.argv[2:]
    if a[0]=='-k':
        for (s,se),tx in S.items():
            if all(k in tx for k in a[1:]): print(s,se,'::',tx[:300]); print()
    else:
        for x in a:
            s,se=x.split(':'); print(x,'::',S.get((s,se))); print()
