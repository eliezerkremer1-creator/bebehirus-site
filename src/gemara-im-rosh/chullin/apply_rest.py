import json, re, itertools, difflib, glob
U = json.load(open('units.json', encoding='utf-8'))
G, R = U['gemara'], U['rashi']
gid = {g['id']: g for g in G}
def heb(n):
    o=''
    for v,c in ((100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')):
        while n>=v: o+=c; n-=v
    return o.replace('יה','טו').replace('יו','טז')
amud = lambda pg: heb((pg-12)//2+2)+('.' if (pg-12)%2==0 else ':')
A, B = '\x01', '\x02'
plain = lambda s: s.replace(A, ' ').replace(B, ' ')
mk = lambda u: (u['dh'] + A + u['text']) if u.get('dh') else u['text']
def unmk(u, s):
    if A in s: u['dh'], u['text'] = s.split(A, 1)
    else:
        if u.get('dh'): raise ValueError('lost dh boundary')
        u['text'] = s
def edit(marked, newplain):
    old = plain(marked); out = []; 
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, newplain, autojunk=False).get_opcodes():
        if tag == 'equal': out.append(marked[i1:i2])
        else:
            seg = marked[i1:i2]
            if A in seg or B in seg:
                # keep the separators, put the new text around them only if the new text keeps a space there
                if seg.strip(A+B+' ') == '' and newplain[j1:j2].strip() == '': out.append(seg); continue
                raise ValueError('edit crosses a boundary: %r -> %r' % (plain(seg), newplain[j1:j2]))
            out.append(newplain[j1:j2])
    return ''.join(out)
pool = []; log = []; fails = []
def rashi_page(pg, fixes):
    am = amud(pg)
    idx = [i for i, u in enumerate(R) if gid[u['g']]['amud'] == am]
    for f in sorted(fixes, key=lambda f: len(f['new']) - len(f['old'])):
        idx = [i for i, u in enumerate(R) if gid[u['g']]['amud'] == am]
        # widen by neighbours (coverage mismatches)
        lo, hi = max(0, idx[0] - 6), min(len(R), idx[-1] + 7)
        units = list(range(lo, hi))
        strs = [mk(R[i]) for i in units]
        S = B.join(strs); P = plain(S)
        old = f['old'].strip(); new = f['new'].strip()
        k = P.find(old)
        if k < 0 or P.find(old, k + 1) >= 0:
            fails.append((pg, 'old not found/unique', old[:50])); continue
        # touched units
        pos = 0; spans = []
        for s in strs: spans.append((pos, pos + len(s))); pos += len(s) + 1
        t = [n for n, (a, b) in enumerate(spans) if a < k + len(old) and b > k]
        a0, b0 = spans[t[0]][0], spans[t[-1]][1]
        newreg = P[a0:k] + new + P[k + len(old):b0]
        cand = [units[n] for n in t]
        try:
            if len(cand) == 1 and not any(plain(mk(p)) in newreg and len(plain(mk(p))) > 8 for p in pool):
                unmk(R[cand[0]], edit(mk(R[cand[0]]), newreg)); log.append((pg, 'edit', old[:30], new[:30])); continue
            items = [('u', i) for i in cand] + [('p', n) for n, p in enumerate(pool) if plain(mk(p)) in newreg and len(plain(mk(p))) > 8]
            get = lambda it: R[it[1]] if it[0] == 'u' else pool[it[1]]
            best = None
            for r in range(max(1, len(items) - 1), len(items) + 1):
                for sub in itertools.permutations(items, r):
                    pp = ' '.join(plain(mk(get(x))) for x in sub)
                    sc = difflib.SequenceMatcher(None, pp, newreg, autojunk=False).ratio()
                    if best is None or sc > best[0] + 1e-9: best = (sc, sub)
            sc, sub = best
            if sc < 0.9: raise ValueError('no arrangement (%.2f)' % sc)
            objs = [get(x) for x in sub]
            M = B.join(mk(o) for o in objs)
            M2 = edit(M, newreg)
            parts = M2.split(B)
            newunits = []
            for o, s in zip(objs, parts):
                o = dict(o); unmk(o, s); newunits.append(o)
            dropped = [R[i] for i in cand if ('u', i) not in sub]
            pool.extend(dropped)
            for x in sorted([x for x in sub if x[0] == 'p'], key=lambda x: -x[1]): pool.pop(x[1])
            g0 = [R[i]['g'] for i in cand]
            gs = sorted(g0)
            for n, o in enumerate(newunits): o['g'] = gs[min(n, len(gs) - 1)] if len(newunits) != len(cand) else gs[n]
            R[cand[0]:cand[-1] + 1] = newunits
            log.append((pg, 'rearrange %d->%d' % (len(cand), len(newunits)), old[:30], new[:30]))
        except Exception as e:
            fails.append((pg, str(e)[:120], old[:50]))
import os
FILES = sorted(glob.glob('/home/claude/gm/rfix*_*.json'))
for f in FILES:
    m = re.search(r'rfix(\d*)_(\d+)\.json$', f)
    if not m: continue
    pg = int(m.group(2))
    if pg < 175: continue
    if pg == 175 and m.group(1) == '': pass
    d = json.load(open(f, encoding='utf-8'))
    if d.get('fixes'): rashi_page(pg, d['fixes'])
print('rashi applied', len(log), 'fails', len(fails), 'pool left', [plain(mk(p))[:40] for p in pool])
for f in fails: print('RFAIL', f)
# gemara
glog = []; gf = []
def gfix(am, old, new):
    c = [g for g in G if g['amud'] == am and old in g['html']]
    if len(c) == 1 and c[0]['html'].count(old) == 1: c[0]['html'] = c[0]['html'].replace(old, new); glog.append((am, old[:30], new[:30])); return
    # may span two units
    us = [g for g in G if g['amud'] == am]
    for a, b in zip(us, us[1:]):
        j = a['html'] + ' ' + b['html']
        if j.count(old) == 1 and old not in a['html'] and old not in b['html']:
            k = j.index(old); j2 = j[:k] + new + j[k + len(old):]; cut = len(a['html'])
            if k < cut < k + len(old):
                a['html'] = j2[:k + len(new)] if len(new) <= len(old) else j2[:k + len(new)]; b['html'] = j2[k + len(new):].strip(); glog.append((am, 'span', old[:30])); return
    gf.append((am, old[:50]))
for f in sorted(glob.glob('/home/claude/gm/gfix*_*.json')):
    m = re.search(r'gfix(\d*)_(\d+)\.json$', f)
    if not m or int(m.group(2)) < 175: continue
    d = json.load(open(f, encoding='utf-8'))
    for fx in d.get('fixes', []): gfix(amud(int(m.group(2))), fx['old'].strip(), fx['new'].strip())
print('gemara applied', glog, 'fails', gf)
json.dump(U, open('units.json', 'w', encoding='utf-8'), ensure_ascii=False)
