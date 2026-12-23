import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
F={'אה"ע':'sa_אבן העזר.txt','יו"ד':'sa_yd.txt','חו"מ':'sa_חושן משפט.txt'}
TX={k:open(S+'/'+v).read() for k,v in F.items()}
def heb(n):
    n=n.replace('"','').replace("'",'')
    v={'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400}
    return sum(v[c] for c in n)
def tohe(n):
    out='';
    for val,c in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=val: out+=c; n-=val
    return out.replace('יה','טו').replace('יו','טז')
cache={}
def seif(ch,sim,se):
    t=TX[ch]
    m=re.search(r'<h2>סימן %s</h2>(.*?)(?=<h2>|\Z)'%tohe(sim),t,re.S)
    if not m: return None
    for p in re.split(r'(?m)^\((?=[א-ת]+\) )',m.group(1)):
        if p.startswith(tohe(se)+') '):
            return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',p))
YO=re.compile(r'(וי"א|ויש אומרים|יש אומרים|י"א|ויש מי שאומר|יש מי שאומר|יש חולקין|ויש חולקין|יש מחמירין|יש מקילין|ויש מחמירין|ויש מקילין|ויש מי שאוסר|ויש מי שמתיר|ויש מי שחולק|ויש מי שמחמיר|ויש מי שמקיל|יש מי שאוסר)')
p=int(sys.argv[1]); L=open(f'/home/claude/rif/yevamos/p{p}/rif{p}.txt').read().split('\n')
for i,l in enumerate(L):
    if '^^' not in l: continue
    ref=l.split('^^',1)[1]
    hg=' '.join(x for x in L[i+1:i+4] if x.startswith('%'))
    for part in ref.split('·'):
        m=re.match(r'\s*שו"ע(?: ורמ"א)? (אה"ע|יו"ד|חו"מ) (\S+) (.+)',part.strip())
        if not m: continue
        ch=m.group(1); items=[]; cur=None
        for it in (m.group(2)+' '+m.group(3)).split(','):
            w=it.split()
            if len(w)>=2: cur=heb(w[0]); items.append((cur,w[1]))
            elif len(w)==1: items.append((cur,w[0]))
        for sim,se in items:
            rng=se.split('-')
            try: a=heb(rng[0]); b=heb(rng[-1])
            except KeyError: continue
            for s in range(a,b+1):
                t=seif(ch,sim,s)
                if t is None: print('  MISSING SEIF',p,i+1,ch,sim,s); continue
                hits=[mm.start() for mm in YO.finditer(t)]
                if hits:
                    tag='HAS-HAGAHA' if hg else 'NO-HAGAHA'
                    print(f'p{p} L{i+1} {ch} {sim}:{s} [{tag}]')
                    for h in hits: print('     ...',t[max(0,h-60):h+160])
