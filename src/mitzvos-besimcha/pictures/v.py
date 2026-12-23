import sys,re
# usage: v.py file pattern [ctx]  -> prints vocalized context of matches (pattern matched on plain text)
f=sys.argv[1]; pat=sys.argv[2]; ctx=int(sys.argv[3]) if len(sys.argv)>3 else 150
T=open('src/'+f+'.txt').read().split('\n')
page=''
for i,l in enumerate(T):
    pl=[];idx=[]
    for j,c in enumerate(l):
        if '\u0591'<=c<='\u05C7' and c!='\u05BE': continue
        pl.append(' ' if c=='\u05BE' else c); idx.append(j)
    p=''.join(pl)
    if re.match(r'^(דף|פרק|סימן|הלכה) \S+\s*$',p.strip()) or re.match(r'^(דף|פרק|סימן) ',p) and len(p)<20: page=p.strip()
    for m in re.finditer(pat,p):
        s=max(0,m.start()-ctx); e=min(len(p),m.end()+ctx)
        vs=idx[s]; ve=idx[e-1]+1 if e<=len(idx) else len(l)
        while ve<len(l) and '֑'<=l[ve]<='ׇ': ve+=1
        print('[%s] L%d: %s\n'%(page,i,l[vs:ve]))
