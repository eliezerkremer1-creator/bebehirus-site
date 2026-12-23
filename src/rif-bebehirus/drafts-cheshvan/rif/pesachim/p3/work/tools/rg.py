import re,glob,sys
seen=set()
k=sys.argv[1]; F=sys.argv[2] if len(sys.argv)>2 else '*'
for f in glob.glob('/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rmb_all/'+F+'.txt'):
    t=re.sub(r'[֑-ׇ]','',open(f).read()); t=re.sub(r'<[^>]+>','',t)
    cur=''
    for ln in t.split('\n'):
        m=re.match(r'פרק (\S+)$',ln.strip())
        if m: cur=m.group(1)
        for mm in re.finditer(k,ln):
            h=re.findall(r'\((\S{1,3})\) ',ln[:mm.start()+1])
            key=(f,cur,h[-1] if h else "")
            if key in seen: continue
            seen.add(key)
            print(f.split('/')[-1][:-4],cur,h[-1] if h else '', '::',ln[max(0,mm.start()-120):mm.end()+120])
