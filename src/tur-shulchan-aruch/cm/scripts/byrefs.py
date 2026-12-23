import re,sys
L=open('בית יוסף.txt').read().split('\n'); idx=[i for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]
a,b=int(sys.argv[1]),int(sys.argv[2])
for k in range(a,b+1):
    t=re.sub(r'<[^>]+>',' ',' '.join(L[idx[k-1]:idx[k]]))
    print('==',k)
    seen=set()
    for m in re.finditer(r'\((?:דף )?[א-ת]{1,3}[.:]\)|\([א-ת]{1,2},? ?[א-ת]{1,2}\)',t):
        s=t[max(0,m.start()-75):m.end()].replace('\n',' ')
        key=s[-30:]
        if key in seen: continue
        seen.add(key); print('  …'+s)
