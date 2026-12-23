# usage: ins.py src spec out ; spec lines: anchor<TAB>tag   (anchor may end with ##n for nth occurrence)
import sys,re
s=open(sys.argv[1],encoding='utf-8').read()
err=0
for ln in open(sys.argv[2],encoding='utf-8').read().split('\n'):
    if not ln.strip() or ln.startswith('//'): continue
    a,t=ln.split('\t',1); a=a.replace('\\n','\n')
    n=1
    m=re.search(r'##(\d+)$',a)
    if m: n=int(m.group(1)); a=a[:m.start()]
    idx=-1
    for k in range(n):
        idx=s.find(a,idx+1)
        if idx<0: break
    if idx<0: print('ANCHOR NOT FOUND',a,n); err+=1; continue
    cnt=s.count(a)
    if cnt>1 and not m: print('AMBIGUOUS ANCHOR (used 1st)',a,cnt)
    p=idx+len(a)
    s=s[:p]+t+s[p:]
open(sys.argv[3],'w',encoding='utf-8').write(s)
print('ins errors',err)
