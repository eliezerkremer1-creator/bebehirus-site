import re,sys
F=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
L=open(F,encoding='utf-8').read().split('\n')
for i in range(a,b+1):
    s=L[i-1]
    s=re.sub(r'<i data-commentator[^>]*></i>','',s)
    s=re.sub(r'<sup[^>]*>\*</sup>','',s)
    print(i,s)
