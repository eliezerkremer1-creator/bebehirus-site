#!/usr/bin/env python3
"""vil2clean.py <מסכת> <perek#> <bk>  -> bk/clean.txt, bk/meta.txt
Vilna text from Otzaria (OraytaToOtzaria). Markers: {G:כג.} {LBL:משנה} {LBL:גמרא}; refs -> (ספר פרק, פסוק)."""
import sys, re, os
mas, pn, bk = sys.argv[1], int(sys.argv[2]), sys.argv[3]
D = os.path.dirname(os.path.abspath(__file__))
L = open(f'{D}/src/{mas}.txt', encoding='utf-8').read().split('\n')
h2 = [i for i, l in enumerate(L) if l.startswith('<h2>')]
s = h2[pn - 1]; e = h2[pn] if pn < len(h2) else len(L)
pname = re.sub(r'<[^>]+>', '', L[s]).split(' - ', 1)[1].strip()
# starting amud
nxt = next(i for i in range(s + 1, e) if L[i].strip())
if L[nxt].startswith('<h3>'):
    body = L[s + 1:e]
else:
    prev = [i for i in range(s) if L[i].startswith('<h3>')][-1]
    body = [L[prev]] + L[s + 1:e]
out = []
for l in body:
    l = l.strip()
    if not l: continue
    m = re.match(r'<h3>דף (\S+) - ([אב])</h3>', l)
    if m:
        out.append('{G:%s%s}' % (m.group(1), '.' if m.group(2) == 'א' else ':')); continue
    if l.startswith('<h3>'):
        raise SystemExit('bad h3 ' + l)
    out.append(l)
t = ' '.join(out)
t = re.sub(r'<small>.*?</small>', '', t)
t = re.sub(r"<b><span[^>]*>גמ'</span></b>", ' {LBL:גמרא} ', t)
t = re.sub(r"((?:^|:) *(?:\{G:[^}]*\} *)*)מתני'", r'\1 {LBL:משנה} ', t)
t = re.sub(r'<[^>]+>', '', t)
def ref(m):
    s = m.group(1).replace('??', '').strip()
    mm = re.match(r'^(.+?) ([א-ת]+)-([א-ת]+)((?:/[א-ת]+)*)$', s)
    if not mm: return '(' + s + ')'
    book, ch, v, more = mm.groups()
    vs = [v] + [x for x in more.split('/') if x]
    return ' (%s %s, %s) ' % (book, ch, ', '.join(vs))
t = re.sub(r'\{([^}:]+)\}', ref, t)
t = t.replace("''", '״')
t = re.sub(r"(?<=[א-ת])'", '׳', t)
t = re.sub(r'\s+', ' ', t).strip()
t = re.sub(r' ([:.,])', r'\1', t)
os.makedirs(bk, exist_ok=True)
open(f'{bk}/clean.txt', 'w', encoding='utf-8').write(t + '\n')
open(f'{bk}/meta.txt', 'w', encoding='utf-8').write(f'{mas}\n{pname}\n{pn}\n')
print(bk, pname, len(t.split()), 'words', t[:60])
