import re,sys
SP='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/'
t=open(SP+sys.argv[1]).read()
t=re.sub(r'[֑-ׇ]','',re.sub(r'<[^>]+>','',t))
for m in re.finditer(sys.argv[2],t):
    print('...',t[max(0,m.start()-int(sys.argv[3] if len(sys.argv)>3 else 200)):m.end()+int(sys.argv[4] if len(sys.argv)>4 else 400)].replace('\n',' '),'\n')
