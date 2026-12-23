"""apply.py decisions.json  -- each item: {"f":path,"li":line_index,"q":quote text exactly as inside ״״,"ref":"ספר פרק, פסוק"}
Optional "only_ref":true -> add the ref but do not vocalize (e.g. quote is not word-for-word from the pasuk)."""
import sys,json,re
sys.path.insert(0,'/home/claude/tanach'); from pes import *
RN={v:k for k,v in REFNAME.items()}
def vi_of(r):
    m=re.match(r'(.+) ([א-ת]+), ([א-ת]+)$',r.strip()); b,p,n=m.groups(); b=RN.get(b,b)
    for vi,(B,P,N,_,_) in enumerate(VERSES):
        if B==b and P==p and N==n: return vi
    raise Exception('no verse '+r)
STRIP_END=re.compile(r'(\s*(?:וגו[׳\']|וכו[׳\']|וגומר|וכולי)\s*)$')
dec=json.load(open(sys.argv[1])); byf={}
for d in dec: byf.setdefault(d['f'],[]).append(d)
log=[]
for f,ds in byf.items():
    L=open(f).read().split('\n')
    for d in ds:
        line=L[d['li']]; vi=vi_of(d['ref']); R=ref(vi)
        body,sep,refs=line.partition(' @@ ')
        tag='״'+d['q']+'״'
        if tag not in body: log.append(('MISSING',f,d['li'],d['q'])); continue
        if not d.get('only_ref'):
            q=d['q']; m=STRIP_END.search(q); tail=m.group(1) if m else ''; core=q[:len(q)-len(tail)] if tail else q
            ws=[w for w in re.split(r'[\s־]+',core) if w]
            qk=[key(w) for w in ws]
            ks=VERSES[vi][4]; pos=None
            for kf in (lambda x:x, loose):
                qq=[kf(k) for k in qk]; kk=[kf(k) for k in ks]
                for i in range(len(kk)-len(qq)+1):
                    if kk[i:i+len(qq)]==qq: pos=i;break
                if pos is not None: break
            if pos is None: log.append(('NOMATCH',f,d['li'],d['q'],R)); continue
            new='״'+voc(vi,pos,len(qq))+tail+'״'
            body=body.replace(tag,new,1)
        if R not in refs:
            refs=(refs+'; ' if refs else '')+R
        L[d['li']]=body+(' @@ '+refs if refs else '')
        log.append(('OK',f,d['li'],d['q'][:30],R))
    open(f,'w').write('\n'.join(L))
for x in log:
    if x[0]!='OK': print(*x)
print('applied',sum(1 for x in log if x[0]=='OK'),'problems',sum(1 for x in log if x[0]!='OK'))
