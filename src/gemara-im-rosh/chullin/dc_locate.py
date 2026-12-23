import json, re
F = json.load(open('flow.json', encoding='utf-8'))
S, G = F['S'], F['G']
norm = lambda s: re.sub('[וי]', '', re.sub('[^א-ת]', '', re.sub(r'<[^>]*>', '', s)))
# Rosh plain text with token boundaries
cat = ''; own = []
for i, t in enumerate(S):
    x = norm(t['h']); cat += x; own += [i] * len(x)
notes = []; perek = 1
for n in range(300, 381):
    d = json.load(open('/home/claude/myt/dcfix_%d.json' % n, encoding='utf-8'))
    for x in d['notes']:
        if x.get('heading') or x.get('cont'): continue
        perek = x.get('perek') or perek
        notes.append({'pg': n, 'l': x['l'], 'dh': x.get('dh', ''), 'perek': perek})
pos = 0; out = []; miss = 0
for nt in notes:
    w = [norm(w) for w in nt['dh'].replace('כו\'', '').split()]
    w = [x for x in w if x]
    hit = -1
    for k in (4, 3, 2, 1):
        if len(w) < k and k > 1: continue
        key = ''.join(w[:k])
        if len(key) < 3: continue
        j = cat.find(key, pos)
        if j >= 0 and j - pos < 60000: hit = j; break
    if hit < 0: miss += 1; out.append(None); continue
    pos = hit
    out.append(G[min(S[own[hit]]['a'], len(G) - 1)]['amud'])
# fill misses from neighbours
last = None
for i in range(len(out)):
    if out[i] is None: out[i] = last
    last = out[i]
json.dump([dict(n, amud=a) for n, a in zip(notes, out)], open('dc_amud.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('notes', len(notes), 'not found', miss)
seq = []
for n, a in zip(notes, out):
    if not seq or seq[-1] != a: seq.append(a)
print(' '.join(str(x) for x in seq))
