import sys,re
# usage: s.py file pattern [context chars]
f=sys.argv[1]; pat=sys.argv[2]; ctx=int(sys.argv[3]) if len(sys.argv)>3 else 200
t=open('src/'+f+'.plain').read()
lines=t.split('\n')
# find with page tracking
page=''
for i,l in enumerate(lines):
    if re.match(r'^(דף|פרק|הלכה|סימן) ',l) or re.match(r'^(דף \S+|פרק \S+)$',l): page=l
    for m in re.finditer(pat,l):
        s=max(0,m.start()-ctx); print('['+page+'] L%d: ...'%i+l[s:m.end()+ctx]+'...'); print()
