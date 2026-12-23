#!/usr/bin/env python3
"""Prepare Gemara / Rashi / Rosh units for Chullin tzuras hadaf.
Output: units.json  {gemara:[{id,amud,html,perek}], rashi:[{g,dh,text}], rosh:[{g,perek,siman,first,text}]}
"""
import re, json, sys
D = '/home/claude/data/'
G = open(D+'gemara.txt', encoding='utf-8').read().split('\n')
R = open(D+'rashi.txt', encoding='utf-8').read().split('\n')
S = open(D+'rosh.txt', encoding='utf-8').read().split('\n')

PEREK_NAMES = ['הכל שוחטין','השוחט','אלו טרפות','בהמה המקשה','אותו ואת בנו','כסוי הדם',
               'גיד הנשה','כל הבשר','העור והרוטב','הזרוע והלחיים','ראשית הגז','שילוח הקן']
HEB_ORD = ['ראשון','שני','שלישי','רביעי','חמישי','שישי','שביעי','שמיני','תשיעי','עשירי','אחד עשר','שנים עשר']

def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s)

# ---------- Gemara ----------
gem = []
amud = None
perek = 1
for idx, line in enumerate(G, start=1):
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m:
        amud = m.group(1).strip(); continue
    if line.startswith('<h1>') or not line.strip():
        continue
    hadran = 'הדרן עלך' in line and line.startswith('<br>')
    html = line.replace('<br>', '')
    gem.append({'id': len(gem), 'line': idx, 'amud': amud, 'perek': perek,
                'html': html.strip(), 'hadran': hadran})
    if hadran:
        perek += 1
line2g = {g['line']: g['id'] for g in gem}

# ---------- Rashi ----------
links = json.load(open(D+'rashi_links.json', encoding='utf-8'))
rl = {}
for x in links:
    if x['path_2'].endswith('\\חולין.txt') and x['Conection Type'] == 'commentary':
        rl[int(x['line_index_1'])] = int(x['line_index_2'])
rashi = []
last_g = 0
r_amud = None
for idx, line in enumerate(R, start=1):
    m = re.match(r'<h2>דף (.+)</h2>', line)
    if m:
        r_amud = m.group(1).strip(); continue
    if line.startswith('<h') or not line.strip() or line.strip() in ('רש״י', 'רש"י'):
        continue
    if idx in rl and rl[idx] in line2g:
        last_g = line2g[rl[idx]]
    t = strip_tags(line).strip()
    if ' - ' in t:
        dh, body = t.split(' - ', 1)
    else:
        dh, body = '', t
    rashi.append({'g': last_g, 'dh': dh.strip(), 'text': body.strip()})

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
          open('/home/claude/build/units.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(gem), len(rashi), len(rosh))
if '-v' in sys.argv:
    for r in rosh[:60]:
        g = gem[r['g']]
        print(r['siman'], r['score'], g['amud'], '|', r['text'][:45], '||', strip_tags(g['html'])[:50])
