#!/usr/bin/env python3
"""chunkit.py bk... : split bk/clean.txt into bk/chunks/cNN.txt (~1300 words, cut after a word ending in ':')."""
import sys, os
for bk in sys.argv[1:]:
    w = open(f'{bk}/clean.txt', encoding='utf-8').read().split()
    os.makedirs(f'{bk}/chunks', exist_ok=True)
    ch, cur = [], []
    for i, x in enumerate(w):
        cur.append(x)
        if len(cur) >= 1300 and x.endswith(':') and len(w) - i > 300:
            ch.append(cur); cur = []
    if cur: ch.append(cur)
    for n, c in enumerate(ch, 1):
        open(f'{bk}/chunks/c{n:02d}.txt', 'w', encoding='utf-8').write(' '.join(c) + '\n')
    print(bk, len(ch), [len(c) for c in ch])
