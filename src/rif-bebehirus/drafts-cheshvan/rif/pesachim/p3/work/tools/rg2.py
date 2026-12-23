import sys
sys.path.insert(0,'/home/claude/rif/pesachim/p3/work/tools')
import rsx
# usage: rg2.py masechet daf#i ...
m=sys.argv[1]; D=rsx.load(m)
for k in sys.argv[2:]:
    a,i=k.split('#'); dh,tx=D[a][int(i)]; print(f'{k} <<{dh}|{tx}>>')
