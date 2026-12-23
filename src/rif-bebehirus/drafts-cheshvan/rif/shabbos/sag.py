import re,sys
t=open('/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/sa_oc.txt').read()
sim=re.split(r'<h2>(סימן [^<]*)</h2>',t)
for i in range(1,len(sim),2):
    name=sim[i].split()[1]
    body=re.sub(r'<[^>]+>','',sim[i+1])
    for m in re.finditer(r'\((\S{1,3})\)(.*?)(?=\(\S{1,3}\)|$)',body,re.S):
        for k in sys.argv[1:]:
            if k in m.group(2):
                print(name,m.group(1),'::',m.group(2).strip()[:300]);print();break
