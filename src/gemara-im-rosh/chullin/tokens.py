#!/usr/bin/env python3
"""Turn units.json into three token streams with anchors (gemara token index)."""
import re, json, sys
u = json.load(open('/home/claude/build/units.json', encoding='utf-8'))
gem, rashi, rosh = u['gemara'], u['rashi'], u['rosh']
PN, PO = u['perek_names'], u['perek_ord']

def norm(w):
    w = re.sub(r'<[^>]+>', '', w)
    w = re.sub(r'[^א-ת]', '', w)
    for a, b in zip('ךםןףץ', 'כמנפצ'):
        w = w.replace(a, b)
    return w[0] + re.sub(r'[וי]', '', w[1:]) if len(w) > 2 else w

def gem_tokens(html):
    html = html.replace(' ', ' ')
    # protect parenthesized references as one token
    html = re.sub(r'\(([^)]{1,40})\)', lambda m: '<ref>(' + m.group(1).replace(' ', ' ') + ')</ref>', html)
    def bigrep(m):
        return ' '.join('<gb>%s</gb>' % w for w in m.group(1).split())
    html = re.sub(r'<big><strong>(.*?)</strong></big>', bigrep, html)
    html = re.sub(r'<strong>(.*?)</strong>', lambda m: ' '.join('<b>%s</b>' % w for w in m.group(1).split()), html)
    html = re.sub(r'</?(big|small)>', '', html)
    return [t for t in re.split(r'[ \t\n]+', html) if t]

G = []        # gemara tokens: {h, amud, perek}
seg_start = {}
seg_norm = {}
prev_amud = None
for i, s in enumerate(gem):
    toks = gem_tokens(s['html'])
    # drop catchword repeated at end of amud
    if i + 1 < len(gem) and gem[i+1]['amud'] != s['amud'] and toks:
        nxt = gem_tokens(gem[i+1]['html'])
        if nxt and norm(nxt[0]) == norm(toks[-1]):
            toks = toks[:-1]
    if s['hadran']:
        seg_start[i] = len(G)
        txt = re.sub(r'<[^>]+>', '', s['html']).strip()
        G.append({'h': '<span class="hadran">%s</span>' % txt, 'amud': s['amud'], 'perek': s['perek'], 'block': 1})
        seg_norm[i] = []
        continue
    if s['perek'] != (gem[i-1]['perek'] if i else 0):
        p = s['perek']
        G.append({'h': '<span class="ptitle">פרק %s — %s</span>' % (PO[p-1], PN[p-1]),
                  'amud': s['amud'], 'perek': p, 'block': 1})
    if s['amud'] != prev_amud:
        G.append({'h': '<span class="amud">%s</span>' % s['amud'], 'amud': s['amud'], 'perek': s['perek']})
        prev_amud = s['amud']
    seg_start[i] = len(G)
    seg_norm[i] = [norm(t) for t in toks]
    for t in toks:
        G.append({'h': t, 'amud': s['amud'], 'perek': s['perek']})

def find_pos(seg, words, frm=0):
    sn = seg_norm.get(seg, [])
    w = [norm(x) for x in words if norm(x)][:3]
    if not w:
        return None
    for k in range(len(w), 0, -1):
        for j in range(frm, len(sn) - k + 1):
            if sn[j:j+k] == w[:k]:
                return j
    return None

R = []
last_anchor = 0
last_seg, last_pos = -1, 0
for it in rashi:
    seg = it['g']
    dhw = re.sub(r"^(מתני'|גמ')\s*", '', it['dh']).split()
    frm = last_pos if seg == last_seg else 0
    pos = find_pos(seg, dhw, frm)
    if pos is None:
        pos = find_pos(seg, dhw, 0)
    if pos is None:
        pos = frm if seg == last_seg else 0
    anchor = seg_start[seg] + pos
    anchor = max(anchor, last_anchor)
    last_anchor, last_seg, last_pos = anchor, seg, pos
    dh = it['dh'].split()
    body = it['text'].split()
    for k, w in enumerate(dh):
        R.append({'h': '<b class="dh">%s</b>' % w, 'a': anchor})
    if dh and body:
        R[-1]['h'] += '<b class="dh"> -</b>' if False else ''
    for w in body:
        R.append({'h': w, 'a': anchor})

S = []
last_anchor = 0
prev_perek = 0
for it in rosh:
    if it['text'].startswith('הדרן'):
        continue
    anchor = max(seg_start[it['g']], last_anchor)
    last_anchor = anchor
    if it['perek'] != prev_perek:
        S.append({'h': '<span class="rptitle">פרק %s</span>' % PO[it['perek']-1], 'a': anchor, 'block': 1})
        prev_perek = it['perek']
    words = it['text'].split()
    # dibur hamaschil: the opening words (up to the first stop, at most 6 words; otherwise 4)
    n = 0
    for k, w in enumerate(words[:6]):
        if w[-1:] in '.:' and not (k == 0 and w in ("מתני'", "גמ'")):
            n = k + 1
            break
    if n == 0:
        n = min(4, len(words))
    if words and words[0] in ("מתני'", "גמ'") and n < 3:
        n = min(len(words), n + 3)
    if it['first']:
        S.append({'h': '<b class="siman">%s</b>' % it['siman'], 'a': anchor, 'sm': '%d:%s' % (it['perek'], it['siman'])})
    for k, w in enumerate(words):
        S.append({'h': ('<b class="dh">%s</b>' % w) if k < n else w, 'a': anchor})

json.dump({'G': G, 'R': R, 'S': S}, open('/home/claude/build/streams.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(G), len(R), len(S))
