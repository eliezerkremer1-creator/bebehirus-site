#!/usr/bin/env python3
"""Build flow streams (gemara / rashi / rosh) with Torah-Or pesukim and Gilyon per amud."""
import json, re, os
d = json.load(open('/home/claude/build/streams.json', encoding='utf-8'))
G, R, S = d['G'], d['R'], d['S']

TD = '/home/claude/otz2/אוצריא/תנך/'
BOOKS = {}
for sub in ('תורה', 'נביאים', 'כתובים'):
    for f in os.listdir(TD + sub):
        BOOKS[f[:-4]] = TD + sub + '/' + f
BOOKS['תהלים'] = BOOKS['תהילים']
_c = {}
def pasuk(book, ch, v):
    if book not in BOOKS: return None
    if book not in _c:
        dd = {}; cur = None
        for line in open(BOOKS[book], encoding='utf-8'):
            line = line.strip()
            m = re.match(r'<h2>פרק (.+)</h2>', line)
            if m: cur = m.group(1).strip(); continue
            m = re.match(r'\(([א-ת]+)\)\s*(.*)', line)
            if m and cur:
                t = re.sub(r'<[^>]+>', '', m.group(2))
                t = re.sub(r'[֑-ׇ]', '', t.replace('־', ' ')).replace('׃', '').replace('|', '')
                t = re.sub(r'\{[^}]*\}', '', t)
                dd[(cur, m.group(1))] = re.sub(r'\s+', ' ', t).strip()
        _c[book] = dd
    return _c[book].get((ch, v))

gil = {}
cur = None
for line in open('/home/claude/data/gilyon.txt', encoding='utf-8'):
    line = line.strip()
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m: cur = m.group(1).strip(); continue
    if not line or line.startswith('<h') or not cur: continue
    t = re.sub(r'<sup.*?</sup>|<i class="footnote">.*?</i>', '', line)
    if re.match(r'<b>\s*תוס', t): continue
    gil.setdefault(cur, []).append(t)

first_amud = True
for i, t in enumerate(G):
    h = t['h']
    if 'class="ptitle"' in h:
        t['h'] = ''
        t['pstart'] = 1
        continue
    if 'class="amud"' in h:
        t['amudmark'] = t['amud']
        t['h'] = '' if first_amud else '<span class="amk">%s</span>' % t['amud']
        first_amud = False
        if t['amud'] in gil:
            t['gil'] = gil[t['amud']]
        continue
    m = re.match(r'<ref>\((.*?)\)</ref>(.*)', h)
    if m:
        ref = m.group(1).replace(' ', ' ')
        mm = re.match(r'(.+) ([א-ת]+), ([א-ת]+)$', ref)
        txt = pasuk(mm.group(1), mm.group(2), mm.group(3)) if mm else None
        if txt:
            t['to'] = '%s <span class="tref">[%s]</span>' % (txt, ref)
            t['h'] = '<sup class="tom">@</sup>' + m.group(2)
        else:
            t['h'] = '<span class="paren">(%s)</span>' % ref + m.group(2)
# big first word of each perek: the first <gb> after a perek start, moved before "מתני׳"
pend = False
for i, t in enumerate(G):
    if t.get('pstart'): pend = True; continue
    if pend and t['h'].startswith('<gb>'):
        t['h'] = '<span class="pword">%s</span>' % t['h'][4:-5]
        if i > 0 and 'מתני' in G[i-1]['h']:
            G[i-1]['h'], t['h'] = t['h'], G[i-1]['h']
        pend = False
out = {'G': [{k: v for k, v in t.items() if k in ('h', 'amud', 'perek', 'to', 'gil', 'amudmark')} for t in G],
       'R': [{'h': t['h'], 'a': t['a']} for t in R],
       'S': [dict({'h': t['h'], 'a': t['a']}, **({'sm': t['sm']} if 'sm' in t else {})) for t in S if 'rptitle' not in t['h']]}
json.dump(out, open('/home/claude/build/flow.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out['G']), sum(1 for t in G if 'to' in t), sum(1 for t in G if 'gil' in t))
