import re, json
P = '/home/claude/shb/'
s = open(P + 'flowrender.py', encoding='utf-8').read()
# --- KN: notes without dh are placed by their anchors
a = "        if not _m.get('dh') or not _m.get('l'): continue\n"
assert a in s
s = s.replace(a, "        if not _m.get('l') or not (_m.get('dh') or _m.get('ka') or _m.get('kb')): continue\n")
n = s.count("_d = _m['dh'].strip()")
assert n == 2, n
s = s.replace("_d = _m['dh'].strip()", "_d = (_m.get('dh') or '').strip()")
s = s.replace("_M[_n]['l'], _M[_n]['dh']))", "_M[_n]['l'], _M[_n].get('dh')))")
# --- dref: placed where the print has them (drefs.json), not generated
i0 = s.index("_isb = lambda h: h.startswith('<b class=\"dh\">')")
i1 = s.index("_kf = sys.argv[4] if len(sys.argv) > 4 else ''")
new = '''_isb = lambda h: h.startswith('<b class="dh">')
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
'''
s = s[:i0] + new + s[i1:]
# --- Torah Or marker joins the word after it (the marker never stands alone at a line end)
a = "# --- Ein Mishpat: small letters inside the Gemara"
assert a in s
s = s.replace(a, '''for _i in range(len(G2) - 1):
    if G2[_i]['h'].strip() == '<sup class="tom">@</sup>' and 'to' in G2[_i] and G2[_i+1]['amud'] == G2[_i]['amud'] and 'to' not in G2[_i+1]:
        G2[_i+1]['h'] = '<span style="white-space:nowrap">' + G2[_i]['h'].strip() + G2[_i+1]['h'] + '</span>'
        G2[_i+1]['to'] = G2[_i].pop('to'); G2[_i]['h'] = ''
''' + a, 1)
open(P + 'flowrender.py', 'w', encoding='utf-8').write(s)
json.dump([
 {"am": "כא:", "before": "", "at": "אמר ר' זירא אמר רב מתנה"},
 {"am": "כב.", "before": "מניומי משמיה דרב [תנחום]", "at": "נר חנוכה שהניחה"},
 {"am": "כב:", "before": 'קבעי הש"ס', "at": "מאי הוי עלה ותימה"},
 {"am": "כג.", "before": "והלכתא דהדלקה עושה מצוה", "at": "מדמברכינן"},
 {"am": "כג:", "before": "", "at": "אמר רב יצחק בר רדיפא"},
 {"am": "כד.", "before": "", "at": "איבעיא להו מהו להזכיר של חנוכה בברכת"},
 {"am": "כד:", "before": "אין נביא במנחה ביום טוב", "at": "ולית הלכתא ככל הני"}
], open(P + 'drefs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# --- text fixes of the final proofread: Gemara -> fixes_gr.json ; Rosh -> fixes_rosh2.json ; EM p.59 ; KN anchors -> kn_fix.json
F = json.load(open(P + 'final_proof/fixes.json', encoding='utf-8'))
gr = json.load(open(P + 'fixes_gr.json', encoding='utf-8'))
if not any(x['replace'] == 'ורמינהו דמצותה משתשקע' for x in gr if 'replace' in x):
    gr.append({"k": "gemara", "amud": "כא:", "find": "ורמינהו מצותה משתשקע", "replace": "ורמינהו דמצותה משתשקע"})
json.dump(gr, open(P + 'fixes_gr.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump([{"find": x['find'], "replace": x['replace'], "where": x['page_or_amud']} for x in F if x['where'] == 'rosh' and x['find']],
          open(P + 'fixes_rosh2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
e = json.load(open(P + 'em_own/em_59.json', encoding='utf-8'))
for x in e['entries']:
    if x['mark'] == 'נו': x['text'] = x['text'].replace('מיי\' פ"ג מהל\' תפלה', 'מיי\' פ"ב מהל\' תפלה')
json.dump(e, open(P + 'em_own/em_59.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump([{"siman": "ז", "l": "ו", "ka": "דהרואה אומר לצרכו הוא דאדלקה", "kb": "בחוץ לא עשה ולא כלום"}],
          open(P + 'kn_fix.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

b = open(P + 'build_units.py', encoding='utf-8').read()
a = "for r in u['rosh']: r['text'] = re.sub(r'\\s{2,}', ' ', r['text']).strip()"
assert a in b
if 'fixes_rosh2' not in b:
    b = b.replace(a, '''for f in json.load(open('/home/claude/shb/fixes_rosh2.json', encoding='utf-8')):
    fi = re.sub(r'\\s+', ' ', f['find']).strip(); rp = re.sub(r'\\s+', ' ', f['replace']).strip(); n = 0
    for r in u['rosh']:
        r['text'] = re.sub(r'\\s{2,}', ' ', r['text'])
        if fi in r['text']: n += r['text'].count(fi); r['text'] = r['text'].replace(fi, rp)
    if n != 1: log.append('ROSH FIX 2 applied %d times: %s' % (n, json.dumps(f, ensure_ascii=False)))
rp2 = '/home/claude/shb/rashi_proof/fixes.json'
if os.path.exists(rp2):
    for f in json.load(open(rp2, encoding='utf-8')):
        if not f.get('find') or f.get('find') == f.get('replace'): continue
        n = 0
        for r in u['rashi']:
            for k in ('dh', 'text'):
                if f['find'] in r[k]: n += r[k].count(f['find']); r[k] = r[k].replace(f['find'], f['replace'])
        if n == 0:   # may straddle dibur hamaschil and text
            for r in u['rashi']:
                j = r['dh'] + ' | ' + r['text']
                for sep in (' ', '. ', ': '):
                    pass
        if n != 1: log.append('RASHI FIX 2 applied %d times: %s' % (n, json.dumps(f, ensure_ascii=False)))
''' + a)
open(P + 'build_units.py', 'w', encoding='utf-8').write(b)

k = open(P + 'kz_build.py', encoding='utf-8').read()
a = "if isinstance(M, dict): M = M.get('M', [])\n"
assert a in k
if 'kn_fix' not in k:
    k = k.replace(a, a + '''for f in json.load(open('/home/claude/shb/kn_fix.json', encoding='utf-8')):
    hit = [m for m in M if m.get('siman') == f['siman'] and m.get('l') == f['l']]
    assert len(hit) == 1, f
    hit[0].update({x: f[x] for x in ('ka', 'kb', 'dh') if x in f})
''')
open(P + 'kz_build.py', 'w', encoding='utf-8').write(k)
print('patched')
