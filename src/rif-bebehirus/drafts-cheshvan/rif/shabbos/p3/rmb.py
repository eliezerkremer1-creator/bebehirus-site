import re,sys
S='/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
sys.path.insert(0,S)
from strip import strip
c=strip(open(S+'/rmb_'+sys.argv[1]+'.txt',encoding='utf-8').read())
chs=re.split(r'\nפרק (\S+)\n',c)
H={}
for i in range(1,len(chs),2):
    for m in re.finditer(r'\(([א-ת]{1,3})\)\s(.*?)(?=\([א-ת]{1,3}\)\s|$)',chs[i+1],re.S):
        H[(chs[i],m.group(1))]=re.sub(r'\s+',' ',m.group(2)).strip()
mode=sys.argv[2]
if mode=='g':
    for k in sys.argv[3:]:
        for (p,h),t in H.items():
            if k in t:
                i=t.index(k); print(p,h,k,'::',t[max(0,i-70):i+90])
else:
    for a in sys.argv[2:]:
        p,h=a.split(':'); print(a,'::',H.get((p,h)));print()
