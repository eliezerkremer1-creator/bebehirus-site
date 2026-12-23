import sys
from lib import sa
S=sa(sys.argv[1])
for s in sys.argv[2:]:
    for (a,b),t in S.items():
        if a==s: print(f'[{a}:{b}] {t}')
    print()
