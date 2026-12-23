#!/usr/bin/env python3
"""Prepare Gemara / Rashi / Rosh units for the Shabbat Chanukah sugya (21a - 24b top).
Gemara text: Otzaria (Orayta edition, unvocalized Vilna text with pasuk references);
segmentation and Rashi links: Otzaria main edition (vocalized) + links.
Output: units_raw.json (before proofreading fixes).
"""
import re, json, sys, difflib
D = '/home/claude/br/data/'
GV = open(D + 'gemara.txt', encoding='utf-8').read().split('\n')        # vocalized, line-segmented
GO = open(D + 'gemara_orayta.txt', encoding='utf-8').read().split('\n')  # plain Vilna text per amud
R = open(D + 'rashi.txt', encoding='utf-8').read().split('\n')
S = open(D + 'rosh.txt', encoding='utf-8').read().split('\n')

AMUDIM = [m.group(1).strip() for l in GV for m in [re.match(r'<h2>דף (.+)</h2>', l)] if m]
PEREK_NAMES = ['מאימתי', 'היה קורא', 'מי שמתו', 'תפלת השחר', 'אין עומדין', 'כיצד מברכין', 'שלשה שאכלו', 'אלו דברים', 'הרואה']
HEB_ORD = ['ראשון', 'שני', 'שלישי', 'רביעי', 'חמישי', 'ששי', 'שביעי', 'שמיני', 'תשיעי']
BOOKFIX = {'תהלים': 'תהילים'}

def strip_tags(s): return re.sub(r'<[^>]+>', '', s)
def nk(w):
    w = re.sub(r'[֑-ׇ]', '', w)
    w = re.sub(r'[^א-ת]', '', w)
    for a, b in zip('ךםןףץ', 'כמנפצ'): w = w.replace(a, b)
    return w[0] + re.sub(r'[וי]', '', w[1:]) if len(w) > 2 else w

# ---------- vocalized edition: lines per amud ----------
vlines = {}   # amud -> [(lineidx, [words])]
hadran_after = {}   # lineidx of the last gemara line before a hadran -> hadran text
amud = None; lastidx = None
for idx, line in enumerate(GV, start=1):
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m: amud = m.group(1).strip(); continue
    if line.startswith('<h') or not line.strip(): continue
    if 'הדרן עלך' in line and line.startswith('<br>'):
        hadran_after[lastidx] = strip_tags(line).strip(); continue
    t = strip_tags(line).replace('־', ' ').replace('—', ' ')
    vlines.setdefault(amud, []).append((idx, [w for w in (nk(x) for x in t.split()) if w])); lastidx = idx

# ---------- Orayta edition: text per amud, pasuk refs inline ----------
otext = {}
amud = None
for line in GO:
    m = re.match(r'<h3>דף (.+) - ([אב])</h3>', line)
    if m: amud = m.group(1).strip() + ('.' if m.group(2) == 'א' else ':'); continue
    if amud not in AMUDIM or not line.strip() or line.startswith('<'): continue
    m = re.match(r'\{(.+) ([א-ת]+)-([א-ת]+)\}$', line.strip())
    if m:
        otext.setdefault(amud, []).append('(%s %s, %s)' % (m.group(1), m.group(2), m.group(3)))
        continue
    otext.setdefault(amud, []).extend(line.replace("''", '"').split())

gem = []
for am in AMUDIM:
    ow = otext[am]
    on = [nk(w) if not w.startswith('(') or ',' not in w else '' for w in ow]
    # refs "(book ch, v)" were split into 3 words by split(): rejoin
    ow2 = []; i = 0
    while i < len(ow):
        if ow[i].startswith('(') and i + 2 < len(ow) and ow[i+2].endswith(')') and ow[i+1].endswith(','):
            ow2.append(' '.join(ow[i:i+3]).replace(' ', ' ')); i += 3
        else: ow2.append(ow[i]); i += 1
    ow = ow2
    on = ['' if (w.startswith('(') and ' ' in w) else nk(w) for w in ow]
    oi = [k for k, w in enumerate(on) if w]            # indices of real words
    oseq = [on[k] for k in oi]
    vseq = []; vstart = []
    for (li, ws) in vlines[am]:
        vstart.append((li, len(vseq))); vseq += ws
    sm = difflib.SequenceMatcher(None, vseq, oseq, autojunk=False)
    v2o = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): v2o[a + k] = b + k
    cuts = []
    for (li, vs) in vstart:
        k = vs
        while k < len(vseq) and k not in v2o: k += 1
        o = v2o[k] - (k - vs) if k in v2o else len(oseq)
        o = max(0, min(o, len(oseq)))
        cuts.append((li, o))
    cuts[0] = (cuts[0][0], 0)
    for j, (li, o) in enumerate(cuts):
        e = cuts[j+1][1] if j + 1 < len(cuts) else len(oseq)
        if e <= o:
            print('EMPTY SEG', am, li, file=sys.stderr); continue
        a = oi[o]
        # a ref token standing right before the segment's first word belongs to it
        while a > 0 and on[a-1] == '' and (j > 0): a -= 1
        b = oi[e] if e < len(oi) else len(ow)
        while e < len(oi) and b > a and on[b-1] == '': b -= 1
        gem.append({'line': li, 'amud': am, 'perek': 0, 'html': ' '.join(ow[a:b]), 'hadran': False})
        if li in hadran_after:
            gem.append({'line': li + 0.5, 'amud': am, 'perek': 0, 'html': '<big><strong>' + hadran_after[li] + '</strong></big>', 'hadran': True})

gem = [g for g in gem if g['html'].strip()]
perek = 1; newp = True
MARK = re.compile(r"(^| )(מתני'|גמ')( |$)")
for i, g in enumerate(gem):
    g['id'] = i; g['perek'] = perek
    if g['hadran']: perek += 1; newp = True; continue
    h = g['html']
    if newp:
        h = re.sub(r"^מתני' ", '', h)
        h = re.sub(r'^(\S+)', r'<big><strong>\1</strong></big>', h); newp = False
    h = re.sub(r"(^| )(מתני|גמ)'(?= |$)", lambda m: m.group(1) + '<big><strong>' + m.group(2) + '׳</strong></big>', h)
    g['html'] = h
line2g = {g['line']: g['id'] for g in gem}

# ---------- Rashi ----------
links = json.load(open(D + 'rashi_links.json', encoding='utf-8'))
rl = {}
for x in links:
    if x['path_2'].endswith('\\ברכות.txt') and x['Conection Type'] == 'commentary':
        rl[int(x['line_index_1'])] = int(x['line_index_2'])
rashi = []
_glines = sorted(l for l in line2g if isinstance(l, int))
r_amud = None; cur = None
for idx, line in enumerate(R, start=1):
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m: r_amud = m.group(1).strip(); cur = None; continue
    if r_amud not in AMUDIM: continue
    if line.startswith('<h') or not line.strip() or line.strip() in ('רש״י', 'רש"י'): continue
    if idx in rl: cur = rl[idx]
    if 'הדרן עלך' in line: continue
    if cur is not None and cur not in line2g:
        prev = [l for l in _glines if l <= cur]
        if prev: cur = prev[-1]
    if cur not in line2g: print('RASHI NO LINK', r_amud, idx, line[:60], file=sys.stderr); continue
    t = strip_tags(line).strip()
    t = re.sub(r' ?\([^()]{2,40}[א-ת]״?[א-ת]?׳?:[א-ת][^()]{0,8}\)', '', t)
    if ' – ' in t: dh, body = t.split(' – ', 1)
    elif ' - ' in t: dh, body = t.split(' - ', 1)
    else: dh, body = '', t
    rashi.append({'g': line2g[cur], 'dh': dh.strip(), 'text': body.strip(), 'rline': idx, 'amud': r_amud})

# ---------- Rosh ----------
def norm_words(s):
    s = strip_tags(s)
    s = re.sub(r'\([^)]*\)', ' ', s)          # drop references
    s = re.sub(r'[֑-ׇ]', '', s)     # nikud
    s = re.sub(r'[^א-ת\s]', ' ', s)
    out = []
    for w in s.split():
        w = w.replace('ך','כ').replace('ם','מ').replace('ן','נ').replace('ף','פ').replace('ץ','צ')
        w2 = w[0] + re.sub(r'[וי]', '', w[1:]) if len(w) > 2 else w
        out.append(w2)
    return out

def grams(ws, n=3):
    return set(tuple(ws[i:i+n]) for i in range(len(ws)-n+1))

gem_grams = [grams(norm_words(g['html'])) for g in gem]
perek_gs = {}
for g in gem:
    perek_gs.setdefault(g['perek'], []).append(g['id'])

rosh = []
perek = 0; siman = None
for line in S:
    m = re.match(r'<h2>פרק (.+)</h2>', line)
    if m:
        perek += 1; continue
    m = re.match(r'<h3>הלכה (.+)</h3>', line)
    if m:
        siman = m.group(1).strip(); first_in_siman = True; continue
    if line.startswith('<h') or not line.strip() or line.strip() in ('רא"ש',):
        continue
    t = strip_tags(line).strip()
    t = re.sub(r'^\([א-ת]+\)\s*', '', t)
    t = re.sub(r'\s{2,}', ' ', t)
    rosh.append({'perek': perek, 'siman': siman, 'first': first_in_siman, 'text': t})
    first_in_siman = False

# match rosh paragraphs to gemara lines: global monotonic DP per perek
for p in sorted(set(r['perek'] for r in rosh)):
    idxs = [k for k, r in enumerate(rosh) if r['perek'] == p]
    ids = perek_gs.get(p, [])
    n, m = len(idxs), len(ids)
    sc = []
    for k in idxs:
        ws = norm_words(rosh[k]['text'])
        head = grams(ws[:30]); allg = grams(ws)
        row = []
        for gid in ids:
            a = len(head & gem_grams[gid]); b = len(allg & gem_grams[gid])
            v = 3*a + b
            row.append(v if v >= 4 else 0)
        sc.append(row)
    NEG = -1e9
    f = [[NEG]*m for _ in range(n)]; bk = [[0]*m for _ in range(n)]
    for i in range(n):
        best, barg = (0, 0) if i == 0 else (NEG, 0)
        for j in range(m):
            if i > 0 and f[i-1][j] > best:
                best, barg = f[i-1][j], j
            if i == 0:
                best = max(best, 0)
            f[i][j] = best + sc[i][j] - 0.0005*j
            bk[i][j] = barg
    j = max(range(m), key=lambda x: f[n-1][x])
    path = [0]*n
    for i in range(n-1, -1, -1):
        path[i] = j; j = bk[i][j]
    for i, k in enumerate(idxs):
        rosh[k]['g'] = ids[path[i]]; rosh[k]['score'] = sc[i][path[i]]

json.dump({'gemara': gem, 'rashi': rashi, 'rosh': rosh,
           'perek_names': PEREK_NAMES, 'perek_ord': HEB_ORD},
          open('/home/claude/br/units_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(gem), len(rashi), len(rosh))
if '-v' in sys.argv:
    for r in rosh[:60]:
        g = gem[r['g']]
        print(r['siman'], r['score'], g['amud'], '|', r['text'][:45], '||', strip_tags(g['html'])[:50])
