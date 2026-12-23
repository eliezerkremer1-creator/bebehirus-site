import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
t=open(S+'/sa_oc.txt',encoding='utf-8').read()
sim=re.split(r'<h2>סימן ([^<]*)</h2>',t)
D={sim[i].strip():sim[i+1] for i in range(1,len(sim),2)}
for a in sys.argv[1:]:
    print('=== סימן',a); print(re.sub(r'<[^>]+>','',D[a]).strip()); print()
