# pointing of pesukim: plain quote -> text with nikud and te'amim from the Tanach files
import re,os,functools
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tanach')
BOOKS=sorted((f[:-4] for f in os.listdir(D)),key=len,reverse=True)
ALIAS={'תהלים':'תהילים'}
FIN=str.maketrans('ךםןףץ','כמנפצ')
def norm(w):
    w=re.sub(r'[^א-ת]','',w).translate(FIN)
    return re.sub(r'[וי]','',w)
@functools.lru_cache(None)
def load(book):
    t=open(os.path.join(D,book+'.txt'),encoding='utf8').read()
    t=re.sub(r'<h[1-4]>.*?</h[1-4]>',' ',t); t=re.sub(r'</?(big|small)>','',t); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[\{\(\[][^\}\)\]]{0,3}[\}\)\]]',' ',t)
    out=[]  # (norm, pointed, sep)
    for tok in t.split():
        if tok.startswith('('): continue          # ketiv
        if '[' in tok or ']' in tok: tok=tok.replace('[','').replace(']','').replace(':','׃')
        if not re.search(r'[א-ת]',tok):
            if out and tok=='׀': out[-1]=(out[-1][0],out[-1][1]+' ׀',out[-1][2])
            continue
        parts=tok.split('־')
        for i,p in enumerate(parts):
            if not re.search(r'[א-ת]',p): continue
            out.append((norm(p),p,'־' if i<len(parts)-1 else ' '))
    return out
def shem(p):
    c=re.sub(r'[^א-ת׃]','',p)
    if c.rstrip('׃').endswith('יהוה') and len(c.rstrip('׃'))<=7:
        k=[i for i,ch in enumerate(p) if ch=='י'][-1] if c.rstrip('׃')!='יהוה' else p.index('י')
        # the yod that starts the Name is the 4th letter from the end
        letters=[i for i,ch in enumerate(p) if 'א'<=ch<='ת']
        k=letters[-4]
        return p[:k]+'ה׳'+('׃' if p.endswith('׃') else '')
    return p
def book_of(ref,last=None):
    ref=ref.strip()
    if ref.startswith('שם'): return last
    for b in list(ALIAS)+BOOKS:
        if ref.startswith(b+' '): return ALIAS.get(b,b)
    return None
FIRSTW={}
MARK=re.compile(r'(\n@\d+\n)')
def point(text,book):
    """returns pointed text or None"""
    if not book: return None
    src=load(book); N=[s[0] for s in src]
    tail=''
    m=re.search(r'\s*וגו׳\s*$',text)
    if m: tail=' וגו׳'; text=text[:m.start()]
    text=text.replace('הלה׳','ה לה׳')
    segs=re.split(r'(…)',text); out=[]; pos=0
    for seg in segs:
        if seg=='…': out.append(' … '); continue
        # words with optional page marker between them
        items=[]  # ('w',norm) or ('m',marker)
        for piece in MARK.split(seg):
            if MARK.fullmatch(piece): items.append(('m',piece)); continue
            piece=piece.replace('ה׳','יהוה')
            for w in re.split(r'[\s־]+',piece):
                n=norm(w)
                if n or re.search(r'[א-ת]',w): items.append(('w',n))
        ws=[n for k,n in items if k=='w']
        fw=re.search(r'[א-ת]',re.sub(r'\n@\d+\n',' ',seg))
        FIRSTW[id(items)]= (seg.strip()[:1]=='ו') if seg.strip() else True
        if not ws: continue
        hit=None
        for i in range(pos,len(N)-len(ws)+1):
            if N[i]==ws[0] and N[i:i+len(ws)]==ws: hit=i; break
        if hit is None:
            for i in range(0,len(N)-len(ws)+1):
                if N[i:i+len(ws)]==ws: hit=i; break
        if hit is None: return None
        pos=hit+len(ws); s='' ; j=hit
        first=True
        for k,v in items:
            if k=='m': s=s.rstrip(' ־')+v; continue
            _,p,sep=src[j]; p=shem(p)
            if first and FIRSTW.get(id(items)) is False and p.startswith('ו'):
                p=re.sub(r'^ו[^א-ת]*','',p)
            first=False
            s+=p+sep; j+=1
        s=s.rstrip(' ־')
        out.append(s)
    r=''.join(out).strip()
    r=re.sub(r'׃$','',r); r=re.sub(r' ׀$','',r)
    return r+tail
