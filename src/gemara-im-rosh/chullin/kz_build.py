import json, re, os, sys
sys.path.insert(0, '/home/claude/build')
from kz_data import add1, K2
K = dict(json.load(open('/home/claude/build/kitzur.json', encoding='utf-8')))
K.update({"1:" + k: v for k, v in add1.items()}); K.update({"2:" + k: v for k, v in K2.items()})
TD = '/home/claude/otz2/אוצריא/תנך/'; BOOKS = {}
for sub in ('תורה', 'נביאים', 'כתובים'):
    for f in os.listdir(TD + sub): BOOKS[f[:-4]] = TD + sub + '/' + f
BOOKS['תהלים'] = BOOKS['תהילים']
cache = {}
def pasuk(book, ch, v):
    if book not in BOOKS: return None
    if book not in cache:
        dd = {}; cur = None
        for line in open(BOOKS[book], encoding='utf-8'):
            line = line.strip()
            m = re.match(r'<h2>פרק (.+)</h2>', line)
            if m: cur = m.group(1).strip(); continue
            m = re.match(r'\(([א-ת]+)\)\s*(.*)', line)
            if m and cur:
                t = re.sub(r'<[^>]+>', '', m.group(2))
                t = re.sub(r'[֑-ֽ֯׀׃-׆]', '', t).replace('|', '')
                t = re.sub(r'\{[^}]*\}', '', t)
                dd[(cur, m.group(1))] = re.sub(r'\s+', ' ', t).strip()
        cache[book] = dd
    return cache[book].get((ch, v))
T = {}
d = json.load(open('/home/claude/build/flow.json', encoding='utf-8'))
bad = 0
for t in d['G']:
    if 'to' in t:
        key = re.search(r'\[(.*?)\]', t['to']).group(1)          # what the page stored (first bracket)
        ref = re.findall(r'\[([^\[\]]*)\]</span>', t['to'])[-1]   # the real reference
        mm = re.match(r'(.+) ([א-ת]+), ([א-ת]+)$', ref)
        txt = pasuk(mm.group(1), mm.group(2), mm.group(3)) if mm else None
        if not txt: bad += 1
        T[key] = {'t': txt or '', 'ref': ref}
json.dump({'K': K, 'T': T}, open('/home/claude/build/kitzur_tmp.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(K), len(T), bad, list(T.items())[0])
