import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def heb2n(s):
    v={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
    return sum(v.get(c,0) for c in s)
def load():
    t=open(SP+{'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}[__import__('os').environ.get('CH','oc')],encoding='utf-8').read()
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
    S=load()
    a=sys.argv[1]
    if a=='-k':
        for (s,se),tx in S.items():
            if all(k in tx for k in sys.argv[2:]): print(s,se,'::',tx[:200]); print()
    else:
        for a in sys.argv[1:]:
            s,se=a.split(':'); print(a,'::',S.get((s,se))); print()
