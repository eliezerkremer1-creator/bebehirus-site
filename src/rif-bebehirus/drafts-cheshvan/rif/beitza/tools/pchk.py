import re,sys
sys.path.insert(0,sys.argv[2] if len(sys.argv)>2 else '.')
from pasuk import lookup, norm
t=open(sys.argv[1]).read()
for ref,plain in re.findall(r'\[\[(.+?)\|(.+?)\]\]',t):
    v=lookup(ref,plain)
    if not v: print('NOTFOUND',ref,plain); continue
    a=[norm(w).strip() for w in plain.replace("'","").split() if norm(w).strip()]
    b=[norm(w).strip() for w in v.replace('־',' ').split() if norm(w).strip()]
    b=['ה' if x in('ה','יהוה') else x for x in b]
    bad=[(x,y) for x,y in zip(a,b) if x[0]!=y[0] and not (x=='ה')]
    if len(a)!=len(b) or bad: print('DIFF',ref,'|',plain,'|',v)
