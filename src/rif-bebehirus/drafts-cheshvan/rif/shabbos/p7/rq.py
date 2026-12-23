import sys,re
f=sys.argv[1]
L=open(f,encoding='utf-8').read().split('\n')
for kw in sys.argv[2:]:
    for i,l in enumerate(L,1):
        if ' | ' not in l: continue
        d,t=l.split(' | ',1)
        dh=t.split('.',1)[0]
        if re.search(kw,dh): print(i,d[3:],'|',t[:230])
