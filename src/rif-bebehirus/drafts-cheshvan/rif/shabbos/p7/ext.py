import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
L=open(S+'/rifall/ריף שבת.txt',encoding='utf-8').read().split('\n')
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
res=[]
for ln in L[a-1:b]:
    ln=re.sub(r'<i data-commentator[^>]*></i>','',ln)
    ln=re.sub(r'<sup[^>]*>\*</sup>','',ln)
    res.append(ln)
open(out,'w',encoding='utf-8').write('\n'.join(res)+'\n')
