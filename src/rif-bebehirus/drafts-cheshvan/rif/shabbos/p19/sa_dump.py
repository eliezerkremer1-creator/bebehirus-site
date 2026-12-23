import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
t=open(S+'/sa_oc.txt',encoding='utf-8').read()
sim=re.split(r'<h2>(סימן [^<]*)</h2>',t)
D={sim[i].split()[1]:re.sub(r'<[^>]+>','',sim[i+1]) for i in range(1,len(sim),2)}
if sys.argv[1]=='-g':
    pat=sys.argv[2]
    for k,v in D.items():
        for line in v.split('\n'):
            if re.search(pat,line): print(k,'::',line[:300])
else:
    for s in sys.argv[1:]: print('=====',s); print(D[s])
