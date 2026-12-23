"""pagefix.py N : lay out perek N page by page. For each page: hagahot whose marker is on the page are
moved before the page's first rashi; page must have every note on the same page as its call and all
hagahot before all rashi. If that fails, a column break '!' is put before the offending line. Pages are
fixed in order, so a finished page is never disturbed again."""
import os, re, sys, json, subprocess
R = '/home/claude/rif'; N = sys.argv[1]; D = f'{R}/p{N}'; SRC = f'{D}/rif{N}.txt'
TITLE = open(f'{R}/p2/work_rr/title{N}.txt', encoding='utf-8').read().strip()
OF, IF = f'{D}/_order.json', f'{D}/_info.json'
order = {}; NM = set(); LEFT = set(); SPLIT = {}
def run(maxline=None, write=False):
    json.dump(order, open(OF, 'w'))
    env = {**os.environ, 'RIF_TITLE': TITLE, 'HG_ORDER': OF, 'HG_INFO': IF}
    if maxline: env['HG_MAXLINE'] = str(maxline)
    env['HG_NEWMODE'] = ','.join(str(x) for x in sorted(NM))
    env['HG_SPLIT'] = json.dumps(SPLIT)
    if write: env['HG_WRITE'] = '1'
    p = subprocess.run(['python3', f'{R}/p9/build2.py', f'rif{N}.txt', 'body.pdf'], cwd=D, env=env, capture_output=True, text=True)
    if p.returncode: print(p.stderr[-1500:]); sys.exit(1)
    return json.load(open(IF))
def where(info):
    w = {}
    for i, pg in enumerate(info):
        for x in pg['notes'] + pg['calls']: w.setdefault(x, i)
    return w
def problems(info, k):
    w = where(info); pg = info[k]; bad = []
    for c in pg['calls']:
        n = ('r' if c[0] == 'c' else 'h') + re.sub(r'\D', '', c)
        if w.get(n) != k: bad.append(c)
    for x in pg['notes']:
        if x.startswith('hx'): continue
        c = ('c' if x[0] == 'r' else 'hm') + x[1:]
        if w.get(c) != k and x not in bad: bad.append(x)
    hs = [i for i, x in enumerate(pg['notes']) if x[0] == 'h']; rs = [i for i, x in enumerate(pg['notes']) if x[0] == 'r']
    if hs and rs and min(rs) < max(hs): bad.append('ORDER')
    return bad
def gap(pg):
    r = [x for x in pg.get('lay', []) if x[1] > 250]; l = [x for x in pg.get('lay', []) if x[1] <= 250]
    if not r or not l: return 0
    return max(x[2] for x in r) - max(x[2] for x in l)
def rd(): return open(SRC, encoding='utf-8').read().split('\n')
def brk(i):
    L = rd()
    while i > 0 and (L[i][:1] in '%@&#' or not L[i].strip()): i -= 1
    if L[i].startswith('!'): return False
    L[i] = '!' + L[i]; open(SRC, 'w', encoding='utf-8').write('\n'.join(L)); print('  break before line', i + 1, L[i][1:40], flush=True); return True

def body_lines_after(L, i):
    j = i + 1
    while j < len(L) and (not L[j].strip() or L[j].lstrip('!')[:1] in '%@&#'): j += 1
    return j
def try_split(k):
    global info, full
    nx = info[k + 1]; first = nx['L'][:4]
    hms = [c for c in nx['calls'] if c.startswith('hm') and nx['cl'].get(c) in first]
    if not hms: return
    h = int(hms[0][2:]); line_h = nx['cl'][hms[0]]
    base = rd(); hl = [i for i, l in enumerate(base) if l.startswith('%')][h - 1]
    W = len(base[hl][1:].split('|', 1)[0].split(' '))
    if W < 25: return
    L = list(base)
    while line_h > 0 and L[line_h].startswith('!') is False and (not L[line_h].strip()): line_h -= 1
    if L[line_h].startswith('!'): L[line_h] = L[line_h][1:]
    anchor = body_lines_after(L, line_h)
    if anchor >= len(L): return
    open(SRC, 'w', encoding='utf-8').write('\n'.join(L))
    lim2 = (max(info[k + 3]['L']) + 1) if k + 4 < len(info) else None
    lo, hi, best = 8, W - 5, None
    g0 = gap(info[k])
    while lo <= hi:
        n = (lo + hi) // 2; SPLIT[str(h)] = [n, anchor]
        inf = run(lim2)
        ok = (k + 1 < len(inf) and not [q for q in range(k + 1) if q not in LEFT and problems(inf, q)]
              and 'hm%d' % h in inf[k]['calls'] and 'hx%d' % h in inf[k + 1]['notes'] and anchor in inf[k + 1]['L'])
        if ok: best = (n, inf); lo = n + 1
        else: hi = n - 1
    if best and gap(best[1][k]) < g0:
        SPLIT[str(h)] = [best[0], anchor]; info = run(lim2); full = lim2 is None
        print('  split hagaha', h, 'after', best[0], 'of', W, 'words; page', k + 1, 'gap', g0, '->', gap(info[k]), flush=True)
    else:
        SPLIT.pop(str(h), None); open(SRC, 'w', encoding='utf-8').write('\n'.join(base)); info = run(lim2 if False else None); full = True
info = run(); k = 0; full = True
while k < len(info):
    if not full and len(info) < k + 4: info = run(); full = True
    lim = (max(info[k + 2]['L'] or [0]) + 1) if k + 3 < len(info) else None
    done = False; breaks = 0; strat = 0
    snap = (dict(order), set(NM), open(SRC, encoding='utf-8').read())
    for attempt in range(12):
        earlier = [j for j in range(k) if j not in LEFT and problems(info, j)]
        b = problems(info, k)
        if not b and not earlier: done = True; break
        if earlier and not b: b = ['EARLIER']
        pg = info[k]
        hs = [int(c[2:]) for c in pg['calls'] if c.startswith('hm')]
        rs = [int(c[1:]) for c in pg['calls'] if c.startswith('c')]
        s = strat % 3; strat += 1
        print('   try', k + 1, attempt, s, b[:6], flush=True)
        stray = [int(x[1:]) for x in pg['notes'] if x[0] == 'h' and not x.startswith('hx') and 'hm' + x[1:] not in pg['calls']]
        for h in stray:
            if order.get(str(h)) is not None: order[str(h)] = None; NM.discard(h); s = -1 if s != 2 else 2
        if s == -1:
            pass
        elif s in (0, 1) and hs and rs:
            for h in hs:
                pos = pg['calls'].index('hm%d' % h)
                want = min(rs) if any(pg['calls'].index('c%d' % r) < pos for r in rs) else None
                order[str(h)] = want
                (NM.add if s == 1 else NM.discard)(h)
        elif s in (0, 1):
            continue
        else:
            cand = [x for x in b if re.fullmatch(r'(c|hm)\d+', x)] or [c for c in pg['calls'] if c.startswith('hm')]
            for h in hs: order.pop(str(h), None); NM.discard(h)
            okb = False
            if breaks < 4:
                for x in cand:
                    line = pg['cl'].get(x)
                    if line is not None and brk(line): okb = True; break
            if not okb:
                print(' page', k + 1, 'no break possible', b, flush=True); continue
            breaks += 1
        info = run(lim); full = lim is None
    if not done:
        LEFT.add(k)
        order.clear(); order.update(snap[0]); NM.clear(); NM.update(snap[1])
        open(SRC, 'w', encoding='utf-8').write(snap[2]); info = run(lim); full = lim is None
    g = gap(info[k]) if done else 0
    if g > 45:
        r = sorted([x for x in info[k]['lay'] if x[1] > 250], key=lambda x: x[2]); ids = [x[0] for x in r]
        base = rd(); best = None
        for j in range(1, min(6, len(ids))):
            i = ids[-j]
            if base[i].startswith('!'): continue
            Lt = list(base); Lt[i] = '!' + Lt[i]; open(SRC, 'w', encoding='utf-8').write('\n'.join(Lt))
            inf = run(lim)
            ok = k < len(inf) and not [q for q in range(k + 1) if q not in LEFT and problems(inf, q)]
            ng = gap(inf[k]) if ok else 9999
            if ok and abs(ng) < abs(g) and (best is None or abs(ng) < abs(best[0])): best = (ng, Lt, inf)
            if ok and abs(ng) <= 45: break
        if best:
            open(SRC, 'w', encoding='utf-8').write('\n'.join(best[1])); info = best[2]; full = lim is None
            print('  balance page', k + 1, g, '->', best[0], flush=True)
        else:
            open(SRC, 'w', encoding='utf-8').write('\n'.join(base)); info = run(lim); full = lim is None
    if done and gap(info[k]) > 100 and k + 1 < len(info):
        try_split(k)
    if k + 1 < len(info):
        nxt = info[k + 1]['L']
        if nxt and nxt[0] not in info[k]['L']:
            Ls = rd(); f = nxt[0]
            if not Ls[f].startswith('!'):
                Ls[f] = '!' + Ls[f]; open(SRC, 'w', encoding='utf-8').write('\n'.join(Ls)); print('  lock page', k + 2, 'at line', f + 1, flush=True)
                info = run(lim); full = lim is None
    print('page', k + 1, 'ok' if done else 'LEFT', problems(info, k), flush=True)
    k += 1
info = run(write=True)
print('FINAL', [(k + 1, problems(info, k)) for k in range(len(info)) if problems(info, k)], len(info), 'pages', flush=True)
