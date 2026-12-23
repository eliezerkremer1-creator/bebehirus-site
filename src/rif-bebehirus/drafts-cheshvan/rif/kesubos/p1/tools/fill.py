import re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
from t_lib import *
src=open(sys.argv[1],encoding='utf-8').read()
DEF='כתובות'
err=[]
def rsub(m):
    disp,mas,amud,dh,cut,nth=m.group(1),m.group(2),m.group(3),m.group(4),m.group(5),m.group(6)
    mas=mas or DEF
    L=rashi_list(mas,amud)
    c=[x for x in L if x[0]==dh]
    if not c: c=[x for x in L if x[0].startswith(dh)]
    if not c: c=[x for x in L if dh in x[0]]
    if not c:
        err.append(('NO RASHI',mas,amud,dh)); return m.group(0)
    if len(c)>1 and not nth: err.append(('AMBIG',mas,amud,dh,[x[0] for x in c]))
    a,b=c[int(nth)-1 if nth else 0]
    if cut:
        if cut not in b: err.append(('CUT',amud,dh,cut)); return m.group(0)
        b=b[:b.index(cut)+len(cut)]
    d=disp if disp else re.sub(r"^(מתני'|גמ'|גמרא)\s*",'',a)
    return '<<'+d+'|'+b+'>>'
src=re.sub(r"<<([^<>|@]*)@(?:([^:<>|]+):)?([^:<>|]+ - [אב]):([^<>|^#]+?)(?:\^([^<>|#]+))?(?:#(\d))?>>",rsub,src)
def hsub(m):
    kind,a,b,c,st,en,mm=m.group(1).split('|')
    txt = sa_seif(a,b,c) if kind=='SA' else rm_hal(a,b,c)
    if txt is None: err.append(('NOSRC',m.group(0)[:60])); return m.group(0)
    i=txt.find(st)
    j=txt.find(en,i) if i>=0 else -1
    if i<0 or j<0: err.append(('HAGAHA RANGE',m.group(0)[:80])); return m.group(0)
    return '%'+txt[i:j+len(en)]+'|'+mm
src=re.sub(r'^%%(.*)$',hsub,src,flags=re.M)
open(sys.argv[2],'w',encoding='utf-8').write(src)
for e in err: print(*e)
print('errors:',len(err))
