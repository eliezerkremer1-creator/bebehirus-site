import sys
fx,f=sys.argv[1],sys.argv[2]
t=open(f,encoding='utf-8').read()
ok=0
for ln in open(fx,encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=ln.split('\t')
    if len(p)<2: print('BADLINE',ln); continue
    a,b=p[0],p[1]
    if a==b: continue
    c=t.count(a)
    if c!=1: print('NOMATCH(%d)'%c, a,'=>',b,'|',p[2] if len(p)>2 else ''); continue
    t=t.replace(a,b); ok+=1; print('APPLIED',a,'=>',b)
open(f,'w',encoding='utf-8').write(t)
print('applied',ok)
