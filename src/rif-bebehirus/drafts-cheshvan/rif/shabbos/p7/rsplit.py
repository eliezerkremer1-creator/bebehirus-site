import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
L=open(S+'/rashi_shabbos.txt',encoding='utf-8').read().split('\n')
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
o=[];daf=''
for ln in L[a-1:b]:
    m=re.match(r'<h3>(.*)</h3>',ln)
    if m: daf=m.group(1); continue
    if not ln.strip(): continue
    for d in re.split(r'(?=<b>)',ln):
        d=d.strip()
        if d: o.append(daf+' | '+re.sub(r'<[^>]+>','',d))
open(out,'w',encoding='utf-8').write('\n'.join(o)+'\n')
