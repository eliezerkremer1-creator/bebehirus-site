import json,re,glob,os,difflib,sys
L='/home/claude/cb/lines'
def norm(t):
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\([^)]*\)',' ',t)
    return [w for w in (re.sub(r'[^א-ת]','',x) for x in t.split()) if w]
def sef(mk,lo=0,hi=10**9):
    fs=glob.glob(f'/home/claude/sef/{mk}_*.json')
    def key(f):
        m=re.search(r'_(\d+)([ab])',f); return int(m.group(1))*2+(m.group(2)=='b')
    out=[]
    for f in sorted(fs,key=key):
        if not lo<=key(f)<=hi: continue
        d=json.load(open(f))
        for v in d.get('versions',[]):
            t=v['text']; t=' '.join(t) if isinstance(t,list) else t
            out+=norm(t)
    return out
for mk in sys.argv[1:]:
    for f in sorted(glob.glob(f'{L}/{mk}[0-9]*/clean.txt'),key=lambda x:int(re.search(r'(\d+)/clean',x).group(1))):
        raw=open(f).read(); toks=re.sub(r'\([^)]*\)|\{[^}]*\}',' ',raw).split()
        V=[];pos=[]
        for i,x in enumerate(toks):
            if x.startswith('{') or x.startswith('('): continue
            w=re.sub(r'[^א-ת]','',x)
            if w: V.append(w); pos.append(i)
        am=re.findall(r'\{G:([^}]+)\}',raw)
        def ak(a):
            v=sum({'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100}.get(c,0) for c in a[:-1]); return v*2+(a[-1]==':')
        S=sef(mk,ak(am[0]),ak(am[-1]))
        sm=difflib.SequenceMatcher(None,V,S,autojunk=False)
        for op,a1,a2,b1,b2 in sm.get_opcodes():
            if op in('delete','replace') and (a2-a1)-(b2-b1)>=3:
                print(f.split('/')[-2],op,'V:',' '.join(V[a1:a2])[:150],'| S:',' '.join(S[b1:b2])[:80])
