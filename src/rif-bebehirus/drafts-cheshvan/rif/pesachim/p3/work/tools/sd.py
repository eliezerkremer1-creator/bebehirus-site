import sys
sys.path.insert(0,'/home/claude/rif/pesachim/p3/work/tools')
import sx
# usage: sd.py oc 442 [444 ...]  -> full seifim
ch=sys.argv[1]; S=sx.load(ch)
for s in sys.argv[2:]:
    for (a,b),tx in S.items():
        if a==s: print(f'[{ch} {a}:{b}] {tx}\n')
