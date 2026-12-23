import re,sys
from q import load,F
# usage: grep.py key regex   (key = oc/yd/eh/cm or hilchos name, or ALLR for all rambam)
import os
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
keys=[sys.argv[1]]
if keys[0]=='ALLR': keys=[f[6:-4] for f in os.listdir(S+'rmb_all') if f.startswith('הלכות')]
if keys[0]=='ALLSA': keys=list(F)
for k in keys:
    D=load(k)
    for s in D:
        for se,t in D[s].items():
            if re.search(sys.argv[2],t): print(f'[{k} {s}:{se}]',t[:int(sys.argv[3]) if len(sys.argv)>3 else 300]);print()
