import re,sys
L=open('בית יוסף.txt').read().split('\n'); idx=[i for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]
a,b,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
for k in range(a,b+1):
    t=re.sub(r'<[^>]+>',' ',' '.join(L[idx[k-1]:idx[k]])); t=re.sub(r'\s+',' ',t)
    parts=re.split(r'סעיף קטן [א-ת]+',t)
    print('==',k)
    for p in parts[1:]: print(' •',p.strip()[:n])
