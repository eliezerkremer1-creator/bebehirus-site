# -*- coding: utf-8 -*-
# review.py <slug> [perakim]  – the checks that Eliezer asked for on every masechta (each masechta is reviewed three times).
#  R = the Bartenura in the page against the source text, word by word;  P = pesukim the Bartenura names that are not among the pesukim of the perek
#  D = words of a dark stretch that are not in the biur above;  G = a gloss that repeats the words of the Mishnah beside it;  L = everything left light (to be read)
import sys, re, io, os, importlib
SLUG = sys.argv[1]; WH = [int(x) for x in sys.argv[2:] if x.isdigit()]; SHOW = 'L' in sys.argv
sys.argv = ['build.py', SLUG]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
D = B.D; N = lambda s: re.sub(u'[\u0591-\u05c7]', '', re.sub(r'<[^>]+>', ' ', s))
W = lambda s: re.findall(u"[א-ת]+(?:''?[א-ת]+)*", N(s).replace(u'״', "''").replace(u'׳', "'"))
BK = set(u'בראשית שמות ויקרא במדבר דברים יהושע שופטים ישעיה ירמיה יחזקאל הושע יואל עמוס עובדיה יונה מיכה נחום חבקוק צפניה חגי זכריה מלאכי משלי איוב רות איכה קהלת אסתר דניאל עזרא נחמיה תהלים'.split() + [u'שמואל א', u'שמואל ב', u'מלכים א', u'מלכים ב', u'שיר השירים', u'דברי הימים א', u'דברי הימים ב'])
def stem(w):
    w = w.replace("''", '').replace("'", '')
    for p in (u'שה', u'וש', u'ול', u'וב', u'וה', u'ומ', u'דה', u'כש', u'ד', u'ו', u'ש', u'ה', u'ב', u'ל', u'כ', u'מ'):
        if w.startswith(p) and len(w) - len(p) >= 2: w = w[len(p):]; break
    return re.sub(u'[ויא]', '', w)[:4] or w
STOP = set(stem(x) for x in u'הכי קאמר דהיינו היינו כלומר כגון נמי הוא היא הן הם אי לא אלא או אם על של את כל זה זו קמיירי דקאמר וכו הני הך האי תנא מתניתין דתנן ליה לה להו ביה בה מיירי איירי קאי משום'.split())
bad = {'R': 0, 'P': 0, 'D': 0, 'G': 0}
for P in B.PERAKIM:
    if WH and P not in WH: continue
    psk = ' '.join('%s %s;' % (e[2], (e[3] if e[3] else ' '.join(x[0] for x in e[4]))) for e in D.PSK.get(P, []))
    src = B.perek(B.RAV, P)
    for k in range(1, B.NM[P] + 1):
        t = src[k - 1]
        for a, b in B.FIX.get((P, k), []): t = t.replace(a, b)
        t = re.sub(r'\n!\s*\.\s.*', '', re.sub(r'\{[^}]*\}', '', t), flags=re.S)
        html = ' '.join(B.rav_html[(P, k)])
        a, b = W(t), W(html)
        if a != b and u'אין פירוש למשנה זו' not in t: bad['R'] += 1; print('R %d:%d' % (P, k), len(a), len(b))
        pp = re.findall(r'<p class="rv">(.*?)</p>', html, flags=re.S)
        if len(pp) != len(set(pp)): bad['R'] += 1; print('R %d:%d – a paragraph twice' % (P, k))
        last = None
        for m in re.finditer(r"\(([^()]{3,30})\)", N(html) + ' ' + re.sub(u'על פי ', '', N(B.guf(P, k)))):
            r = m.group(1).replace("''", '').replace("'", '').replace(u'"', '').replace(',', ' ').split()
            if not r: continue
            if r[0].startswith(u'שם'): bk = last; pk = r[1] if len(r) > 1 else None
            elif len(r) >= 3 and r[1] in (u'א', u'ב'): bk = r[0] + ' ' + r[1]; pk = r[2]
            else: bk = r[0]; pk = r[1] if len(r) > 1 else None
            if bk not in BK: continue
            last = bk; pk = {u'יו': u'טז', u'יה': u'טו'}.get(pk, pk)
            if pk and ('%s %s;' % (bk, pk)) not in psk and ('%s %s ' % (bk, pk)) not in psk: bad['P'] += 1; print('P %d:%d (%s %s)' % (P, k, bk, pk))
        guf = B.guf(P, k)
        gs = set(stem(w) for w in W(guf))
        for dk in re.findall(r'<span class="dk">(.*?)</span>', html):
            miss = [w for w in W(dk) if stem(w) not in gs and stem(w) not in STOP]
            if miss: bad['D'] += 1; print('D %d:%d' % (P, k), ' '.join(miss), '|', N(dk)[:70])
        for anc, gl in D.GUF.get(P, {}).get(k, []):
            aw = set(w for w in W(anc) if len(w) > 2); rp = [w for w in W(re.sub(r'<small.*?</small>', '', gl)) if w in aw]
            if rp: bad['G'] += 1; print('G %d:%d' % (P, k), anc, '–', gl[:60], '<<', ' '.join(rp))
        if SHOW:
            lt = [N(x).strip() for x in re.findall(r'<span class="lt">(.*?)</span>', html)]
            print('L %d:%d' % (P, k), ' || '.join(x for x in lt if len(x) > 3))
print(SLUG, bad)
