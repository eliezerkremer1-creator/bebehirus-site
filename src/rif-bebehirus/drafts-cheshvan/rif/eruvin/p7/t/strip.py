import re,sys
F="/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rifall/ריף עירובין.txt"
L=open(F,encoding="utf-8").read().split("\n")
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a-1,b):
    s=L[i]
    s=re.sub(r"<i data-commentator[^>]*></i>","",s)
    s=re.sub(r"<sup[^>]*>.*?</sup>","",s)
    if len(sys.argv)<4: s=re.sub(r"</?(b|big|small)>","",s)
    print(i+1, s)
