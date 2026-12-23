import re,sys
t=open('/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/sa_oc.txt').read()
sim=re.split(r'<h2>(סימן [^<]*)</h2>',t)
S={}
for i in range(1,len(sim),2):
    S[sim[i].split()[1]]=re.sub(r'<[^>]+>','',sim[i+1])
n=int(sys.argv[-1]) if sys.argv[-1].isdigit() else 220
for s in sys.argv[1:]:
    if s.isdigit(): continue
    for m in re.finditer(r'\((\S{1,3})\)(.*?)(?=\(\S{1,3}\)|$)',S[s],re.S):
        print(s,m.group(1),'::',m.group(2).strip()[:n])
    print('-----')
