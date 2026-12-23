# usage: autofix.py <perekdir> N MAS "<name>" "<ord>" "<masechta>" n|w lat
import re,sys,subprocess,ast
D,N,MAS,NAME,ORD,MASN,V,LAT=sys.argv[1:9]
src=f'{D}/src{N}.txt'
def callmap():
    L=open(src).read().split('\n'); m={}; n=0
    for i,ln in enumerate(L):
        if ln[:1] in '%&#@': 
            continue
        for run in re.finditer(r'(?:<<[^>]*?>>)+',ln):
            n+=1; m[n]=i
    return m
for it in range(8):
    subprocess.run(['python3','/home/claude/rif/beitza/tools/expand.py',src,f'{D}/rif{N}.txt'],env={'MAS':MAS,'PATH':'/usr/bin:/bin'},check=True)
    out=subprocess.run(['/home/claude/rif/beitza/tools/make.sh',D,NAME,ORD,MASN,N,V,LAT],capture_output=True,text=True).stdout
    print(out[-600:])
    m=re.search(r'OFFPAGE (\[.*\])',out)
    bad=ast.literal_eval(m.group(1)) if m else None
    if not bad: print('CLEAN'); break
    # first offending
    bad.sort(key=lambda x:(x[1][0] if x[1] else 999, int(re.sub(r'\D','',x[0]))))
    c=bad[0][0]
    L=open(src).read().split('\n')
    if c.startswith('hm'):
        print('HAGAHA offpage',bad); break
    li=callmap()[int(c[1:])]
    # go up to start of the statement-ish: use that line
    if L[li].startswith('!'): print('already broken at',li,L[li][:50]); break
    def prev(i):
        j=i-1
        while j>=0 and L[j].startswith(('@','%')): j-=1
        return j
    steps=0
    while steps<7:
        j=prev(li)
        if j<0 or not L[j].strip(): break
        p=re.sub(r'<<.*?>>','',L[j]); p=re.sub(r'\^\^.*$','',p).rstrip()
        if L[j].startswith('#') or p.endswith(':') or not re.search(r'[.?!]["\']?$',p):
            li=j; steps+=1; continue
        break
    while L[li].startswith(('@','%')): li+=1
    if L[li].startswith('!'): print('already broken at',li,L[li][:50]); break
    L[li]='!'+L[li]; print('BREAK before line',li+1,L[li][:60])
    open(src,'w').write('\n'.join(L))
