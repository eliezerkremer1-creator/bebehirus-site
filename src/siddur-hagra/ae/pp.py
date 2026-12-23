import json,sys
for a in sys.argv[1:]:
    s,r=a.split(':')
    d=json.load(open(f'/home/claude/siddur/sec{s}.json'))
    lo,hi=(r.split('-')+[None])[:2]
    lo=int(lo); hi=int(hi) if hi else lo
    for i in range(lo,hi+1):
        t,x=d[i]; xs=x if isinstance(x,str) else ' / '.join(x)
        print(f'{s}:{i} [{t}]',xs);print()
