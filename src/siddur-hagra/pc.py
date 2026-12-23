import json,re,sys
fn,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
S=json.load(open(fn))
for i in range(a,min(b,len(S))):
    t,x=S[i]
    if not isinstance(x,str): continue
    if t in('t','small','big','pasuk'): print(i,re.sub('[֑-ׇ]','',x))
    elif t in('h','title'): print(i,'##',x[:60])
    else: print(i,'(',x[:70],')')
