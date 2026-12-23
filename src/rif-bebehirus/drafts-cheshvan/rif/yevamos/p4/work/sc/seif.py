import sys,re
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open('/home/claude/rif/yevamos/p4/work/sc/yoscan.py').read().split("p=int(sys.argv[1])")[0])
import sys as _s
ch={'eh':'אה"ע','yd':'יו"ד','cm':'חו"מ'}[_s.argv[1]]
for a in _s.argv[2:]:
    sim,se=map(int,a.split(':')); print('---',a); print(seif(ch,sim,se))
