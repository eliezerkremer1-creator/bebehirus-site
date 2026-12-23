# ap.py FILE SPEC.py  ; SPEC defines E=[(old,new),...] each old must occur exactly once
import sys
F,S=sys.argv[1],sys.argv[2]
s=open(F,encoding='utf-8').read(); ns={}; exec(open(S,encoding='utf-8').read(),ns)
for o,n in ns['E']:
    c=s.count(o)
    if c!=1: sys.exit('COUNT %d: %r'%(c,o[:80]))
    s=s.replace(o,n)
open(F,'w',encoding='utf-8').write(s); print('applied',len(ns['E']))
