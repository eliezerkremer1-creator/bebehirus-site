#!/usr/bin/env python3
# fixoff.py N : rebuild perek N with p9 build2 (footnote-policy block + '!' column breaks); while notes are off-page,
# prefix '!' to the source line holding the first off-page marker, rebuild. Then assemble.
import re, subprocess, sys, ast
N = sys.argv[1]; R = '/home/claude/rif'; D = f'{R}/p{N}'; src = f'{D}/rif{N}.txt'
title = open(f'{R}/p2/work_rr/title{N}.txt', encoding='utf-8').read().strip()
def build():
    p = subprocess.run(['python3', f'{R}/p9/build2.py', f'rif{N}.txt', 'body.pdf'], cwd=D, capture_output=True, text=True,
                       env={**__import__('os').environ, 'RIF_TITLE': title})
    out = p.stdout + p.stderr
    m = re.search(r'^OFFPAGE (.*)$', out, re.M)
    if not m: print(out[-2000:]); sys.exit('build failed')
    if 'PASUK NOT FOUND' in out: print('PASUK NOT FOUND!')
    return ast.literal_eval(m.group(1))
def line_of(n):
    L = open(src, encoding='utf-8').read().split('\n'); k = 0
    for i, l in enumerate(L):
        if not l.strip() or l[0] in '%@&': continue
        k += len(re.findall(r'(?:<<.*?>>)+', l))
        if k >= n: return i
for it in range(8):
    bad = build(); print('iter', it, bad, flush=True)
    if not bad: break
    c = min(int(re.sub(r'\D', '', b[0])) for b in bad if b[0].startswith('c'))
    L = open(src, encoding='utf-8').read().split('\n'); i = line_of(c)
    while L[i].startswith('!') and i > 0: i -= 1
    while L[i][:1] in '%@&#' or not L[i].strip(): i -= 1
    print(' break before line', i + 1, L[i][:60], flush=True)
    L[i] = '!' + L[i]; open(src, 'w', encoding='utf-8').write('\n'.join(L))
r = subprocess.run([f'{R}/assemble.sh', '.', f'rif_berachos_perek{N}.pdf'], cwd=D, capture_output=True, text=True)
print('assemble', r.returncode, r.stdout[-300:], r.stderr[-300:])
