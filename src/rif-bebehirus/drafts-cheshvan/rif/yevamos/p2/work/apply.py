# apply anchored edits: each item (anchor_substring_of_line, suffix_or_newline_insert, occurrence)
import sys,re
f=sys.argv[1]; L=open(f,encoding='utf-8').read().split('\n')
def strip(x): return re.sub(r'<<[^>]*>>','',x)
def find(anc,occ=None):
    hits=[i for i,x in enumerate(L) if anc in strip(x) and not x.startswith(('%','@','#'))]
    if (occ is None and len(hits)!=1) or (occ and len(hits)<occ): raise SystemExit('ANCHOR %d %s'%(len(hits),anc))
    return hits[(occ or 1)-1]
exec(open(sys.argv[2],encoding='utf-8').read())
for it in EDITS:
    anc,ins=it[0],it[1]; occ=it[2] if len(it)>2 else None
    i=find(anc,occ)
    if ins.startswith('%'): L.insert(i+1,ins)
    elif ins.startswith('REPL:'):
        a,b=ins[5:].split('=>'); assert a in L[i],(a,L[i]); L[i]=L[i].replace(a,b,1)
    else:
        assert '^^' not in L[i], L[i]; L[i]+=ins
open(f,'w',encoding='utf-8').write('\n'.join(L)); print('ok',len(EDITS))
