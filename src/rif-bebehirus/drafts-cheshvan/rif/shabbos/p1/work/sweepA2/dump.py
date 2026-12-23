import re,sys,os
sys.path.insert(0,'/home/claude/rif/shabbos/p1/work/sweepA')
from salib import seif
rows=[l.rstrip('\n').split('\t') for l in open('/home/claude/rif/sweep/shabbosA.tsv')]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for n,r in enumerate(rows,1):
    if not(lo<=n<=hi): continue
    f,ln,sf,fl=r[0],int(r[1].split()[1]),r[2],r[3]
    p='/home/claude/rif/'+f
    if os.path.exists(p+'.pre_sweepA'): p+='.pre_sweepA'
    L=open(p).read().split('\n')
    fn,k=sf.split()
    print(f'##### {n} {f}:{ln} {sf} {fl}')
    for i in range(max(0,ln-3),min(len(L),ln+2)):
        print(('>> ' if i==ln-1 else '   ')+re.sub(r'<<[^|]*\|[^>]*>>','',L[i])[:500])
    print('SEIF:',re.sub(r'\s+',' ',seif(fn,k))[:1800]); print()
