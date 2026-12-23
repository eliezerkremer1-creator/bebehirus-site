import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
sys.path.insert(0,S)
from strip import strip
f=sys.argv[1]; pat=sys.argv[2]
c=strip(open(S+'/rmb_'+f+'.txt',encoding='utf-8').read())
chs=re.split(r'\nפרק (\S+)\n',c)
for i in range(1,len(chs),2):
    for m in re.finditer(r'\((\S{1,3})\) (.*?)(?=\(\S{1,3}\) |$)',chs[i+1],re.S):
        if re.search(pat,m.group(2)): print(chs[i],m.group(1),'::',m.group(2)[:350].replace('\n',' '))
