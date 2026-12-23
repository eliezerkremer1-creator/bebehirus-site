import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
L=open(S+'/rifall/ריף שבת.txt',encoding='utf-8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
# include preceding h2 header
for i in range(a-1,b):
    t=L[i]
    t=re.sub(r'<i data-commentator[^>]*></i>','',t)
    t=re.sub(r'<sup[^>]*>\*</sup>','',t)
    print(t)
