# apply AE findings: lines "secN:idx | AE p.X | OURS: ... | AE: ... | WORD|NIKUD"
import json,re,sys,unicodedata as u
N=lambda s:u.normalize('NFD',s)
MT='\u05bd'
def rx(old):
    o=N(old).replace(MT,'').strip(); out=''
    for ch in o:
        if ch in ' \u05be': out+='[ \u05be]+'
        elif ch in ',.:;': out+=re.escape(ch)+'?'
        else: out+=re.escape(ch)+MT+'?'
    return re.compile(out)
SKIPT=('note','h','title')
def run(files,dry=False,filt=False):
    S={}; ok=bad=0; log=[]
    for fn in files:
        for ln in open(fn,encoding='utf8'):
            m=re.match(r'\s*sec(\d+):(\d+)[^|]*\|\s*AE p\.?\s*(\d+)[^|]*\|\s*OURS:\s*(.*?)\s*\|\s*AE:\s*(.*?)\s*\|\s*(WORD|NIKUD)',ln)
            if not m or 'UNCLEAR' in ln: continue
            s,i,p,a,b,k=m.groups(); s=int(s); i=int(i)
            cw=lambda z: len(re.sub('[\u0591-\u05c7,.:;]','',N(z)).replace('\u05be',' ').split())
            if k=='NIKUD' and cw(a)!=cw(b): continue
            if filt and (re.search(r'[A-Za-z]',a+b) or '…' in a+b or b.strip().startswith('(') or '...' in a+b): continue
            if s not in S: S[s]=json.load(open(f'/home/claude/siddur/sec{s}.json'))
            L=S[s]; hit=False
            near=[x for x in [i]+list(range(max(0,i-3),min(len(L),i+4))) if x<len(L)]
            r0=rx(a); allm=[x for x in range(len(L)) if isinstance(L[x][1],str) and r0.search(L[x][1])]
            if not any(x in allm for x in near) and len(allm)==1: near=allm
            for j in near:
                t=L[j][1]
                if isinstance(t,str) and not (filt and L[j][0] in SKIPT):
                    r=rx(a)
                    if len(N(b))>len(N(a)) and rx(b).search(t): hit=True; break
                    if r.search(t):
                        L[j][1]=r.sub(lambda _:N(b),t,count=1); hit=True; break
            if hit: ok+=1
            else: bad+=1; log.append(f'NOT APPLIED sec{s}:{i} p.{p}: {a} -> {b}')
    if not dry:
        for s,L in S.items(): json.dump(L,open(f'/home/claude/siddur/sec{s}.json','w'),ensure_ascii=False)
    return ok,bad,log
if __name__=='__main__':
    ok,bad,log=run([a for a in sys.argv[1:] if not a.startswith('--')],dry='--dry' in sys.argv)
    print('applied',ok,'not applied',bad); print('\n'.join(log))
