import re,os,json,glob,unicodedata,collections,sys,pickle
OTZ='/home/claude/otz/אוצריא'; TAN='/home/claude/w/tanach'
H={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def gem(s): return sum(H.get(c,0) for c in s)
def heb(n):
    out=''
    for v,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: out+=c;n-=v
    return out.replace('יה','טו').replace('יו','טז')
FIN=str.maketrans('ךםןףץ','כמנפצ')
NAMES={'יהוה','יי','ה','יקוק','ידוד','השם','הויה'}
def normtok(w):
    w=re.sub(r'[\u0591-\u05C7]','',w)
    w=re.sub(r"[^\u05D0-\u05EA]",'',w)
    if not w: return ''
    if w in NAMES: return 'ה'
    w=w.replace('אלק','אלה')
    w2=w.translate(FIN)
    if len(w2)>=4: w2=w2[0]+re.sub('[וי]','',w2[1:])
    return w2
TOK=re.compile(r"[\u05D0-\u05EA\u0591-\u05C7]+(?:[׳'](?![\u05D0-\u05EA]))?")
def toks(text):
    """return list of (norm, start, end)"""
    out=[]
    for m in TOK.finditer(text.replace('־',' ')):
        raw=m.group(0)
        n=normtok(raw)
        if n: out.append((n,m.start(),m.end()))
    return out
# ---------- Tanach index
N=3
gram_idx=collections.defaultdict(set)   # gram -> set of pasuk ids
bi_idx=collections.defaultdict(set)
pasuk={}  # id -> (book, perek, pasuk, text)
for f in glob.glob(TAN+'/*.txt'):
    book=os.path.basename(f)[:-4]; per=0
    for ln in open(f,encoding='utf8'):
        ln=ln.rstrip('\n')
        m=re.match(r'=== פרק (\S+) ===',ln)
        if m: per=gem(m.group(1)); continue
        m=re.match(r'(\S+): (.*)',ln)
        if not m: continue
        pid=(book,per,gem(m.group(1)))
        pasuk[pid]=m.group(2)
        t=[x[0] for x in toks(m.group(2))]
        for i in range(len(t)-N+1): gram_idx[tuple(t[i:i+N])].add(pid)
        for i in range(len(t)-1): bi_idx[tuple(t[i:i+2])].add(pid)
TARGET={p for p in pasuk if p[0]=='יחזקאל' and 39<=p[1]<=48}
tgrams={g for g,s in gram_idx.items() if s&TARGET}
print('pesukim',len(TARGET),'grams',len(tgrams),file=sys.stderr)
# ---------- corpus
def want(path):
    r=os.path.relpath(path,OTZ)
    if 'מפרשים' in r or 'הערות' in r: return None
    b=os.path.basename(r)[:-4]
    p=r.split('/')
    if p[0]=='משנה': return (1,'משנה',b.replace('משנה ',''))
    if p[0]=='תוספתא': return (2,'תוספתא',b.replace('תוספתא ',''))
    if p[0]=='מדרש' and p[1]=='הלכה':
        if b.startswith('חפץ'): return None
        return (3,'מדרשי הלכה',b)
    if p[0]=='תלמוד בבלי':
        if p[1]=='מסכתות קטנות': return (6,'מסכתות קטנות',b)
        return (4,'תלמוד בבלי',b)
    if p[0]=='תלמוד ירושלמי': return (5,'תלמוד ירושלמי',b.replace('תלמוד ירושלמי ',''))
    if p[0]=='מדרש':
        bad=['לקח טוב','שכל טוב','ילקוט שמעוני','עין יעקב','ספר הישר','בראשית רבתי','מדרש אגדה','לרנר','ספרי דאגדתא']
        if any(x in r for x in bad): return None
        if 'מדרש רבה' in r: return (7,'מדרש רבה',b)
        if b=='אוצר מדרשים': return (9,'מדרשים קטנים (אוצר מדרשים)',b)
        return (8,'מדרשי אגדה',b)
    if p[0]=='קבלה':
        if b in ('ספר הזהר','זוהר חדש','תקוני הזהר'): return (10,'זוהר',b)
        if b in ('ספר הבהיר','היכלות רבתי','ספר יצירה'): return (11,'ספרי קבלה קדומים',b)
    return None
def clean(s):
    s=re.sub(r'<small>(.*?)</small>',r'\1',s)
    s=re.sub(r'<[^>]+>','',s)
    s=s.replace('&thinsp;','').replace('&nbsp;',' ').replace('\u200e','').replace('\u200f','')
    return re.sub(r'\s+',' ',s).strip()
MARK=re.compile(r'(?:^| )(שנאמר|שנא|דכתב|וכתב|אומר|ההד|דכתיב|כתיב|וכתיב|שכתוב|ככתוב|נאמר|ואומר|וגו|אמר|וכנ האומר|דכתב|כדכתב|כדכתיב)(?: |$)')
CITE=re.compile(r"יחזקאל[\s,]+([א-ת][א-ת\"״׳']{0,3})[\s,:.]+([א-ת][א-ת\"״׳']{0,3})?")
hits=[]  # dict
files=[f for f in glob.glob(OTZ+'/**/*.txt',recursive=True) if '/תנך/' not in f]
for f in sorted(files):
    w=want(f)
    if not w: continue
    lines=open(f,encoding='utf8').read().split('\n')
    heads={}
    cl=[None]*len(lines); hd=[None]*len(lines)
    for i,ln in enumerate(lines):
        m=re.match(r'\s*<h([1-6])>(.*?)</h\1>',ln)
        if m:
            lv=int(m.group(1)); heads[lv]=clean(m.group(2))
            for k in list(heads):
                if k>lv: del heads[k]
            continue
        cl[i]=clean(ln); hd[i]=' '.join(heads[k] for k in sorted(heads) if k>1)
    for i,c in enumerate(cl):
        if not c: continue
        cb=re.sub(r'\([^()]{0,40}\)',lambda m:' '*len(m.group(0)),c)
        tk=toks(cb); t=[x[0] for x in tk]
        found={}  # pid -> (score, first tok idx, last tok idx)
        # gram matching
        cand=collections.defaultdict(list)
        for j in range(len(t)-N+1):
            g=tuple(t[j:j+N])
            if g in tgrams:
                for pid in gram_idx[g]: cand[pid].append((j,g))
        if cand:
            for pid,lst in cand.items():
                if pid not in TARGET: continue
                gs={g for _,g in lst}
                # rival: non-target pasuk covering all the same grams (or more)
                rival=False
                for q,l2 in cand.items():
                    if q in TARGET or q==pid: continue
                    if len({g for _,g in l2})>=len(gs): rival=True;break
                if rival: continue
                pos=sorted({j for j,_ in lst})
                # longest consecutive run
                best=(1,pos[0]);run=1;st=pos[0]
                for x,y in zip(pos,pos[1:]):
                    if y==x+1: run+=1
                    else: run=1;st=y
                    if run>best[0]: best=(run,st)
                run,st=best
                j=st
                pre=' '.join(t[max(0,j-4):j]); rawpre=c[max(0,tk[j][1]-3):tk[j][1]]
                marked=bool(MARK.search(pre)) or '״' in rawpre or '"' in rawpre
                ws=t[st:st+run+N-1]
                letters=sum(len(x) for x in ws); longw=sum(1 for x in ws if len(x)>=3)
                ok=(run>=3) or (run==2 and marked) or (run==1 and marked and letters>=9 and longw>=2)
                if False:
                    j=pos[0]
                    pre=' '.join(t[max(0,j-4):j])
                    rawpre=c[max(0,tk[j][1]-3):tk[j][1]]
                    if MARK.search(pre) or '״' in rawpre or '"' in rawpre: ok=True
                    st=j
                if not ok: continue
                found[pid]=(len(gs),st,st+run+N-2,'g')
        if len(found)>1:
            gsets={p:{g for _,g in cand[p]} for p in found}
            order=sorted(found,key=lambda p:-len(gsets[p]))
            keep=[];cov=set()
            for p in order:
                if not keep or (gsets[p]-cov and len(gsets[p]-cov)>=1 and (found[p][2]-found[p][1]>=3 or len(gsets[p])==len(gsets[order[0]]))):
                    if keep and not (gsets[p]-cov): continue
                    keep.append(p); cov|=gsets[p]
            found={p:found[p] for p in keep}
        # citations
        for m in CITE.finditer(c):
            per=gem(re.sub(r"[\"״׳']",'',m.group(1)))
            if not 39<=per<=48: continue
            ps=gem(re.sub(r"[\"״׳']",'',m.group(2))) if m.group(2) else 0
            pid=('יחזקאל',per,ps)
            # locate token index of citation
            ti=next((k for k,x in enumerate(tk) if x[1]>=m.start()),len(tk)-1)
            if pid in pasuk:
                if pid not in found: found[pid]=(0,max(0,ti-6),ti,'c')
            else:
                # chapter-only citation: best bigram match in that chapter near citation
                best=None
                for j in range(max(0,ti-40),min(len(t)-1,ti+5)):
                    for q in bi_idx.get(tuple(t[j:j+2]),()):
                        if q[0]=='יחזקאל' and q[1]==per: best=(q,j)
                if best and best[0] not in found: found[best[0]]=(0,best[1],ti,'c')
        for pid,(sc,a,b,how) in found.items():
            hits.append(dict(pid=pid,file=f,i=i,a=tk[a][1] if tk else 0,b=tk[min(b,len(tk)-1)][2] if tk else 0,sc=sc,how=how,cat=w))
    # store for excerpting
    pickle.dump((cl,hd),open('/home/claude/yz/cache_'+str(abs(hash(f)))+'.pk','wb'))
    for h in hits:
        if h['file']==f: h['cache']='/home/claude/yz/cache_'+str(abs(hash(f)))+'.pk'
# ---- sefaria links
L=json.load(open('/home/claude/otz/links/יחזקאל_links.json'))
ylines=open('/home/claude/otz/אוצריא/תנך/נביאים/יחזקאל.txt',encoding='utf8').read().split('\n')
line2pid={};per=0
for i,ln in enumerate(ylines,1):
    m=re.match(r'<h2>פרק (\S+)</h2>',ln)
    if m: per=gem(m.group(1));continue
    m=re.match(r'\((\S+?)\)',ln)
    if m: line2pid[i]=('יחזקאל',per,gem(m.group(1)))
byname={os.path.basename(f):f for f in files if want(f)}
have={(h['pid'],h['file'],h['i']) for h in hits}
nl=0
cache={}
for x in L:
    if x.get('Conection Type') in ('commentary','targum'): continue
    pid=line2pid.get(int(x['line_index_1']))
    if not pid or pid not in TARGET: continue
    bn=x['path_2'].split('\\')[-1]
    f=byname.get(bn)
    if not f: continue
    if f not in cache:
        lines=open(f,encoding='utf8').read().split('\n'); cache[f]=[clean(l) if not re.match(r'\s*<h[1-6]>',l) else None for l in lines]
    cl=cache[f]; i0=int(x['line_index_2'])-1
    pt=[y[0] for y in toks(pasuk[pid])]; pb={tuple(pt[k:k+2]) for k in range(len(pt)-1)}
    got=None
    for d in sorted(range(-12,13),key=abs):
        i=i0+d
        if 0<=i<len(cl) and cl[i]:
            cb=re.sub(r'\([^()]{0,40}\)',lambda m:' '*len(m.group(0)),cl[i]); tk=toks(cb); t=[y[0] for y in tk]
            js=[j for j in range(len(t)-1) if tuple(t[j:j+2]) in pb]
            if js: got=(i,tk[js[0]][1],tk[min(js[-1]+1,len(tk)-1)][2]);break
    if not got: continue
    if any((pid,f,got[0]+d) in have for d in (-1,0,1)): continue
    have.add((pid,f,got[0]))
    hits.append(dict(pid=pid,file=f,i=got[0],a=got[1],b=got[2],sc=0,how='l',cat=want(f),cache='/home/claude/yz/cache_'+str(abs(hash(f)))+'.pk')); nl+=1
print('links added',nl,file=sys.stderr)
pickle.dump((hits,{p:pasuk[p] for p in TARGET}),open('hits.pk','wb'))
print(len(hits),file=sys.stderr)
c=collections.Counter(h['cat'][1] for h in hits); print(c,file=sys.stderr)
print(collections.Counter(h['how'] for h in hits),file=sys.stderr)
