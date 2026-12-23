import re,sys,glob,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
def cl(t):
    t=re.sub(r'<i data-commentator[^>]*></i>','',t); t=re.sub(r'<[^>]+>','',t)
    return re.sub(r'[֑-ׇ]','',t)
RASHI={os.path.basename(f)[:-4]:cl(open(f,encoding='utf-8').read()).replace("''",'"') for f in glob.glob(S+'/rashi_all/*.txt')}
SRC=[cl(open(S+'/'+f,encoding='utf-8').read()) for f in ['sa_oc.txt','sa_yd.txt','sa_אבן העזר.txt','sa_חושן משפט.txt','tur_oc.txt']]
SRC+=[cl(open(f,encoding='utf-8').read()) for f in glob.glob(S+'/rmb_all/*.txt')]
ALL=re.sub(r'[ \t]+',' ','\n'.join(SRC))
txt=open(sys.argv[1],encoding='utf-8').read()
for n,l in enumerate(txt.split('\n'),1):
    for dh,body in re.findall(r'<<(.+?)\|(.+?)>>',l):
        hits=[k for k,v in RASHI.items() if (dh+'. '+body) in v or (dh+'.'+body) in v]
        if not hits:
            hits2=[k for k,v in RASHI.items() if body in v]
            print(f'L{n} RASHI NOT VERBATIM-PAIR [{dh}] body-found-in:{hits2[:3]} :: {body[:60]}')
        if re.search(r"(^|\s)(גמ'|מתני')",body): print(f'L{n} RASHI CONTAINS NEW DH? [{dh}] {body[:100]}')
    if l.startswith('%'):
        lash=l[1:].split('|')[0]
        segs=[re.sub(r'\s+',' ',s) for s in re.split(r' ?\.\.\. ?',lash) if s]
        if not all(s in ALL for s in segs): print(f'L{n} HAGAHA NOT VERBATIM: {lash[:80]}')
    if '**' in l and l.count('**')%2: print(f'L{n} ODD BOLD')
    # bold heuristics
    pl=re.sub(r'<<.*?>>|\^\^.*$','',l)
    for m in re.finditer(r'(?:^|[\s:,;\-\[])(?:ו|ד|כד|וכד)?(אמר|א"ר|א"ל|תנו רבנן|ת"ר|תניא|תנא|איתמר)(?=\s)',pl):
        pass
    for m in re.finditer(r'(^|[^*א-ת"\'])((?:אמר|א"ר)\s+(?:רב|רבי|ר\'|רבא|אביי|שמואל|רבה|רבן|מר|עולא|רבינא|זעירי|לוי)\b[^:,]{0,25})',pl):
        s=m.start(2)
        if not pl[max(0,s-2):s].endswith('**') and '**' not in pl[s:s+len(m.group(2))]:
            print(f'L{n} BOLD? {m.group(2)[:40]}  ||  {pl[:70]}')
