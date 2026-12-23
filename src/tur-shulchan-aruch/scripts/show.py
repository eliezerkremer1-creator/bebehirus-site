import re,sys
def sim(fn,a,b,keep=False):
    L=open(fn).read().split('\n'); idx=[i for i,l in enumerate(L) if re.match(r'<h[234]>סימן ',l)]
    for k in range(a,b+1):
        i=idx[k-1]; j=idx[k]
        t='\n'.join(L[i:j]); t=re.sub(r'<i [^>]*></i>','',t); t=re.sub(r'<small>','{',t); t=re.sub(r'</small>','}',t); t=re.sub(r'<br>','\n',t); t=re.sub(r'<[^>]+>','',t)
        print(t.strip()); print('-----')
which,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
sim({'tur':'טור.txt','sa':'שולחן ערוך, אורח חיים.txt'}[which],a,b)
