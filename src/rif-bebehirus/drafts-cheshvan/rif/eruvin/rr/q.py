import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
def heb(n):
    n=int(n); out=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק')]:
        while n>=v: out+=c; n-=v
    if n==15: return out+'טו'
    if n==16: return out+'טז'
    for v,c in [(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: out+=c; n-=v
    return out
def cl(t):
    t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<br>','\n',t); t=re.sub(r'<[^>]+>','',t); t=re.sub(r'[֑-ׇ]','',t); return t
C={}
def load(f):
    if f not in C: C[f]=open(SP+f,encoding='utf-8').read()
    return C[f]
def chap(text,ch):
    parts=re.split(r'<h2>(?:סימן|פרק) (\S+)</h2>',text)
    for i in range(1,len(parts),2):
        if parts[i]==ch: return parts[i+1]
def seif(text,ch,s):
    c=chap(text,heb(ch))
    if c is None: return 'NO CHAPTER'
    segs=re.split(r'(?m)(?:^|\n)\((\S{1,3})\) ',c)
    d={segs[i]:segs[i+1] for i in range(1,len(segs),2)}
    return cl(d.get(heb(s),'NO SEIF')).strip()
fm={'sa':'sa_oc.txt','yd':'sa_yd.txt','eh':'sa_אבן העזר.txt','cm':'sa_חושן משפט.txt'}
a=sys.argv[1:]
i=0
while i<len(a):
    k=a[i]
    if k in fm:
        ch,ss=a[i+1].split(':'); i+=2
        lo,hi=(ss.split('-')+[None])[:2]; hi=hi or lo
        for s in range(int(lo),int(hi)+1): print(f'== {k} {ch}:{s}\n'+seif(load(fm[k]),ch,s))
    else:
        f='rmb_all/הלכות '+k+'.txt'; ch,ss=a[i+1].split(':'); i+=2
        lo,hi=(ss.split('-')+[None])[:2]; hi=hi or lo
        for s in range(int(lo),int(hi)+1): print(f'== rmb {k} {ch}:{s}\n'+seif(load(f),ch,s))
