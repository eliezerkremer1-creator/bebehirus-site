import re,sys
R=open("/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rashi_shabbos.txt",encoding="utf-8").read()
a,b=int(sys.argv[1]),int(sys.argv[2])
L=R.split("\n")
daf=None
for i,ln in enumerate(L[a-1:b]):
    m=re.match(r"<h3>(.*)</h3>",ln)
    if m: daf=m.group(1); continue
    if ln.startswith("<h2>"): print("=====",ln); continue
    for dh,tx in re.findall(r"<b>(.*?)</b>\.?\s*(.*?)(?=\s*<b>|$)",ln):
        print(daf,"|",dh,"|",tx)
