#!/usr/bin/env python3
"""units_raw.json + proofreading fixes (fixes_gr.json) + in/rosh_fix.json -> units.json"""
import json, os, re
u = json.load(open('/home/claude/shb/units_raw.json', encoding='utf-8'))
log = []
for f in json.load(open('/home/claude/shb/fixes_gr.json', encoding='utf-8')):
    k = f['k']; n = 0
    if k == 'gemara':
        for g in u['gemara']:
            if g['amud'] == f['amud'] and f['find'] in g['html']: g['html'] = g['html'].replace(f['find'], f['replace']); n += 1
        if n == 0:   # may straddle two segments: try on joined neighbours
            gs = [g for g in u['gemara'] if g['amud'] == f['amud']]
            for a, b in zip(gs, gs[1:]):
                j = a['html'] + ' ' + b['html']
                if f['find'] in j:
                    j2 = j.replace(f['find'], f['replace']); cut = len(a['html'])
                    a['html'], b['html'] = j2[:cut].rstrip(), j2[cut:].lstrip(); n += 1; break
    elif k == 'rashi':
        for r in u['rashi']:
            if r['amud'] == f['amud'] and f['find'] in r['text']: r['text'] = r['text'].replace(f['find'], f['replace']); n += 1
    elif k == 'rashi_dhfix':
        for r in u['rashi']:
            if r['amud'] == f['amud'] and f['find'] in r['dh']: r['dh'] = r['dh'].replace(f['find'], f['replace']); n += 1
    elif k == 'rashi_dh':
        for r in u['rashi']:
            if r['amud'] == f['amud'] and r['text'] == f['find'] and not r['dh']: r['dh'], r['text'] = f['dh'], f['text']; n += 1
    if n != 1: log.append('FIX NOT APPLIED ONCE (%d): %s' % (n, f))
rf = '/home/claude/shb/in/rosh_fix.json'
nr = 0
if os.path.exists(rf):
    for f in json.load(open(rf, encoding='utf-8')):
        n = 0
        fi = re.sub(r'\s+', ' ', f['find']).strip(); rp = re.sub(r'\s+', ' ', f['replace']).strip()
        for r in u['rosh']:
            if r['siman'] == f['siman'] and r.get('otz') == f.get('otz_halacha', r.get('otz')) and fi in r['text']:
                c = r['text'].count(fi)
                r['text'] = r['text'].replace(fi, rp); n += c
        if n != 1: log.append('ROSH FIX applied %d times: %s' % (n, json.dumps(f, ensure_ascii=False)))
        nr += 1
for f in json.load(open('/home/claude/shb/fixes_rosh2.json', encoding='utf-8')):
    fi = re.sub(r'\s+', ' ', f['find']).strip(); rp = re.sub(r'\s+', ' ', f['replace']).strip(); n = 0
    for r in u['rosh']:
        r['text'] = re.sub(r'\s{2,}', ' ', r['text'])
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
for r in u['rosh']: r['text'] = re.sub(r'\s{2,}', ' ', r['text']).strip()
json.dump(u, open('/home/claude/shb/units.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('rosh fixes read:', nr); print('\n'.join(log) if log else 'all fixes applied once')
