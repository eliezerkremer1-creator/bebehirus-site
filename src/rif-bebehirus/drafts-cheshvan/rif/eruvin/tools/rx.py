import re,sys
# rx.py from_daf to_daf out   (daf like "מא - ב")
R=open("/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rashi_eruvin.txt",encoding="utf-8").read().split("\n")
a,b,out=sys.argv[1],sys.argv[2],sys.argv[3]
on=False;daf=None;res=[]
for ln in R:
    m=re.match(r"<h3>דף (.*)</h3>",ln)
    if m:
        daf=m.group(1)
        if daf==a: on=True
        if on and res and prev==b: on=False
        prev=daf; continue
    if not on or ln.startswith("<h"): continue
    for dh,tx in re.findall(r"<b>(.*?)</b>\.?\s*(.*?)(?=\s*<b>|$)",ln):
        res.append(f"{daf} | {dh} | {tx}")
open(out,'w',encoding='utf-8').write("\n".join(f"{i+1} | {r}" for i,r in enumerate(res)))
print(len(res))
