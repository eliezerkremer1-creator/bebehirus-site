import os,re,sys,json,subprocess,ast
R='/home/claude/rif'; N=sys.argv[1]; D=f'{R}/p{N}'; SRC=f'{D}/rif{N}.txt'
TITLE=open(f'{R}/p2/work_rr/title{N}.txt',encoding='utf-8').read().strip()
def build():
    p=subprocess.run(['python3',f'{R}/p9/build2.py',f'rif{N}.txt','body.pdf'],cwd=D,capture_output=True,text=True,env={**os.environ,'RIF_TITLE':TITLE})
    m=re.search(r'^OFFPAGE (.*)$',p.stdout,re.M)
    if not m: print(p.stdout[-800:],p.stderr[-800:]); return None,None
    return ast.literal_eval(m.group(1)), json.load(open(f'{D}/layout.json'))
def cols(page):
    r=[x for x in page if x[1]>250]; l=[x for x in page if x[1]<=250]
    return r,l
def gap(page):
    r,l=cols(page)
    if not r or not l: return 0
    return max(x[2] for x in r)-max(x[2] for x in l)
def rd(): return open(SRC,encoding='utf-8').read().split('\n')
def wr(L): open(SRC,'w',encoding='utf-8').write('\n'.join(L))
off,lay=build(); print('base off',off,'pages',len(lay),flush=True)
p=0
while lay and p<len(lay)-1:
    g=gap(lay[p])
    if g<=45: p+=1; continue
    r,_=cols(lay[p]); ids=[x[0] for x in sorted(r,key=lambda x:x[2])]
    base=rd(); best=None
    for k in range(1,min(8,len(ids))):
        i=ids[-k]
        if base[i].startswith('!') or base[i].startswith('#'): continue
        L=list(base); L[i]='!'+L[i]; wr(L)
        o,ly=build()
        if o is None: continue
        ng=gap(ly[p]) if p<len(ly) else 99
        print(f'page {p+1} gap {g} k={k} line {i+1} -> gap {ng} off {len(o)} pages {len(ly)}',flush=True)
        if o==[] and len(ly)<=len(lay) and ng<g and (best is None or ng<best[0]):
            best=(ng,L,o,ly)
        if o==[] and ng<=45 and len(ly)<=len(lay): break
    if best: wr(best[1]); off,lay=best[2],best[3]; print(f'page {p+1}: accepted gap {best[0]}',flush=True)
    else: wr(base); print(f'page {p+1}: no improvement',flush=True)
    p+=1
off,lay=build()
print('final off',off,'gaps',[(i+1,gap(pg)) for i,pg in enumerate(lay[:-1]) if gap(pg)>45],flush=True)
subprocess.run([f'{R}/assemble.sh','.',f'rif_berachos_perek{N}.pdf'],cwd=D)
