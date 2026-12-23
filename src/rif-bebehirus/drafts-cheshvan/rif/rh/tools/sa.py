import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
FILES={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
def load(ch):
    t=open(SP+FILES[ch],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t)
    S={}
    for i in range(1,len(sim),2):
        body=re.sub(r'<i [^>]*></i>','',sim[i+1])
        body=re.sub(r'<[^>]+>','',body)
        segs=re.split(r'\((\S{1,3})\) ',body)
        for j in range(1,len(segs),2):
            S[(sim[i].strip(),segs[j])]=segs[j+1].strip()
    return S
if __name__=='__main__':
    ch=sys.argv[1]; S=load(ch)
    if sys.argv[2]=='-k':
        for (s,se),tx in S.items():
            if all(k in tx for k in sys.argv[3:]): print(s,se,'::',tx[:300]); print()
    else:
        for a in sys.argv[2:]:
            s,se=a.split(':'); print(a,'::',S.get((s,se))); print()
