# -*- coding: utf-8 -*-
# קורא את התוספתא המנוקדת של הרב דן בארי (ויקיטקסט; tosefta-src/tosefta-wikisource-moed.json) ומחזיר {פרק: [טקסט של כל הלכה]}
import io, re, json
SRC = '/home/claude/mishnah-rav/moed/tosefta-src/tosefta-wikisource-moed.json'
GEM = {}
def gem(s):
    v = 0
    for c in s: v += {u'א':1,u'ב':2,u'ג':3,u'ד':4,u'ה':5,u'ו':6,u'ז':7,u'ח':8,u'ט':9,u'י':10,u'כ':20,u'ל':30,u'מ':40,u'נ':50}[c]
    return v
strip = lambda t: re.sub(u'[\u0591-\u05c7]', '', t)
def load(name):
    w = json.load(io.open(SRC, encoding='utf8'))[u'תוספתא (בארי)/' + name]
    out = {}; notes = {}
    ORD = {u'ראשון':1,u'שני':2,u'שלישי':3,u'רביעי':4,u'חמישי':5,u'ששי':6,u'שישי':6,u'שביעי':7,u'שמיני':8,u'תשיעי':9,u'עשירי':10}
    pn = lambda x: ORD[strip(x).strip()] if strip(x).strip() in ORD else gem(strip(x).strip())
    for m in re.finditer(u'==+[^=\n]*פֶּרֶק ([^=\n]+?) *==+[ \n]*[{][{]ספרות חז"ל מנוקדת ומעוצבת[|](.*?)\n[}][}]', w, re.S):
        body = re.sub(u'[ \n]הלכה ([א-ת]{1,2}) (?=[א-ת])', u'\nהלכה \\1\n', m.group(2)).replace(u'סליקא מסכתא', '')
        P = pn(m.group(1)); hs = re.split(u'\n?הלכה ([א-ת֑-ׇ]+) *\n', u'\n' + body); hs = [strip(x) if i % 2 else x for i, x in enumerate(hs)]; L = []
        for i in range(1, len(hs), 2):
            t = hs[i + 1]
            for n in re.findall(u'<([^<>]*)>', t): notes.setdefault((P, gem(hs[i])), []).append(n)
            for w0, n0_ in re.findall(u'[{][{]ב[|]([^{}|]*)[|]([^{}]*)[}][}]', t): notes.setdefault((P, gem(hs[i])), []).append(strip(w0) + u': ' + n0_)
            t = re.sub(u'[{][{]ב[|]([^{}|]*)[|][^{}]*[}][}]', u'\\1', t)
            t = re.sub(u'[(]//[^()]*[)]', '', t)
            t = re.sub(u'[(]\\[\\[([^\\]]*)\\]\\][)]', lambda x: u'⟦%s⟧' % re.sub(u' ([א-ת]{1,3})$', u', \\1', x.group(1)), t)
            t = re.sub(u'<[^<>]*>', '', t); t = re.sub(u'[{][{][^{}]*[}][}]', '', t)
            t = re.sub(u'[ \n\t]+', ' ', t).strip()
            # מראה מקום שלפני הפסוק עובר אל אחריו, קטן ובלי ניקוד:  (אֶסְתֵּר ט,כח) "פסוק"  ->  ״פסוק״ (אסתר ט, כח)
            def mv(x):
                ref = strip(x.group(1)).replace(',', ', ').replace(u' והלאה', '')
                return u'״%s״ ⟦%s⟧%s' % (x.group(2), ref, x.group(3))
            t = re.sub(u'[(]([^()]*)[)] *"([^"]*)"([.,;:?]?)', mv, t)
            t = re.sub(u'"([^"]*)"', u'״\\1״', t)
            t = re.sub(u',? ?[(]((?:[א-ת֑-ׇ]+ ){1,3}[א-ת]{1,3},[א-ת]{1,3})[)]', lambda x: u' ⟦%s⟧' % strip(x.group(1)).replace(',', ', '), t)
            t = re.sub(u'⟦(.*?)⟧', u'<span class="mq">(\\1)</span>', t)
            t = re.sub(u"'([^']*)'", u'״\\1״', t)
            if gem(hs[i]) != len(L) + 1: print('NUMBERING', name, P, hs[i], 'is item', len(L) + 1)
            L.append(t)
        out[P] = L
    return out, notes
if __name__ == '__main__':
    import sys
    o, n = load(sys.argv[1])
    for P in sorted(o):
        if len(sys.argv) > 2 and P != int(sys.argv[2]): continue
        for k, t in enumerate(o[P], 1): print(P, k, strip(re.sub('<[^>]+>', '', t)), n.get((P, k), ''), '\n')
