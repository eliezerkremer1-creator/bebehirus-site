# בונה את model.json – כל נתוני הסימן (גר"א, מקורות, באר הגולה) לסידור הרציף
import re, json, sys
sys.path.insert(0, '/home/claude/yd18')
from blocks import get_blocks, letters
from model2 import clean_note
import da, db, dc
from bhg_items import get_bhg
B = get_blocks()
for i, b in enumerate(B): b['i'] = i
def badge_split(t):
    m = re.match(r'^(\d+)\s*(.*)$', t)
    if m: return m.group(1), m.group(2)
    return None, t
def full_title(b): return badge_split(b['title'])[1]
def target_for(note, title):
    m = re.search(r'\(עמוד (\d+)\)', note)
    if not m: return None
    pg = int(m.group(1)); lt = letters(re.sub(r'^[א-ת]{1,2} |^°', '', title))
    cands = [b for b in B if b['text'] and pg in b['pages']]
    def score(b):
        L = letters(full_title(b)); k = 0
        while k < min(len(L), len(lt)) and L[k] == lt[k]: k += 1
        return k
    cands.sort(key=lambda b: -score(b))
    return cands[0]['i'] if cands else None
def entry(b, title=None):
    note = clean_note(' '.join(b['note']))
    e = {'title': title or full_title(b), 'note': re.sub(r'\s*\(עמוד \d+\)', '', note).strip(), 'text': ' '.join(b['text'])}
    if e['text']: e['aid'] = f"b{b['i']}"
    else:
        t = target_for(note, e['title']); e['target'] = f"b{t}" if t is not None else None
    return e
order = []
for mod in (da, db, dc):
    for d, t in mod.GRA:
        if d != '#':
            for k in re.findall(r'\{(\w+)\}', t):
                if k not in order: order.append(k)
num = {k: i + 1 for i, k in enumerate(order)}
gra = []
for mod in (da, db, dc):
    for d, t in mod.GRA:
        if d == '#': gra.append(('#', t)); continue
        t = t.replace('ופסק כרב חסדא יעס"ד.', "ופסק כרב חסדא. ועיין סעיף ד'.")
        gra.append((d, re.sub(r'\{(\w+)\}', lambda m: '{%d}' % num[m.group(1)], t)))
notes = {}
for b in B:
    n, t = badge_split(b['title'])
    if n is None: continue
    if n in notes and notes[n].get('aid'): continue
    notes[n] = entry(b)
plain = [b for b in B if badge_split(b['title'])[0] is None]
used = set(); bn = {}
r594 = open('/home/claude/yd18/patch/r594.txt', encoding='utf8').read().strip()
for mod in (da, db, dc):
    for s in sorted(mod.BN):
        for (l, t, n, q) in mod.BN[s]:
            if l == 'לד':
                bn.setdefault(str(s), []).append({'letter': l, 'title': 'שו"ת הרשב"א חלק א\' סימן תקצ"ד', 'note': 'וכעין זה בסימן תרי"ט.', 'text': r594, 'aid': 'r594'}); continue
            if l == 'לה':
                tgt = notes[str(num['c_r620'])]
                bn.setdefault(str(s), []).append({'letter': l, 'title': 'שו"ת הרשב"א חלק א\' סימן תר"כ', 'note': f'לעיל במקורות הגר"א, מקור {num["c_r620"]}.', 'text': '', 'target': tgt.get('aid')}); continue
            lt = letters(t); hit = None
            for b in plain:
                if b['i'] in used: continue
                L = letters(b['title'])
                if lt and lt in L and len(L) - len(lt) <= 12: hit = b; break
            if hit is None: print('NO MATCH', s, l, t); continue
            used.add(hit['i'])
            e = entry(hit, title=t if not hit['text'] or letters(t) == letters(re.sub(r'^[א-ת]{1,2} |^°', '', hit['title'])) else None)
            e['letter'] = l; bn.setdefault(str(s), []).append(e)
for s, lst in bn.items():
    for e in lst:
        e['title'] = re.sub(r'^(°\s*|[א-ת]{1,2} (?=[א-ת"]))', '', e['title']) if not e['title'].startswith(('גמרא','טור','רמב','תורת','רי"ף','ר"ן','משלי','מרדכי','כל בו','הגהות','ספר','רש"י','רא"ש','בית','תשובות','פרישה','שו"ת','משנה','פירוש')) else e['title']
lmap = {}
for mod in (da, db, dc):
    for s, lst in mod.BN.items():
        for (l, t, n, q) in lst:
            if l and l != '°': lmap.setdefault(l, s)
bh = {}
for p, k, txt in get_bhg():
    lab = txt.split()[0]; rest = txt[len(lab):].strip()
    w, _, body = rest.partition(' – ')
    s = lmap[lab] if lab != '°' else (1 if 'אגרה' in body else 8)
    bh.setdefault(str(s), []).append((lab, w, body.rstrip('.')))
# תיקונים לפי שולחן ערוך השלם (פרידמן): באר הגולה אות א' "דף י'", בלי הערה על טעות הדפוס
bn['0'][0]['note'] = ''
bh['0'][0] = (bh['0'][0][0], bh['0'][0][1], bh['0'][0][2].replace('דף י"ח', "דף י'"))
M = {'gra': gra, 'notes': notes, 'bn': bn, 'bh': bh, 'refs': {}}
json.dump(M, open('/home/claude/yd18/flow/model.json', 'w'), ensure_ascii=False, indent=1)
print('model.json:', len(gra), 'gra lines,', len(notes), 'gra sources,', sum(len(v) for v in bn.values()), 'bhg sources')
