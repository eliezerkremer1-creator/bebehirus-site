#!/usr/bin/env python3
# ins.py FILE ANCHOR CHELEK SIMAN SEIF REF [PREFIX_SKIP]
#  inserts '%<exact seif text>|REF' after the unique line containing ANCHOR (after any hagahot already there)
#  CHELEK: oc/yd/eh/cm or rmb:<hilchos>
import sys, subprocess
S = '/tmp/claude-0/-home-claude/ca32e932-7689-5742-a9d3-0581d001dc3a/scratchpad'
fn, anchor, chel, sim, seif, ref = sys.argv[1:7]
if chel.startswith('rmb:'):
    txt = subprocess.check_output(['python3', S + '/hg.py', 'rmb', chel[4:], sim, seif], text=True).strip()
else:
    txt = subprocess.check_output(['python3', S + '/hg.py', chel, sim, seif], text=True).strip()
if len(sys.argv) > 7 and sys.argv[7]:
    start = sys.argv[7]
    i = txt.find(start); assert i >= 0, 'start not found'; txt = txt[i:]
if len(sys.argv) > 8 and sys.argv[8]:
    end = sys.argv[8]
    i = txt.find(end); assert i >= 0, 'end not found'; txt = txt[:i + len(end)]
L = open(fn, encoding='utf-8').read().split('\n')
idx = [i for i, l in enumerate(L) if anchor in l and not l.startswith('%')]
assert len(idx) == 1, ('anchor matches', idx)
j = idx[0] + 1
while j < len(L) and L[j].startswith('%'): j += 1
new = '%' + txt + '|' + ref
if any(l == new for l in L): print('already present'); sys.exit()
L.insert(j, new)
open(fn, 'w', encoding='utf-8').write('\n'.join(L))
print('inserted at line', j + 1, ':', new[:120])
