"""usage: ins.py FILE  (reads JSON list from stdin: [[anchor_substring, hagaha_line, srcfile_key], ...])
Inserts hagaha_line after the unique line containing anchor_substring.
Verifies the lashon (part before |) is a verbatim substring of the cleaned source text (if src key given)."""
import sys,json,re,os
sys.path.insert(0,os.path.dirname(__file__))
_a=sys.argv; sys.argv=[_a[0]]
import q
sys.argv=_a
def src_text(key):
    if key in q.fm: return q.cl(q.load(q.fm[key]))
    return q.cl(q.load('rmb_all/הלכות '+key+'.txt'))
f=sys.argv[1]
L=open(f,encoding='utf-8').read().split('\n')
items=json.load(sys.stdin)
for anchor,hag,key in items:
    lash=hag[1:].split('|')[0]
    if key and '…' in lash:
        st,en=lash.split('…'); t=src_text(key)
        a=t.find(st)
        if a<0 or t.find(st,a+1)>=0: print('START not unique/found:',st[:60]); sys.exit(1)
        b=t.find(en,a)
        if b<0: print('END not found'); sys.exit(1)
        ex=t[a:b+len(en)].replace('\n',' ')
        hag='%'+ex+'|'+hag.split('|',1)[1]; lash=ex
    if key:
        t=re.sub(r'\s+',' ',src_text(key));
        if re.sub(r'\s+',' ',lash) not in t: print('NOT VERBATIM:',lash[:80]); sys.exit(1)
    idx=[i for i,l in enumerate(L) if anchor in l and not l.startswith('%')]
    if len(idx)!=1: print('ANCHOR',anchor,'matches',len(idx)); sys.exit(1)
    i=idx[0]
    # skip existing hagahot right after
    j=i+1
    while j<len(L) and L[j].startswith('%'): j+=1
    if hag in L[i+1:j]: print('already present'); continue
    L.insert(j,hag); print('inserted after',i+1,':',L[i][:60])
open(f,'w',encoding='utf-8').write('\n'.join(L))
