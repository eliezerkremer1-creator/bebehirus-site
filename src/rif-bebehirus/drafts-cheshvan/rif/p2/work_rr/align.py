#!/usr/bin/env python3
# align.py rifN.txt FIRSTPAGE LASTPAGE  -> word diffs between my text and OCR of the print
import re, sys, difflib, os
O = os.path.dirname(os.path.abspath(__file__)) + '/ocr'
fn, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def plainmine(t):
    out = []
    for l in t.split('\n'):
        if l.startswith(('@', '%', '&')): continue
        if l.startswith('#'): l = l[1:]
        l = re.sub(r'<<.*?>>', '', l); l = re.sub(r'\^\^.*', '', l); l = re.sub(r'\{[^}]*\}', '', l)
        l = re.sub(r'\[\[[^|]*\|(.*?)\]\]', r'\1', l); l = l.replace('**', '')
        l = l.replace('משנה:', '').replace('גמרא:', '')
        out.append(l)
    return '\n'.join(out)
def norm(w):
    w = w.replace('״', '"').replace('׳', "'").replace('”', '"').replace('’', "'")
    w = re.sub(r'[^א-ת"\']', '', w).strip('"\'')
    if re.match(r'^[בדהוכלמש]"[א-ת]{2,}', w) and w.find('"', 2) < 0: w = w[0] + w[2:]
    if re.match(r'^[בדהוכלמש]{2}"[א-ת]{2,}', w) and w.find('"', 3) < 0: w = w[:2] + w[3:]
    return w
mine = [norm(w) for w in plainmine(open(fn, encoding='utf-8').read()).split()]
mine = [w for w in mine if w]
ocr = []; pg = []
for p in range(a, b + 1):
    t = open(O + '/%d.txt' % p).read()
    t = re.sub(r'(?m)^(ברכות|ב ר כ ו ת)\s*\S*$', '', t)
    t = re.sub(r'(\S)-\n', r'\1', t)
    for w in t.split():
        n = norm(w)
        if n: ocr.append(n); pg.append(p)
sm = difflib.SequenceMatcher(None, ocr, mine, autojunk=False)
eq = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': eq += i2 - i1; continue
    A=' '.join(ocr[i1:i2]); B=' '.join(mine[j1:j2])
    if tag=='replace' and ('"' in A+B or "'" in A+B) and A[:1]==B[:1] and (len(ocr[i1:i2])!=len(mine[j1:j2]) or len(A)!=len(B)):
        if any(x in A+B for x in ['"', "'"]) and abs(len(A)-len(B))>0 and (A.replace('"','').replace("'",'')!=B.replace('"','').replace("'",'')):
            print('   (abbr?) PRINT[%s] MINE[%s]' % (A[:60], B[:60])); continue
    ctx = ' '.join(mine[max(0, j1 - 4):j1])
    print('P%s %s PRINT[%s] MINE[%s]  ..%s' % (pg[i1] if i1 < len(pg) else '?', tag, ' '.join(ocr[i1:i2])[:150], ' '.join(mine[j1:j2])[:150], ctx))
print('equal words', eq, 'of mine', len(mine), 'ocr', len(ocr), file=sys.stderr)
