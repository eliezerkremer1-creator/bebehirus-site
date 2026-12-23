import re,sys,glob,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
def cl(t):
    t=re.sub(r'<[^>]+>','',t); return t.replace("''",'"')
R={os.path.basename(f)[:-4]:cl(open(f,encoding='utf-8').read()) for f in glob.glob(S+'/rashi_all/*.txt')}
cur='שבת'
for n,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    for m in re.finditer(r'\{([^}]*)\}',l):
        print(f'   L{n} DAFREF {m.group(1)}')
    if re.search(r'גרסינן|דתנן|דאמרינן|תנן התם|אמרינן',l) and not '<<' in l: print(f'   L{n} CTX {l.strip()[:60]}')
    for dh,body in re.findall(r'<<(.+?)\|(.+?)>>',l):
        hits=[k for k,v in R.items() if (dh+'. '+body) in v or (dh+'.'+body) in v or (dh+' '+body) in v]
        print(f'L{n} [{dh}] -> {hits}')
