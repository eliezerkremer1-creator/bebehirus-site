import sys,re,glob
# usage: f.py <file-substring> <regex on plain text> [ctx]
D='/tmp/claude-0/-home-claude/280f6d56-6dd8-5341-bbff-468d9ec9cbed/scratchpad/src260/'
fs=[f for f in glob.glob(D+'*.txt') if sys.argv[1] in f.split('/')[-1]]
pat=sys.argv[2]; ctx=int(sys.argv[3]) if len(sys.argv)>3 else 150
for f in fs:
  page=''
  for i,l in enumerate(open(f).read().split('\n')):
    l=re.sub(r'<[^>]*>','',l).replace('&thinsp;','').replace('&nbsp;',' ')
    pl=[];idx=[]
    for j,c in enumerate(l):
        if '֑'<=c<='ׇ' and c!='־': continue
        pl.append(' ' if c=='־' else c); idx.append(j)
    p=''.join(pl)
    if re.match(r'^(דף|פרק|סימן|הלכה|Chapter) ?\S*\s*$',p.strip()) and len(p)<25: page=p.strip()
    for m in re.finditer(pat,p):
        s=max(0,m.start()-ctx); e=min(len(p),m.end()+ctx)
        vs=idx[s]; ve=idx[e-1]+1
        while ve<len(l) and '֑'<=l[ve]<='ׇ': ve+=1
        print('%s [%s] L%d: %s\n'%(f.split('/')[-1][:25],page,i,l[vs:ve]))
