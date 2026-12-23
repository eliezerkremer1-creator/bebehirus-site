import sys,re,glob
for f in sorted(glob.glob('/home/claude/cb/lines/*/clean.txt')):
    bk=f.split('/')[-2]
    t=open(f).read()
    w=[re.sub(r'[^א-ת]','',x) for x in t.split()]
    idx=[i for i,x in enumerate(w) if x]
    ww=[w[i] for i in idx]
    i=0
    while i<len(ww):
        hit=False
        for n in range(10,3,-1):
            if i+2*n<=len(ww) and ww[i:i+n]==ww[i+n:i+2*n]:
                a=idx[i]; ws=t.split()
                print(bk, n, ' '.join(ws[max(0,a-3):idx[i+2*n-1]+3]))
                i+=2*n; hit=True; break
        if not hit: i+=1
