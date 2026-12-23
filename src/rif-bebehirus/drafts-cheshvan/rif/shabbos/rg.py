import re,sys
sys.path.insert(0,'/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad')
from strip import strip
f=sys.argv[1]
c=strip(open('/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad/rmb_'+f+'.txt').read())
chs=re.split(r'\nפרק (\S+)\n',c)
for i in range(1,len(chs),2):
    for m in re.finditer(r'\((\S{1,3})\) (.*?)(?=\(\S{1,3}\) |$)',chs[i+1],re.S):
        for k in sys.argv[2:]:
            if k in m.group(2):
                print(chs[i],m.group(1),'::',m.group(2).strip()[:int(__import__("os").environ.get("W","350"))]);print();break
