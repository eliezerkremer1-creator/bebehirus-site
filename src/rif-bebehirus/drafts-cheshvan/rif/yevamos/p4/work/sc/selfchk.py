import re,sys,difflib,glob,os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
def norm_words(t):
    t=t.replace("''",'"').replace('״','"').replace('׳',"'")
    t=re.sub(r'[֑-ׇ]','',t)
    t=re.sub(r'[^א-ת"\' ]',' ',t)
    return [w.strip('"\'') for w in t.split() if w.strip('"\'')]
p=int(sys.argv[1]); d=f'/home/claude/rif/yevamos/p{p}'
txt=open(f'{d}/rif{p}.txt').read().split('\n')
rashi=[];hag=[];body=[]
for l in txt:
    if l.startswith('%'): hag.append(l[1:]); continue
    if l.startswith('@') : continue
    if l.startswith('#'):
        if l.startswith('#הדרן'): body.append(l[1:])
        continue
    for m in re.finditer(r'<<([^|>]*)\|(.*?)>>',l): rashi.append((m.group(1),m.group(2)))
    s=re.sub(r'<<.*?>>','',l); s=re.sub(r'\^\^.*$','',s)
    s=re.sub(r'\[\[[^|\]]*\|([^\]]*)\]\]',r'\1',s); s=re.sub(r'\{[^}]*\}','',s)
    s=s.replace('**','').lstrip('!')
    body.append(s)
raw=open(f'{d}/raw.txt').read()
raw=re.sub(r'^\d+ ','',raw,flags=re.M); raw=re.sub(r'<i data-commentator.*?</i>','',raw); raw=re.sub(r'<sup.*?</sup>','',raw)
raw=re.sub(r'<[^>]+>',' ',raw); raw=re.sub(r'\((דף|מכילתין)[^)]*\)',' ',raw)
a=norm_words(raw); b=norm_words(' '.join(body))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
print(f'== p{p} words src={len(a)} mine={len(b)}')
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': print(' ',op,'SRC:',' '.join(a[max(i1-2,0):i2+2]),'| MINE:',' '.join(b[max(j1-2,0):j2+2]))
# rashi
R={}
for f in glob.glob(S+'/rashi_all/*.txt'):
    R[os.path.basename(f)]=re.sub(r'<[^>]+>','',open(f).read()).replace("''",'"')
bad=0
for dh,t in rashi:
    t2=t.replace("''",'"')
    if not any(t2 in v for v in R.values()): bad+=1; print('  RASHI NOT FOUND:',dh,'|',t[:80])
print('  rashi notes',len(rashi),'bad',bad)
SRC=[open(f).read() for f in glob.glob(S+'/sa_*.txt')+glob.glob(S+'/rmb_all/*.txt')]
NK=lambda x:re.sub(r' +([:.,)])',r'\1',re.sub(r'\s+',' ',re.sub(r'[\u0591-\u05C7]','',x)))
SRC=[NK(re.sub(r'<[^>]+>','',x)).replace("''",'"') for x in SRC]
for h in hag:
    t=NK(h.split('|')[0]).replace("''",'"')
    ok=any(t in x for x in SRC)
    if not ok:
        # try segment-wise (allow lashon split by ... )
        segs=[s.strip() for s in re.split(r'\.\.\.|…',t) if s.strip()]
        ok=all(any(s in x for x in SRC) for s in segs)
    print('  HAGAHA', 'OK ' if ok else 'NOT FOUND', h.split('|')[1][:70])
