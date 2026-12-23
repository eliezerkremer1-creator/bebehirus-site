import re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
_a=sys.argv; sys.argv=[_a[0]]
import q
sys.argv=_a
SP=q.SP
names=[f[6:-4] for f in os.listdir(SP+'rmb_all') if f.startswith('הלכות ')]
ALIAS={'יו"ט':'שביתת יום טוב','יום':'שביתת יום טוב','יום טוב':'שביתת יום טוב','ת"ת':'תלמוד תורה','תפלה':'תפילה וברכת כהנים','מלוה':'מלווה ולווה','מלוה ולוה':'מלווה ולווה','חנוכה':'מגילה וחנוכה','שופר':'שופר וסוכה ולולב'}
def rname(n):
    n=n.strip()
    if n.startswith('הלכות '): n=n[6:]
    if n in ALIAS: return ALIAS[n]
    if n in names: return n
    c=[x for x in names if x.startswith(n)]
    if c: return min(c,key=len)
    c=[x for x in names if n.split()[0] in x]
    return c[0] if c else None
def n2(s):
    s=s.replace('"','').replace("'",'').replace('״','').replace('׳','')
    v={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400,'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90}
    return sum(v.get(c,0) for c in s)
CH={'יו"ד':'yd','יור"ד':'yd','חו"מ':'cm','אה"ע':'eh','אבה"ע':'eh','או"ח':'sa'}
def parse(em):
    out=[]; mode=None; chel='sa'; rn=None; sim=None
    for seg in em.split('·'):
        seg=seg.strip()
        if seg.startswith('שו"ע'): mode='sa'; seg=seg[4:].strip(); chel='sa'
        elif seg.startswith('רמב"ם'): mode='r'; seg=seg[5:].strip()
        if mode=='sa':
            t=seg.split()
            if t and t[0] in CH: chel=CH[t[0]]; seg=' '.join(t[1:])
            for it in seg.split(','):
                it=it.strip().split()
                if not it: continue
                if it[0] in CH: chel=CH[it[0]]; it=it[1:]
                if not it: continue
                if len(it)>=2: sim=n2(it[0]); ss=it[1]
                else: ss=it[0]
                lo,hi=(ss.split('-')+[None])[:2]
                try:
                    for s in range(n2(lo),n2(hi or lo)+1): out.append((chel,sim,s))
                except: pass
        elif mode=='r':
            for m in re.finditer(r'([^\d,]*?)\s*(\S+),(\S+?)(?=,|\s|$)',seg):
                nm=m.group(1).strip(' ,')
                if nm: rn=rname(nm)
                p=n2(m.group(2)); lo,hi=(m.group(3).split('-')+[None])[:2]
                for h in range(n2(lo),n2(hi or lo)+1): out.append(('r:'+str(rn),p,h))
    return out
def text(k):
    c,a,b=k
    if c=='r:None': return 'UNRESOLVED NAME'
    if c.startswith('r:'):
        return q.seif(q.load('rmb_all/הלכות '+c[2:]+'.txt'),a,b)
    return q.seif(q.load(q.fm[c]),a,b)
if __name__=='__main__':
    seen=set()
    L=open(sys.argv[1],encoding='utf-8').read().split('\n')
    for i,l in enumerate(L,1):
        body=re.sub(r'<<[^|]*\|[^>]*>>','',l)
        em=None
        if '^^' in body: body,em=body.split('^^',1)
        print(f'{i}: {body}' + (f'   ^^{em}' if em else ''))
        if em:
            for k in parse(em):
                if k in seen: print(f'   [{k[0]} {k[1]}:{k[2]} seen]'); continue
                seen.add(k); print(f'   >> {k[0]} {k[1]}:{k[2]}: {text(k)}')
