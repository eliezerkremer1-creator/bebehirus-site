# -*- coding: utf-8 -*-
"""Mark 'tosefes biur' inside glosses of src.txt with ‹...›.
Unmarked gloss text = exact translation of the word; ‹...› = added explanation.
Idempotent: strips old marks first. Reports glosses that have no entry."""
import re, sys
A = 'ALL'
A = 'ALL'
M = {}
import json, os
for _ch in (3, 4, 5, 6, 7, 8, 9, 10, 11):
    if os.path.exists(f'marks{_ch}.json'):
        for k, v in json.load(open(f'marks{_ch}.json', encoding='utf8')).items():
            pas, plain = k.split('|', 1)
            M[(_ch, pas, plain)] = v
src = open('src.txt', encoding='utf8').read().replace('‹', '').replace('›', '')
out = []; ch = 1; cur = None; used = set(); miss = []
for l in src.split('\n'):
    if l.startswith('#C|'): ch = int(l.split('|')[1])
    elif l.startswith('@'): cur = l.split('|')[1]
    elif l.startswith('E:'):
        body = l[2:]
        plain = re.sub(r'\[\[.*?\]\]', '', body).strip()
        if plain:
            key = (ch, cur, plain)
            if key not in M: miss.append(key)
            else:
                used.add(key); w = M[key]
                parts = re.split(r'(\[\[.*?\]\])', body)
                if w == A:
                    parts = [p if p.startswith('[[') or not p.strip() else '‹' + p + '›' for p in parts]
                else:
                    # positions of text runs inside the plain (note-less) string
                    runs = [i for i, p in enumerate(parts) if not p.startswith('[[')]
                    plain_full = ''.join(parts[i] for i in runs)
                    marks = [False] * len(plain_full)
                    for sub in w:
                        k = plain_full.find(sub)
                        if k < 0: miss.append(('SUB', key, sub)); continue
                        for q in range(k, k + len(sub)): marks[q] = True
                    off = 0
                    for i in runs:
                        p = parts[i]; o = ''; inside = False
                        for q, c in enumerate(p):
                            mk = marks[off + q]
                            if mk and not inside: o += '‹'; inside = True
                            if not mk and inside: o += '›'; inside = False
                            o += c
                        if inside: o += '›'
                        parts[i] = o; off += len(p)
                l = 'E:' + ''.join(parts)
    out.append(l)
open('src.txt', 'w', encoding='utf8').write('\n'.join(out))
for m in miss: print('UNMARKED', m)
for k in M:
    if k not in used: print('UNUSED', k)
print('marked', len(used), 'missing', len(miss))
