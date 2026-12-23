import sys
from lib import rm
R=rm(sys.argv[1])
for c in sys.argv[2:]:
    for (a,b),t in R.items():
        if a==c: print(f'[{a},{b}] {t}')
    print()
