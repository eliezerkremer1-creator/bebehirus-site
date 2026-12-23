import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
L=open(S+'rifall/ריף יבמות.txt',encoding='utf-8').read().split('\n')
R={7:(327,360),8:(360,384),9:(385,395),10:(396,445),11:(446,454),12:(455,508),13:(509,595),14:(596,616),15:(617,659),16:(660,705)}
def clean(t):
    t=re.sub(r'<i data-commentator[^>]*></i>','',t)
    t=re.sub(r'<sup[^>]*>\*</sup>','',t)
    return t
for p,(a,b) in R.items():
    out=[]
    for n in range(a,b+1):
        out.append(f'{n} '+clean(L[n-1]))
    open(f'/home/claude/rif/yevamos/p{p}/raw{p}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
    print(p,sum(len(x) for x in out))
