import sys
sys.path.insert(0,'/home/claude/rif/pesachim/p3/work/tools')
import rm
# usage: rd.py "חמץ ומצה" א ב  -> full perakim
R=rm.load(sys.argv[1])
for p in sys.argv[2:]:
    for (c,h),tx in R.items():
        if c==p: print(f'[{sys.argv[1]} {c},{h}] {tx}\n')
