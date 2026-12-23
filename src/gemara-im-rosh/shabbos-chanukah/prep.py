#!/usr/bin/env python3
"""Prepare Gemara / Rashi / Rosh units for the Shabbat Chanukah sugya (21a - 24b top).
Gemara text: Otzaria (Orayta edition, unvocalized Vilna text with pasuk references);
segmentation and Rashi links: Otzaria main edition (vocalized) + links.
Output: units_raw.json (before proofreading fixes).
"""
import re, json, sys, difflib
D = '/home/claude/shb/data/'
GV = open(D + 'gemara.txt', encoding='utf-8').read().split('\n')        # vocalized, line-segmented
GO = open(D + 'gemara_orayta.txt', encoding='utf-8').read().split('\n')  # plain Vilna text per amud
R = open(D + 'rashi.txt', encoding='utf-8').read().split('\n')
S = open(D + 'rosh.txt', encoding='utf-8').read().split('\n')

AMUDIM = ['כא.', 'כא:', 'כב.', 'כב:', 'כג.', 'כג:', 'כד.', 'כד:']
START_WORDS = 'אמר רב הונא פתילות ושמנים שאמרו חכמים אין מדליקין בהן בשבת אין מדליקין בהן בחנוכה'
END_WORDS = 'ולא באליה'     # the first words after the end of the hazkara sugya on 24b
BOOKFIX = {'תהלים': 'תהילים'}

def strip_tags(s): return re.sub(r'<[^>]+>', '', s)
def nk(w):
    w = re.sub(r'[֑-ׇ]', '', w)
    w = re.sub(r'[^א-ת]', '', w)
    for a, b in zip('ךםןףץ', 'כמנפצ'): w = w.replace(a, b)
    return w[0] + re.sub(r'[וי]', '', w[1:]) if len(w) > 2 else w

# ---------- vocalized edition: lines per amud ----------
vlines = {}   # amud -> [(lineidx, [words])]
amud = None
for idx, line in enumerate(GV, start=1):
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m: amud = m.group(1).strip(); continue
    if line.startswith('<h') or not line.strip(): continue
    if amud in AMUDIM:
        t = strip_tags(line).replace('־', ' ').replace('—', ' ')
        vlines.setdefault(amud, []).append((idx, [w for w in (nk(x) for x in t.split()) if w]))

# ---------- Orayta edition: text per amud, pasuk refs inline ----------
otext = {}
amud = None
for line in GO:
    m = re.match(r'<h3>דף (.+) - ([אב])</h3>', line)
    if m: amud = m.group(1).strip() + ('.' if m.group(2) == 'א' else ':'); continue
    if amud not in AMUDIM or not line.strip(): continue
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
        gem.append({'line': li, 'amud': am, 'perek': 2, 'html': ' '.join(ow[a:b]), 'hadran': False})

# cut to the sugya
txt = lambda g: re.sub(r'\s+', ' ', g['html'])
s0 = next(i for i, g in enumerate(gem) if txt(g).startswith('אמר רב הונא פתילות ושמנים'))
s1 = next(i for i, g in enumerate(gem) if g['amud'] == 'כד:' and END_WORDS in txt(g))
last = gem[s1]; k = last['html'].index(END_WORDS)
last['html'] = last['html'][:k].rstrip()
gem = gem[s0:s1+1]
gem = [g for g in gem if g['html'].strip()]
for i, g in enumerate(gem): g['id'] = i
gem[0]['html'] = re.sub(r'^(\S+)', r'<big><strong>\1</strong></big>', gem[0]['html'])
line2g = {g['line']: g['id'] for g in gem}

# ---------- Rashi ----------
links = json.load(open(D + 'rashi_links.json', encoding='utf-8'))
rl = {}
for x in links:
    if x['path_2'].endswith('\\שבת.txt') and x['Conection Type'] == 'commentary':
        rl[int(x['line_index_1'])] = int(x['line_index_2'])
rashi = []
r_amud = None; cur = None
for idx, line in enumerate(R, start=1):
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m: r_amud = m.group(1).strip(); cur = None; continue
    if r_amud not in AMUDIM: continue
    if line.startswith('<h') or not line.strip() or line.strip() in ('רש״י', 'רש"י'): continue
    if idx in rl: cur = rl[idx]
    if cur not in line2g: continue
    t = strip_tags(line).strip()
    if ' - ' in t: dh, body = t.split(' - ', 1)
    else: dh, body = '', t
    rashi.append({'g': line2g[cur], 'dh': dh.strip(), 'text': body.strip(), 'rline': idx, 'amud': r_amud})

# ---------- Rosh: perek 2, simanim 4-18 ----------
SIM = ['ד','ה','ו','ז','ח','ט','י','יא','יב','יג','יד','טו','טז','יז','יח']
PRINT = ['ג','ד','ה','ו','ז','ח','ט','י','יא','יב','יג','יד','טו','טז','יז']
def norm_words(s):
    s = strip_tags(s); s = re.sub(r'\([^)]*\)', ' ', s); s = re.sub(r'[^א-ת\s]', ' ', s)
    return [nk(w) for w in s.split() if nk(w)]
def grams(ws, n=3): return set(tuple(ws[i:i+n]) for i in range(len(ws)-n+1))
gem_grams = [grams(norm_words(g['html'])) for g in gem]
rosh = []; perek = 0; siman = None
for line in S:
    if re.match(r'<h2>פרק (.+)</h2>', line): perek += 1; continue
    m = re.match(r'<h3>הלכה (.+)</h3>', line)
    if m: siman = m.group(1).strip(); first = True; continue
    if perek != 2 or siman not in SIM: continue
    if line.startswith('<h') or not line.strip(): continue
    t = strip_tags(line).strip()
    t = re.sub(r'^\([א-ת]+\)\s*', '', t)
    t = re.sub(r'\s{2,}', ' ', t)
    # the printed edition numbers these simanim one lower than Otzaria's 'halacha' (print 3..17 = Otzaria 4..18)
    rosh.append({'perek': 2, 'siman': PRINT[SIM.index(siman)], 'otz': siman, 'first': first, 'text': t}); first = False
n, m = len(rosh), len(gem)
sc = []
for r in rosh:
    ws = norm_words(r['text']); head = grams(ws[:30]); allg = grams(ws)
    row = []
    for gid in range(m):
        v = 3 * len(head & gem_grams[gid]) + len(allg & gem_grams[gid])
        row.append(v if v >= 4 else 0)
    sc.append(row)
NEG = -1e9
f = [[NEG]*m for _ in range(n)]; bk = [[0]*m for _ in range(n)]
for i in range(n):
    best, barg = (0, 0) if i == 0 else (NEG, 0)
    for j in range(m):
        if i > 0 and f[i-1][j] > best: best, barg = f[i-1][j], j
        if i == 0: best = max(best, 0)
        f[i][j] = best + sc[i][j] - 0.0005*j
        bk[i][j] = barg
j = max(range(m), key=lambda x: f[n-1][x]); path = [0]*n
for i in range(n-1, -1, -1): path[i] = j; j = bk[i][j]
for i, r in enumerate(rosh): r['g'] = path[i]; r['score'] = sc[i][path[i]]
# manual anchor: siman 8, second paragraph ("קבעי הש"ס מאי הוי עלה") belongs to "מאי הוי עלה" on 22b
for r in rosh:
    if r['otz'] == 'ח' and r['text'].startswith('קבעי'):
        r['g'] = next(g['id'] for g in gem if g['html'].startswith('מאי הוי עלה'))

json.dump({'gemara': gem, 'rashi': rashi, 'rosh': rosh, 'perek_names': ['', 'במה מדליקין'], 'perek_ord': ['ראשון', 'שני']},
          open('/home/claude/shb/units_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(gem), len(rashi), len(rosh))
if '-v' in sys.argv:
    for g in gem: print('G', g['id'], g['line'], g['amud'], '|', g['html'][:70], '...', g['html'][-40:])
    for r in rashi: print('R', r['g'], r['amud'], '|', r['dh'], '|', r['text'][:40])
    for r in rosh: print('S', r['siman'], r['score'], gem[r['g']]['amud'], r['g'], '|', r['text'][:50])
