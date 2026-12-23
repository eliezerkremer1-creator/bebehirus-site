# q.py oc:253:1  yd:198:2  eh:21:1  cm:1:1  r:שבת:3,4   k:oc:word1,word2   kr:שבת:w1,w2
import re,sys,os,pickle
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
FILES={'oc':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
def heb(n):
    out='';
    for v,c in ((400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')):
        while n>=v: out+=c; n-=v
    out=out.replace('יה','טו').replace('יו','טז')
    for a,b in (('שמד','שדמ'),('רעב','ערב'),('רעה','ערה'),('רצח','רחצ')):
        if out.startswith(a): out=b+out[len(a):]
    if out=='רע' or out.startswith('רע') and len(out)==2: out='ער'
    return out
def loadsa(k):
    t=open(SP+FILES[k],encoding='utf-8').read()
    sim=re.split(r'<h2>סימן ([^<]*)</h2>',t); S={}
    for i in range(1,len(sim),2):
        body=re.sub(r'<i [^>]*></i>','',sim[i+1])
        segs=re.split(r'(?m)^\((\S{1,3})\) ',body); segs=[re.sub(r'<[^>]+>','',x) for x in segs]
        for j in range(1,len(segs),2): S[(sim[i].strip(),segs[j])]=segs[j+1].strip()
    return S
def loadr(f):
    t=open(SP+'rmb_all/הלכות '+f+'.txt',encoding='utf-8').read()
    t=re.sub(r'[֑-ׇ]','',t)
    ch=re.split(r'<h2>פרק (\S+)</h2>',t); R={}
    for i in range(1,len(ch),2):
        segs=re.split(r'(?m)^\((\S{1,3})\) ',ch[i+1]); segs=[re.sub(r'<[^>]+>','',x) for x in segs]
        for j in range(1,len(segs),2): R[(ch[i],segs[j])]=segs[j+1].strip()
    return R
C={}
def sa(k):
    if k not in C: C[k]=loadsa(k)
    return C[k]
def num(x): return x if not x.isdigit() else heb(int(x))
for a in sys.argv[1:]:
    p=a.split(':')
    if p[0] in FILES:
        S=sa(p[0]); print(a,'::',S.get((num(p[1]),num(p[2])),'NOT FOUND')); print()
    elif p[0]=='r':
        R=loadr(p[1]); c,h=p[2].split(','); print(a,'::',R.get((num(c),num(h)),'NOT FOUND')); print()
    elif p[0]=='k':
        S=sa(p[1]); ws=p[2].split(',')
        for (s,se),tx in S.items():
            if all(w in tx for w in ws): print(p[1],s,se,'::',tx[:300]); print()
    elif p[0]=='kr':
        fs=[p[1]] if p[1]!='*' else [f[6:-4] for f in os.listdir(SP+'rmb_all') if f.startswith('הלכות ')]
        ws=p[2].split(',')
        for f in fs:
            R=loadr(f)
            for (c,h),tx in R.items():
                if all(w in tx for w in ws): print(f,c,h,'::',tx[:300]); print()
