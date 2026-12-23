import json, re, unicodedata as u, sys
D='/home/claude/siddur/'
N=lambda s: u.normalize('NFD', s)
IGN=set('\u05bd\u05c0,.:;!?"\'׳״()[]') 
def norm_map(s):
    out=[]; idx=[]
    for i,ch in enumerate(s):
        if ch in IGN: continue
        if ch in '\u05be-–': ch=' '
        if ch==' ' and out and out[-1]==' ': continue
        out.append(ch); idx.append(i)
    return ''.join(out), idx
def norm(s): return norm_map(N(s))[0].strip()
lines=[l for l in open(D+'ae/notapplied.txt').read().split('\n') if l.startswith('NOT APPLIED')]
secs={}
def L(s):
    if s not in secs: secs[s]=json.load(open(f'{D}sec{s}.json'))
    return secs[s]
ok=0; fail=[]
for l in lines:
    m=re.match(r'NOT APPLIED sec(\d+):(\d+) p\.\S+: (.*) -> (.*)$', l)
    if not m: fail.append(l); continue
    s,i,old,new=int(m[1]),int(m[2]),N(m[3]).strip(),N(m[4]).strip()
    if '…' in old or '...' in old or re.search('[A-Za-z]',old+new): fail.append(l); continue
    S=L(s); on=norm(old); nn=norm(new)
    if not on: fail.append(l); continue
    done=False
    order=list(range(max(0,i-4),min(len(S),i+5)))+list(range(len(S)))
    for k in order:
        it=S[k]
        if not isinstance(it[1],str) or it[0] in ('note','h','title'): continue
        x=N(it[1]); xn,idx=norm_map(x)
        if nn in xn and on not in xn: done='already'; break
        p=xn.find(on)
        if p>=0 and xn.find(on,p+1)<0:
            a=idx[p]; b=idx[p+len(on)-1]+1
            # keep trailing punctuation of original if new lacks it
            S[k][1]=x[:a]+new.rstrip(',.:; ')+x[b:]; done=True; break
    if done: ok+=1
    else: fail.append(l)
for s,S in secs.items(): json.dump(S,open(f'{D}sec{s}.json','w'),ensure_ascii=False)
open(D+'ae/notapplied2.txt','w').write('\n'.join(fail))
print('fuzzy applied',ok,'still not',len(fail))
