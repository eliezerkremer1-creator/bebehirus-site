import json,re,html as _h,unicodedata as u
IDX=json.load(open('/home/claude/tanach/index.json'))
def tclean(t):
    t=re.sub(r'<[^>]+>','',t); t=_h.unescape(_h.unescape(t)).replace('\xa0',' ').replace('\u2009',' ')
    t=re.sub(r'\(([^)]*)\)\s*\[([^\]]*)\]',r'\2',t); t=re.sub(r'\[([^\]]*)\]\s*\(([^)]*)\)',r'\1',t)
    t=re.sub(r'\{[^}]*\}','',t)
    return re.sub(r'\s+',' ',t).strip()
def cons(t):
    t=u.normalize('NFD',t)
    t=t.replace('\u05BE',' ').replace('\u05C0',' ').replace('-',' ')
    t=re.sub('[\u0591-\u05C7]','',t)
    t=re.sub(r'[^\u05D0-\u05EA ]',' ',t)
    t=t.replace('ה׳','יהוה')
    return re.sub(r'\s+',' ',t).strip()
D={}
for b,c,v,t in IDX:
    tt=tclean(t); k=cons(tt)
    if len(k.split())>=3 and k.replace(' ','') not in D: D[k.replace(' ','')]=(f'{b} {c}:{v}',tt)
def find(seg):
    k=cons(seg).replace('יקוק','יהוה').replace(' ','')
    return D.get(k)

def split(seg):
    """split a segment into [(ref,text) or (None,text)] by whole pesukim, greedy longest"""
    toks=seg.split()
    ks=[cons(t).replace('יקוק','יהוה').replace(' ','') for t in toks]
    out=[];i=0;buf=[]
    while i<len(toks):
        hit=None
        for j in range(len(toks),i+2,-1):
            m=D.get(''.join(ks[i:j]))
            if m: hit=(j,m);break
        if hit:
            if buf: out.append((None,' '.join(buf)));buf=[]
            out.append(hit[1]);i=hit[0]
        else: buf.append(toks[i]);i+=1
    if buf: out.append((None,' '.join(buf)))
    return out

# ---- loose matching (male/chaser) and whole-segment prefix of a pasuk ----
def _words(t):
    """list of (word, sep) split on space and maqaf; paseq stays with the word before"""
    t=u.normalize('NFD',t)
    parts=re.split(r'(\s+|\u05BE)',t); out=[]
    for i in range(0,len(parts),2):
        w=parts[i]; sep=parts[i+1] if i+1<len(parts) else ''
        if not w: continue
        if not re.search('[\u05D0-\u05EA]',w) and out:
            out[-1]=(out[-1][0]+' '+w,sep); continue
        out.append((w,' ' if sep.strip()=='' and sep else sep))
    return out
def _ck(w): return cons(w).replace('יקוק','יהוה').replace(' ','')
def _lk(w): return re.sub('[וי]','',_ck(w))
VW={}; P3={}
for b,c,v,t in IDX:
    tt=tclean(t); ws=_words(tt)
    if len(ws)<3: continue
    ref=f'{b} {c}:{v}'
    L=[_lk(w) for w,_ in ws]
    VW.setdefault(''.join(L),(ref,ws))
    P3.setdefault(''.join(L[:3]),[]).append((ref,ws,L))
def _merge(ws,sw):
    o=''
    for (tw,sep),(s,_) in zip(ws,sw):
        o+=(tw if _ck(tw)==_ck(s) else s)+(sep or '')
    return o.strip()
def loose(seg):
    """whole segment = whole pasuk (male/chaser), or a beginning of a pasuk (>=3 words, also with וגו')"""
    seg=seg.strip(); tail=''
    m=re.search(r"\s*ו[\u0591-\u05C7]*ג[\u0591-\u05C7]*ו[\u0591-\u05C7]*['׳]\s*:?\s*$",seg)
    if m: tail=' וְגוֹ׳'; seg=seg[:m.start()]
    sw=_words(seg.rstrip(':').strip())
    if len(sw)<3: return None
    SL=[_lk(w) for w,_ in sw]
    hit=VW.get(''.join(SL))
    if hit and len(hit[1])==len(sw):
        return (hit[0],_merge(hit[1],sw))
    for ref,ws,L in P3.get(''.join(SL[:3]),[]):
        if len(L)>len(sw) and L[:len(sw)]==SL and len(sw)>=4:
            return (ref,_merge(ws[:len(sw)],sw)+tail)
    return None

S3={}
for b,c,v,t in IDX:
    ws=_words(tclean(t))
    if len(ws)<4: continue
    L=[_lk(w) for w,_ in ws]
    S3.setdefault(''.join(L[-3:]),[]).append((f'{b} {c}:{v}',ws,L))
_loose0=loose
def loose(seg):
    r=_loose0(seg)
    if r: return r
    sw=_words(seg.strip().rstrip(':').strip())
    if len(sw)<3: return None
    SL=[_lk(w) for w,_ in sw]; n=len(sw)
    for ref,ws,L in S3.get(''.join(SL[-3:]),[]):
        if len(L)>n and L[-n:]==SL:
            return (ref,_merge(ws[-n:],sw))
    return None

def loose(seg):
    """only a complete pasuk (male/chaser differences allowed)"""
    sw=_words(seg.strip().rstrip(':').strip())
    if len(sw)<3: return None
    hit=VW.get(''.join(_lk(w) for w,_ in sw))
    if hit and len(hit[1])==len(sw): return (hit[0],_merge(hit[1],sw))
    return None
