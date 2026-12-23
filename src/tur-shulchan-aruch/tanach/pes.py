import re, json, os, sys, glob, collections
D='/home/claude/tanach/'
BOOKS=['בראשית','שמות','ויקרא','במדבר','דברים','יהושע','שופטים','שמואל א','שמואל ב','מלכים א','מלכים ב','ישעיהו','ירמיהו','יחזקאל','הושע','יואל','עמוס','עובדיה','יונה','מיכה','נחום','חבקוק','צפניה','חגי','זכריה','מלאכי','תהלים','משלי','איוב','שיר השירים','רות','איכה','קהלת','אסתר','דניאל','עזרא','נחמיה','דברי הימים א','דברי הימים ב']
REFNAME={'ישעיהו':'ישעיה','ירמיהו':'ירמיה'}
GV={c:v for c,v in zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400])}
def gem(s):
    s=re.sub('[^א-ת]','',s); return sum(GV.get(c,0) for c in s)
def heb(n):
    out='';
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י')]:
        while n>=v: out+=c; n-=v
    if out.endswith('י') and n in (5,6) : out=out[:-1]+('טו' if n==5 else 'טז'); n=0
    out+=' אבגדהוזחט'[n] if n else ''
    return out.replace(' ','')
NIK=re.compile('[֑-ֽ֯׀׃-׆]')   # ta'amim, meteg, paseq, sof pasuk etc
ALLMARK=re.compile('[֑-ׇ]')
def clean_verse(t):
    t=re.sub(r'<span class="mam-kq"><span class="mam-kq-k">\([^)]*\)</span> <span class="mam-kq-q">\[([^\]]*)\]</span></span>',r'\1',t)
    t=re.sub(r'<sup[^>]*>.*?</sup>','',t); t=re.sub(r'<i class="footnote">.*?</i>','',t)
    t=re.sub(r'<[^>]+>','',t); t=re.sub(r'\{[פס]\}','',t)
    t=re.sub(r'(&thinsp;|&nbsp;|&[a-z]+;)+',' ',t)
    import html as _h
    t=_h.unescape(t).replace('\u2009',' ').replace('\xa0',' ').replace('\u200f','')
    t=t.replace('׀','').replace('׃','')
    return re.sub(r'\s+',' ',t).strip()
def key(w):
    w=ALLMARK.sub('',w); w=re.sub('[^א-ת\']','',w.replace('׳',"'"))
    w=w.replace('יהוה',"ה'")
    return w
def loose(w): return re.sub('[וי]','',w) or w
VERSES=[]
for b in BOOKS:
    t=open(D+b+'.txt').read(); per=None
    for line in t.split('\n'):
        m=re.match(r'<h2>פרק ([^<]+)</h2>',line)
        if m: per=m.group(1).strip(); continue
        m=re.match(r'\(([א-ת]+)\)\s*(.*)',line)
        if m and per:
            v=clean_verse(m.group(2))
            words=v.replace('־','־ ').split()   # keep maqaf attached to word
            VERSES.append((b,per,m.group(1),words,[key(w) for w in words]))
IDX=collections.defaultdict(list)
for vi,(b,p,n,ws,ks) in enumerate(VERSES):
    for i,k in enumerate(ks): IDX[k].append((vi,i))
LIDX=collections.defaultdict(list)
for vi,(b,p,n,ws,ks) in enumerate(VERSES):
    for i,k in enumerate(ks): LIDX[loose(k)].append((vi,i))
def find(qk):
    """qk: list of keys. returns list of (vi,start,exact)"""
    res=[]
    for idx,kf,ex in [(IDX,lambda x:x,True),(LIDX,loose,False)]:
        q=[kf(k) for k in qk]
        for vi,i in idx.get(q[0],[]):
            ks=[kf(k) for k in VERSES[vi][4]]
            if ks[i:i+len(q)]==q: res.append((vi,i,ex))
        if res: return res
    return res
def ref(vi):
    b,p,n,_,_=VERSES[vi]
    if b=='ירמיהו' and p=='לא':   # Otzaria numbers Jer 31 one higher than our printed Tanach
        k=gem(n)
        if k==1: p,n='ל','כה'
        else: n=heb(k-1)
    return f'{REFNAME.get(b,b)} {p}, {n}'
def voc(vi,i,L):
    ws=VERSES[vi][3][i:i+L]; out=[]
    for w in ws:
        w2=NIK.sub('',w)
        if 'יהוה' in ALLMARK.sub('',w):
            pre=ALLMARK.sub('',w).split('יהוה')[0]
            w2=NIK.sub('',w)  # keep prefix vowels: rebuild simply
            w2=re.sub(r'י[ְ-ׇ]*ה[ְ-ׇ]*ו[ְ-ׇ]*ה[ְ-ׇ]*','ה׳',w2)
        out.append(w2)
    s=' '.join(out).replace('־ ','־')
    return s
