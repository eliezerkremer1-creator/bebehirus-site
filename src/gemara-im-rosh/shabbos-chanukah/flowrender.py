#!/usr/bin/env python3
"""flowrender.py OUT.pdf FIRST_AMUD END_AMUD|end"""
import json, sys, asyncio
from playwright.async_api import async_playwright
out, a0, a1 = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open('/home/claude/shb/flow.json', encoding='utf-8'))
G, R, S = d['G'], d['R'], d['S']
i0 = next(i for i, t in enumerate(G) if t['amud'] == a0)
i1 = len(G) if a1 == 'end' else (next(i for i, t in enumerate(G) if t['perek'] == int(a1[6:])) if a1.startswith('perek:') else next(i for i, t in enumerate(G) if t['amud'] == a1))
G2 = [dict(t, h=t['h'].replace('<span class="hadran">', '<span class="pfill"></span><span class="hadran">')) for t in G[i0:i1]]
R2 = [dict(t, a=t['a'] - i0) for t in R if i0 <= t['a'] < i1]
S2 = [dict(t, a=t['a'] - i0) for t in S if i0 <= t['a'] < i1]

for _i in range(len(G2) - 1):
    if G2[_i]['h'].strip() == '<sup class="tom">@</sup>' and 'to' in G2[_i] and G2[_i+1]['amud'] == G2[_i]['amud'] and 'to' not in G2[_i+1]:
        G2[_i+1]['h'] = '<span style="white-space:nowrap">' + G2[_i]['h'].strip() + G2[_i+1]['h'] + '</span>'
        G2[_i+1]['to'] = G2[_i].pop('to'); G2[_i]['h'] = ''
# --- Ein Mishpat: small letters inside the Gemara, entries collected per page in final.js ---
import re as _re, os as _os, glob as _glob
EM = []; EM_UNPLACED = []
def _heb(n):
    o = ''
    for v, c in ((100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')):
        while n >= v: o += c; n -= v
    return o.replace('יה','טו').replace('יו','טז')
if _os.environ.get('EM', '1') != '0':
    _gl = lambda s: _re.sub('[וי]', '', _re.sub('[^א-ת]', '', _re.sub(r'<[^>]*>', '', s)))
    _byam = {}
    for _i, _t in enumerate(G2): _byam.setdefault(_t['amud'], []).append(_i)
    def _find(_idx, _cat, _own, _bef, _aft, _from):
        _aw = _aft.split(); _bw = _bef.split()
        for _k in (4, 3, 2, 1):
            if len(_aw) < _k and _k > 1: continue
            _key = _gl(' '.join(_aw[:_k]))
            if len(_key) < 2: continue
            _hits = []; _j = _cat.find(_key, 0)
            while _j >= 0:
                if _j == 0 or _own[_j] != _own[_j-1]: _hits.append(_j)
                _j = _cat.find(_key, _j + 1)
            if not _hits: continue
            if _bw:
                for _kb in (3, 2, 1):
                    _kk = _gl(' '.join(_bw[-_kb:]))
                    _g = [h for h in _hits if _kk and _cat[:h].endswith(_kk)]
                    if _g: _hits = _g; break
                else:
                    if _k < 3: continue
            _g = [h for h in _hits if h >= _from] or _hits
            return _g[0]
        if _bw:
            for _kb in (4, 3):
                _kk = _gl(' '.join(_bw[-_kb:]))
                if len(_kk) >= 6:
                    _j = _cat.find(_kk)
                    if _j >= 0 and _j + len(_kk) < len(_cat): return _j + len(_kk)
        return -1
    _ins = {}
    _SPOTS = {}
    for _f in sorted(_glob.glob('/home/claude/shb/in/em_[0-9]*.json') + _glob.glob('/home/claude/shb/em_own/em_[0-9]*.json'), key=lambda x: int(_re.findall(r'em_(\d+)', x)[0])):
        _d = json.load(open(_f, encoding='utf-8')); _pg = int(_d['page'])
        if _pg == 52: continue   # all marks of 21a stand before the start of the sugya
        _SPOTS[str(_pg)] = [e.get('spots') for e in _d['entries']]
        _am = _heb((_pg - 52) // 2 + 21) + ('.' if (_pg - 52) % 2 == 0 else ':')
        _idx = _byam.get(_am)
        if not _idx: continue
        _cat = ''; _own = []
        for _i in _idx:
            _x = _gl(G2[_i]['h']); _cat += _x; _own += [_i] * len(_x)
        _from = 0
        for _ei, _e in enumerate(_d['entries']):
            _n = len(EM)
            _tx = _e['text'].strip()
            _m = _re.match(r"^((?:[א-ת]{1,2}\s+)+)", _tx)
            _lets = _m.group(1).split() if _m else []
            EM.append({'mark': _e['mark'], 't': _tx, 'am': _am})
            _spots = [(_lets[0] if _lets else _e['mark'], _e.get('before', ''), _e.get('after', ''))]
            _sp = (_SPOTS.get(str(_pg)) or [])
            _sp = _sp[_ei] if _ei < len(_sp) else None
            if _sp:
                _spots = [(x['l'], x.get('before', ''), x.get('after', '')) for x in _sp if not x.get('missing')] or _spots[:1]
                _lets = [x['l'] for x in _sp]
            _nt = '' if _sp else (_e.get('note', '') or '')
            _Q = "['‘’\"“”]"
            for _l in _lets[1:]:
                _mm = _re.search(_Q + _re.escape(_l) + _Q, _nt)
                if not _mm: continue
                _seg = _nt[_mm.end():]
                _nx = [_x.start() for _x in [_re.search(_Q + _re.escape(_o) + _Q, _seg) for _o in _lets if _o != _l] if _x]
                if _nx: _seg = _seg[:min(_nx)] if min(_nx) > 15 else _seg
                _a = _b = ''
                for _q in _re.finditer(r"(\S+)\s*[:(]?\s*" + _Q + r"([א-ת][^'‘’\"“”]*(?:\"[א-ת][^'‘’\"“”]*)?)" + _Q, _seg[:260]):
                    _w = _q.group(1).strip('(,;:').lower(); _v = _q.group(2)
                    if len(_gl(_v)) < 3: continue
                    if _w in ('לפני', 'before', 'קודם') and not _a: _a = _v
                    elif _w in ('לפניו', 'after', 'אחרי', 'follows', 'following') and not _b: _b = _v
                if _a or _b: _spots.append((_l, _b, _a))
            _got = set()
            for _k, (_l, _b, _a) in enumerate(_spots):
                _h = _find(_idx, _cat, _own, _b, _a, _from) if (_a or _b) else -1
                if _h < 0 and _k == 0: _h = _from if _from < len(_cat) else len(_cat) - 1; EM_UNPLACED.append('%s %s %s' % (_am, _e['mark'], _l))
                if _h < 0: EM_UNPLACED.append('%s %s extra %s' % (_am, _e['mark'], _l)); continue
                _from = max(_from, _h); _got.add(_l)
                _ins.setdefault(_own[_h], []).append('<sup class="emm"%s>%s</sup>' % (' data-n="%d"' % _n if _k == 0 else '', _l))
            _miss = [l for l in _lets[1:] if l not in _got]
            if _miss: EM_UNPLACED.append('%s %s letters not marked: %s' % (_am, _e['mark'], ' '.join(_miss)))
    for _i, _v in _ins.items(): G2[_i]['h'] = '<span style="white-space:nowrap">' + ''.join(_v) + G2[_i]['h'] + '</span>'   # the letter stays on the line of its word
    print('Ein Mishpat entries:', len(EM), 'problems:', len(EM_UNPLACED), EM_UNPLACED, flush=True)

# --- amud references at the head of Rosh paragraphs, and Maadanei Yom Tov note letters inside the Rosh ---
import re as _re, os as _os
_isb = lambda h: h.startswith('<b class="dh">')
DREF_PROBLEMS = []
def _plainw(h):
    h = _re.sub(r'<sup[^>]*>.*?</sup>', '', h); h = _re.sub(r'<[^>]*>', '', h)
    return _re.sub('[וי]', '', _re.sub('[^א-ת]', '', h))
_sw = [(_i, _plainw(_t['h'])) for _i, _t in enumerate(S2) if 'class="siman"' not in _t['h'] and _plainw(_t['h'])]
_sws = [w for _, w in _sw]
for _dr in json.load(open('/home/claude/shb/drefs.json', encoding='utf-8')):
    _bw = [_plainw(x) for x in _dr.get('before', '').split() if _plainw(x)]; _aw = [_plainw(x) for x in _dr['at'].split() if _plainw(x)]
    _key = _bw + _aw; _hits = [j for j in range(len(_sws) - len(_key) + 1) if _sws[j:j+len(_key)] == _key]
    if len(_hits) != 1: DREF_PROBLEMS.append('%s: %d places' % (_dr['am'], len(_hits))); continue
    _ti = _sw[_hits[0] + len(_bw)][0]
    S2[_ti]['h'] = '<span class="dref">[דף %s]</span> ' % _dr['am'] + S2[_ti]['h']
print('dref problems:', DREF_PROBLEMS, flush=True)
_kf = sys.argv[4] if len(sys.argv) > 4 else ''
MYT_UNPLACED = []
if _kf and _os.path.exists(_kf):
    _M = json.load(open(_kf, encoding='utf-8')).get('M', [])
    _let = lambda s: _re.sub('[^א-ת]', '', _re.sub(r'<span class="dref">.*?</span>', '', _re.sub(r'<[^>]*>', '', s)) if False else _re.sub('[^א-ת]', '', _re.sub(r'<[^>]*>', '', _re.sub(r'<span class="dref">.*?</span>', '', s))))
    _sq = lambda s: _re.sub('[וי]', '', s)
    _cat = ''; _own = []
    for _i, _t in enumerate(S2):
        _x = _sq(_let(_t['h'])); _cat += _x; _own += [_i] * len(_x)
    _PS = {}
    for _pp in range(1, 14):
        _ti = next((_i for _i, _t in enumerate(S2) if _t.get('sm', '').startswith('%d:' % _pp)), None)
        if _ti is not None: _PS[_pp] = next((k for k, o in enumerate(_own) if o >= _ti), len(_cat))
    _pst = lambda pp: _PS.get(pp, len(_cat))
    _pen = lambda pp: min([v for k, v in _PS.items() if k > pp] + [len(_cat)])
    _pos = 0; _curp = 0; _H = {}; _NEVER = []
    for _n, _m in enumerate(_M):
        _pp = _m.get('perek', 1)
        if _pp not in _PS: continue
        if _pp != _curp: _pos = max(_pos, _pst(_pp)); _curp = _pp
        if not _m.get('l') or not (_m.get('dh') or _m.get('ka') or _m.get('kb')): continue
        _hit = -1; _lo0 = max(_pst(_pp), _pos - 2500)
        _end0 = _pen(_pp)
        if _m.get('ka'):
            _aw = _m['ka'].split()
            for _k in (5, 4, 3, 2):
                _key = _sq(_let(' '.join(_aw[:_k])))
                if len(_key) < 6: continue
                _j = _cat.find(_key, _lo0)
                if 0 <= _j < _end0 and _j - _pos < 3000: _hit = _j; break
        if _hit < 0 and _m.get('kb'):
            _bw = _m['kb'].split()
            for _k in (4, 3, 2):
                _key = _sq(_let(' '.join(_bw[-_k:])))
                if len(_key) < 6: continue
                _j = _cat.find(_key, _lo0)
                if 0 <= _j < _end0 and _j - _pos < 3000:
                    _e = _j + len(_key); _hit = min(_e, len(_own) - 1)
                    while _hit < len(_own) - 1 and _own[_hit] == _own[_e - 1]: _hit += 1
                    break
        if _hit >= 0:
            _pos = max(_pos, _hit)
            _H[_n] = _hit
            if _os.environ.get('MATCH_DBG'): print('POSA', _m.get('pg'), _m['l'], _hit)
            continue
        _d = (_m.get('dh') or '').strip().rstrip('.:').strip()
        _d = _re.sub(r'^(נ"ל ד)?ה"ג\s*', '', _d)
        _d = _re.sub(r"\s*(וכו'|כו').*$", '', _d)
        _d = _re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', _d)
        _w = [x for x in _d.split(' ') if x and x not in ('גרסינן', 'גרס', 'גרסינן:')]
        _hit = -1
        _end = _pen(_pp)
        for _k, _win in ((len(_w), 4000), (6, 4000), (5, 3500), (4, 3000), (3, 2200), (2, 1200)):
            if _k > len(_w): continue
            for _off in (0, 1):
                if _off + _k > len(_w): continue
                _key = _sq(_let(' '.join(_w[_off:_off + _k])))
                if len(_key) < 5: continue
                _j = _cat.find(_key, _pos)
                if 0 <= _j < _end and _j - _pos < _win: _hit = _j; break
            if _hit >= 0: break
        if _hit < 0 and _w:
            for _k, _win in ((min(len(_w), 3), 2500), (2, 2000), (1, 1500)):
                if _k > len(_w): continue
                _key = _sq(_let(' '.join(_w[:_k])))
                if len(_key) < 3: continue
                _j = _cat.find(_key, _pos)
                if 0 <= _j < _end and _j - _pos < _win: _hit = _j; break
        if _hit < 0 and len(_w) >= 3:
            _lo = max(_pst(_pp), _pos - 9000)
            for _k in (len(_w), 5, 4, 3):
                if _k > len(_w): continue
                _key = _sq(_let(' '.join(_w[:_k])))
                if len(_key) < 8: continue
                _j = _cat.find(_key, _lo)
                if 0 <= _j < _pos: _hit = _j; break
        if _hit < 0: _NEVER.append(_n); continue
        _pos = _hit
        _H[_n] = _hit
        if _os.environ.get('MATCH_DBG'): print('POS', _m.get('pg'), _m['l'], _hit)

    # --- keep only a monotonic chain of positions; re-search the outliers between their neighbours ---
    _ks = sorted(_H)
    _seq = [_H[k] for k in _ks]
    import bisect as _bs
    _tails = []; _tidx = []; _prev = [-1] * len(_seq)
    for _i, _v in enumerate(_seq):
        _j = _bs.bisect_right(_tails, _v)
        if _j == len(_tails): _tails.append(_v); _tidx.append(_i)
        else: _tails[_j] = _v; _tidx[_j] = _i
        _prev[_i] = _tidx[_j - 1] if _j > 0 else -1
    _keep = set(); _i = _tidx[-1] if _tidx else -1
    while _i >= 0: _keep.add(_i); _i = _prev[_i]
    _out = sorted([_ks[i] for i in range(len(_ks)) if i not in _keep] + _NEVER)
    _good = {_ks[i]: _H[_ks[i]] for i in _keep}
    def _keys(_m):
        _r = []
        if _m.get('ka'):
            _aw = _m['ka'].split()
            for _k in (5, 4, 3, 2): _r.append((_sq(_let(' '.join(_aw[:_k]))), 0))
        if _m.get('kb'):
            _bw = _m['kb'].split()
            for _k in (4, 3, 2): _r.append((_sq(_let(' '.join(_bw[-_k:]))), 1))
        _d = (_m.get('dh') or '').strip().rstrip('.:').strip()
        _d = _re.sub(r'^(נ"ל ד)?ה"ג\s*', '', _d); _d = _re.sub(r"\s*(וכו'|כו').*$", '', _d)
        _d = _re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', _d)
        _w = [x for x in _d.split(' ') if x and x not in ('גרסינן', 'גרס', 'גרסינן:')]
        for _k in (len(_w), 4, 3, 2, 1):
            if 0 < _k <= len(_w): _r.append((_sq(_let(' '.join(_w[:_k]))), 0))
        return [(k, e) for k, e in _r if len(k) >= 3]
    _gk = sorted(_good)
    _fixed = 0
    for _n in _out:
        _b = _bs.bisect_left(_gk, _n)
        _lo = _good[_gk[_b - 1]] if _b > 0 else 0
        _hi = _good[_gk[_b]] if _b < len(_gk) else len(_cat)
        _h = -1
        for _key, _e in _keys(_M[_n]):
            _j = _cat.find(_key, _lo)
            if 0 <= _j <= _hi:
                _h = _j if not _e else min(_j + len(_key), len(_own) - 1)
                if _e:
                    _ee = _j + len(_key)
                    while _h < len(_own) - 1 and _own[_h] == _own[_ee - 1]: _h += 1
                break
        if _h >= 0: _good[_n] = _h; _fixed += 1
        else: MYT_UNPLACED.append('outlier %s|%s|%s' % (_M[_n].get('pg', 0), _M[_n]['l'], _M[_n].get('dh')))
    print('MYT outliers re-placed:', _fixed, 'of', len(_out), flush=True)
    for _n in sorted(_good, reverse=True):
        _t = S2[_own[_good[_n]]]
        _t['h'] = '<sup class="mym" data-n="%d">[%s]</sup>' % (_n, _M[_n]['l']) + _t['h']
    print('MYT notes without a place in the Rosh:', len(MYT_UNPLACED), MYT_UNPLACED, flush=True)
PERK = ['', 'סוגיית חנוכה — שבת כא.–כד.']
opt = {'perek': PERK, 'W': float(_os.environ.get('BODYW', '157.8')), 'P': float(_os.environ.get('PAGEH', '272')), 'margW': float(_os.environ.get('MARGW', '17')), 'gemPt': 10.4, 'gemLH': 1.3, 'comPt': 7.4, 'comLH': 1.22,
       'topLines': 4, 'gemPerPage': 300, 'minRosh': 45, 'midMax': 160, 'comW': 0.27, 'maxRLag': 110, 'widths2': [[0.34,0.27],[0.34,0.3],[0.3,0.22],[0.34,0.24]], 'widths': [[0.27,0.27],[0.3,0.27],[0.3,0.3],[0.27,0.24],[0.3,0.24]]}
import os
if _os.environ.get('ROSHAHEAD'): opt['roshAhead']=int(_os.environ['ROSHAHEAD'])
if _os.environ.get('PADI'): opt['padI']=float(_os.environ['PADI']); opt['padO']=float(_os.environ.get('PADO','5'))
if os.environ.get('FLOW_START'): opt['start']=[int(x) for x in os.environ['FLOW_START'].split(',')]; opt['maxPages']=int(os.environ.get('FLOW_N','1')); opt['debug']=1
t = open('/home/claude/shb/flow.html.tmpl', encoding='utf-8').read()
for k, v in {'__W__': opt['W'], '__P__': opt['P'], '__GPT__': opt['gemPt'], '__CPT__': opt['comPt'], '__GLH__': opt['gemLH'], '__CLH__': opt['comLH'], '__MW__': opt['margW'], '__PADX__': os.environ.get('PADX', '7')}.items():
    t = t.replace(k, str(v))
t = t.replace('__DATA__', json.dumps({'G': G2, 'R': R2, 'S': S2}, ensure_ascii=False)).replace('__OPT__', json.dumps(opt, ensure_ascii=False))
open('/home/claude/shb/flow_p12.html', 'w', encoding='utf-8').write(t)
if _os.environ.get('MATCH_ONLY'): sys.exit(0)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files', '--font-render-hinting=none', '--enable-font-subpixel-positioning', '--disable-lcd-text'])
        pg = await b.new_page(device_scale_factor=2)
        await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/shb/flow_p12.html')
        await pg.evaluate('document.fonts.ready')
        await pg.evaluate('''async () => { for (const f of ['400 10px FrankX','700 10px FrankX','400 10px RashiX','700 10px RashiX','700 10px DavidX','400 10px DavidX']) { try { await document.fonts.load(f, 'אבגדהוזחטיכלמנסעפצקרשת'); await document.fonts.load(f, '.:,;"()[]0123456789-?!\u2019\u201D'); ; } catch (e) {} } await document.fonts.ready; return [...document.fonts].map(f => f.family + f.weight + f.status).join(' '); }''')
        await pg.wait_for_timeout(300)
        log = await pg.evaluate('paginate()')
        print('\n'.join(map(str, log)), flush=True)
        print(await pg.evaluate('(window.__why||[]).slice(0,12).join("\\n")'))
        import os, time
        kf = sys.argv[4] if len(sys.argv) > 4 else '/home/claude/shb/kitzur.json'
        while not os.path.exists(kf): time.sleep(5)
        _D = json.load(open(kf, encoding='utf-8')); _D['E'] = EM
        for _fs in [float(x) for x in os.environ.get('MYT_FS', '0').split(',')]:
            if _fs: _D['fs'] = _fs; _D['lh'] = float(os.environ.get('MYT_LH', '1.15'))
            await pg.evaluate(open('/home/claude/shb/final.js', encoding='utf-8').read(), _D)
            _left = await pg.evaluate('window.__mytLeft')
            print('myt font', _fs, 'words left over:', _left, flush=True)
            if not _left: break
        chk = await pg.evaluate('''() => [...document.querySelectorAll('.page')].map((p, i) => { const b = p.querySelector('.body').getBoundingClientRect(); const pr = p.getBoundingClientRect(); const ms = [...p.querySelectorAll(".marg")].map(m => { let mx = -1e9; m.querySelectorAll("*").forEach(e => { mx = Math.max(mx, e.getBoundingClientRect().bottom); }); return mx < -1e8 ? "empty" : Math.round(mx - b.bottom); }); let mx = 0; p.querySelectorAll('.body .blk, .body .cw').forEach(e => { const rs = e.getClientRects(); }); const cw = [...p.querySelectorAll('.cw')].map(e => Math.round(e.getBoundingClientRect().bottom - pr.bottom)); return 'page ' + (i + 1) + ' margin overflow px (neg = room left): ' + ms.join(', ') + ' | catchword vs page bottom: ' + cw.join(','); }).join('\\n')''')
        print(chk, flush=True)
        chk2 = await pg.evaluate('''() => [...document.querySelectorAll('.page')].map((p, i) => 'page ' + (i + 1) + ' KN letters in Rosh: ' + [...p.querySelectorAll('.body sup.mym')].map(e => e.textContent).join('') + ' | notes starting in margins: ' + [...p.querySelectorAll('.myt .mitem > b:first-child')].map(e => e.textContent).filter(t => t[0] === '[').join('') + ' | dref: ' + [...p.querySelectorAll('.body .dref')].map(e => e.textContent).join('')).join('\\n')''')
        print(chk2, flush=True)
        await pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
