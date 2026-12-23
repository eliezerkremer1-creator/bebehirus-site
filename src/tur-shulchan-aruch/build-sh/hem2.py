import re
exec(open("/tmp/kind.py").read())
files=[l.strip() for i in range(1,11) for l in open(f'/home/claude/tur/tmp/src_{i}.txt') if l.strip()]
n=0
for f in files:
    L=open(f).read().split('\n'); hist=[]
    for i,l in enumerate(L):
        if l.startswith('#T'): hist=[]
        if not l.startswith('L ') or ' @@ ' not in l: continue
        body,ref=l.split(' @@ ',1); k=kind_of(ref); first=ref.split(';')[0]; rest=ref[len(first):]
        if k[0]=='H' and not k[2].strip().startswith('שם') and hist:
            prev=hist[-1]
            src=[h for h in reversed(hist) if h[1]==k[1] and h[0]=='S']
            if prev[1]!=k[1] and src and src[0][2]==k[2].split(';')[0].strip():
                newfirst=re.sub(r',\s*.*$','',first)
                L[i]=body+' @@ '+newfirst+rest; n+=1
        hist.append(k)
    open(f,'w').write('\n'.join(L))
print('reverted to plain המשך:',n)
