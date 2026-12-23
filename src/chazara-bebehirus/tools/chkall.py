#!/usr/bin/env python3
"""chkall.py bk... : every chunks/oNN.txt must keep exactly the Hebrew letters, digits-free markers {..} and (refs) of cNN.txt.
Agent-added references ⟦..⟧ are ignored. Prints 'bad N missing M'."""
import sys, re, glob, os
def norm(s):
    s = re.sub(r'⟦[^⟧]*⟧', '', s)
    marks = re.findall(r'\{[^}]*\}|\([^)]*\)', s)
    marks = [m if m.startswith('{') else '(' + re.sub(r'[^א-ת{}]', '', m) + ')' for m in marks]
    letters = re.sub(r'[^א-ת]', '', re.sub(r'\{[^}]*\}|\([^)]*\)', '', s))
    return letters, marks
bad = miss = 0
for bk in sys.argv[1:]:
    for c in sorted(glob.glob(f'{bk}/chunks/c*.txt')):
        o = os.path.join(os.path.dirname(c), 'o' + os.path.basename(c)[1:])
        if not os.path.exists(o):
            miss += 1; print('MISSING', o); continue
        a, b = norm(open(c, encoding='utf-8').read()), norm(open(o, encoding='utf-8').read())
        if a != b:
            bad += 1
            if a[1] != b[1]: print('MARKERS', o, set(a[1]) ^ set(b[1]))
            if a[0] != b[0]:
                i = next((k for k in range(min(len(a[0]), len(b[0]))) if a[0][k] != b[0][k]), min(len(a[0]), len(b[0])))
                print('LETTERS', o, 'at', i, a[0][max(0, i-15):i+15], '|', b[0][max(0, i-15):i+15])
print('bad', bad, 'missing', miss)
