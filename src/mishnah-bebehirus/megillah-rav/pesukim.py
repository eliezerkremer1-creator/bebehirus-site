# -*- coding: utf-8 -*-
# פסוקי הפרק: לכל משנה הפסוקים השייכים לה, בשלמותם, מנוסח המקרא שבאוצריא (ניקוד בלי טעמים).
# Usage: python3 pesukim.py <otzaria-repo>  -> writes pesukim.json  (read by build_guf.py)
import subprocess, sys, re, json, io
REPO = sys.argv[1]
B0 = u'OraytaToOtzaria/ספרים/לא ממויין/מקרא/'
BOOK = {u'בראשית': u'תורה/בראשית', u'שמות': u'תורה/שמות', u'ויקרא': u'תורה/ויקרא', u'במדבר': u'תורה/במדבר', u'דברים': u'תורה/דברים',
        u'יהושע': u'נביאים/יהושע', u'זכריה': u'נביאים/זכריה', u'אסתר': u'כתובים/אסתר', u'נחמיה': u'כתובים/נחמיה',
        u'דברי הימים א': u'כתובים/דברי הימים א'}
_c = {}
def book(b):
    if b not in _c:
        t = subprocess.run(['git', '-C', REPO, 'show', 'HEAD:' + B0 + BOOK[b] + '.txt'], capture_output=True).stdout.decode('utf8')
        d, pk = {}, None
        for ln in t.split('\n'):
            m = re.match(u'<h3>.*פרק-([א-ת]+)</h3>', ln)
            if m: pk = m.group(1); continue
            m = re.match(u'<h4>\\{([א-ת]+)\\}</h4>', ln)
            if m: ps = m.group(1); continue
            if pk and ln.strip() and not ln.startswith('<'): d[(pk, ps)] = ln.strip()
        _c[b] = d
    return _c[b]
def clean(v):
    v = re.sub(u'[\u0591-\u05af\u05bd\u05c0]', '', v)          # te'amim, meteg, paseq
    v = v.replace(u'\u05be', ' ').replace(u'\u05c3', '')          # maqaf -> space, sof pasuk
    v = re.sub(r'\{[^}]*\}|\([^)]*\)|\[[^\]]*\]', '', v)          # parasha marks
    v = re.sub(u'\u05d9[\u05b0-\u05c7]*\u05d4[\u05b0-\u05c7]*\u05d5[\u05b0-\u05c7]*\u05d4[\u05b0-\u05c7]*(?![\u05d0-\u05ea])', u'ה׳', v)   # the Shem is written ה׳
    return re.sub(' +', ' ', v).strip()
# (mishnah, words of the Mishnah the pasuk belongs to, book, perek, [pesukim])
L = [
 (1, u'בארבעה עשר, בחמשה עשר', u'אסתר', u'ט', [u'יז', u'יח', u'יט']),
 (1, u'', u'אסתר', u'ט', [u'כא']),
 (1, u'באחד עשר, בשנים עשר, בשלשה עשר', u'אסתר', u'ט', [u'לא']),
 (1, u'כרכין המוקפין חומה', u'דברים', u'ג', [u'ה']),
 (1, u'מימות יהושע בן נון', u'שמות', u'יז', [u'יד']),
 (2, u'מקדימין', u'אסתר', u'ט', [u'כז']),
 (3, u'זמן עצי כהנים', u'נחמיה', u'י', [u'לה']),
 (3, u'ותשעה באב', u'זכריה', u'ח', [u'יט']),
 (3, u'וחגיגה', u'ויקרא', u'כג', [u'מא']),
 (3, u'והקהל', u'דברים', u'לא', [u'י', u'יא', u'יב']),
 (3, u'ומתנות לאביונים', u'אסתר', u'ט', [u'כב']),
 (4, u'קורין אותה באדר השני', u'אסתר', u'ט', [u'כט']),
 (5, u'אוכל נפש', u'שמות', u'יב', [u'טז']),
 (5, u'זדונו בידי אדם', u'שמות', u'לא', [u'יד']),
 (5, u'זדונו בכרת', u'ויקרא', u'כג', [u'ל']),
 (6, u'המודר', u'במדבר', u'ל', [u'ג']),
 (6, u'חייב באחריותן', u'ויקרא', u'א', [u'ד']),
 (7, u'זב', u'ויקרא', u'טו', [u'ב', u'ג']),
 (7, u'קרבן', u'ויקרא', u'טו', [u'יג', u'יד', u'טו']),
 (7, u'מצורע מוסגר', u'ויקרא', u'יג', [u'ד']),
 (7, u'פריעה ופרימה', u'ויקרא', u'יג', [u'מה']),
 (7, u'תגלחת וצפרים', u'ויקרא', u'יד', [u'ד', u'ח']),
 (8, u'תפילין ומזוזות', u'דברים', u'ו', [u'ו', u'ח', u'ט']),
 (8, u'יונית', u'בראשית', u'ט', [u'כז']),
 (9, u'משוח בשמן המשחה, מרובה בגדים', u'ויקרא', u'כא', [u'י']),
 (9, u'פר הבא על כל המצוות', u'ויקרא', u'ד', [u'ג']),
 (9, u'פר יום הכפורים', u'ויקרא', u'טז', [u'ו']),
 (9, u'ועשירית האיפה', u'ויקרא', u'ו', [u'יג', u'טו']),
 (10, u'במה', u'דברים', u'יב', [u'ח']),
 (10, u'במה גדולה', u'דברי הימים א', u'כא', [u'כט']),
 (11, u'שילה', u'יהושע', u'יח', [u'א']),
 (11, u'בכל הרואה', u'דברים', u'יב', [u'יג']),
 (11, u'יש אחריה היתר… אין אחריה היתר', u'דברים', u'יב', [u'ט']),
]
out = []
for k, lab, b, pk, pss in L:
    d = book(b)
    for ps in pss:
        assert (pk, ps) in d, (b, pk, ps)
    idx = [list(d.keys()).index((pk, ps)) for ps in pss]
    parts, i = [], 0
    while i < len(pss):                      # consecutive pesukim become a range (יז–יט), others are listed (יג, טו)
        j = i
        while j + 1 < len(pss) and idx[j + 1] == idx[j] + 1: j += 1
        parts.append(pss[i] if j == i else u'%s–%s' % (pss[i], pss[j])); i = j + 1
    out.append({'m': k, 'label': lab, 'ref': u'%s %s, %s' % (b, pk, u', '.join(parts)), 'pss': pss, 'verses': [clean(d[(pk, ps)]) for ps in pss]})
json.dump(out, io.open('pesukim.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for o in out: print(o['m'], o['ref'], '|', ' / '.join(o['verses'])[:150])
