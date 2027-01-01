# -*- coding: utf-8 -*-
# בונה את דף התוספתא (index.html) באותה צורה של דפי המשנה: למעלה התוספתא עם ביאור משולב, למטה המקורות.
# Usage: python3 tosefta.py megillah
import io, re, sys, importlib
slug = sys.argv[1]; D = importlib.import_module('tosefta_' + slug)
OUT = '/home/claude/mishnah-rav/moed/tosefta-%s/' % slug
HEB = [u'א',u'ב',u'ג',u'ד',u'ה',u'ו',u'ז',u'ח',u'ט',u'י',u'יא',u'יב',u'יג',u'יד',u'טו',u'טז',u'יז',u'יח',u'יט',u'כ',u'כא',u'כב',u'כג',u'כד',u'כה',u'כו',u'כז',u'כח',u'כט',u'ל',u'לא',u'לב',u'לג',u'לד',u'לה',u'לו',u'לז',u'לח',u'לט',u'מ',u'מא',u'מב',u'מג',u'מד',u'מה',u'מו',u'מז',u'מח',u'מט',u'נ']
nrm = lambda t: re.sub(u'[^\u05d0-\u05ea]', '', re.sub(u'[\u0591-\u05c7]', '', re.sub('<[^>]+>', '', t)))
cache = {}; bad = 0
def chk(f, q):
    global bad
    if f not in cache: cache[f] = nrm(io.open(f, encoding='utf8').read())
    if nrm(q) not in cache[f]: bad += 1; print('NOT FOUND:', f.split('/')[-1], q)
# ---- פרקים שאינם כתובים ביד ב-GUF: הנוסח המנוקד מן הקובץ, והביאורים (GL) נכנסים אחרי העוגן
if getattr(D, 'TEXT', None):
    import tos_text
    TX, TNOTES = tos_text.load(D.TEXT)
    n0 = lambda w: re.sub(u'[^\u05d0-\u05ea]', '', re.sub(u'[\u0591-\u05c7]', '', re.sub('<[^>]+>', '', w)))
    for P in sorted(TX):
        if P in D.GUF:      # פרק שהוקלד ביד: בודקים אותו מול הקובץ, אות וניקוד
            a1 = u' '.join(w for hal in D.GUF[P] for b, x, n in hal for w in re.sub('<span class="mq">.*?</span>', '', b).split()); a2 = u' '.join(w for t in TX[P] for w in re.sub('<span class="mq">.*?</span>', '', t).split())
            f = lambda t: re.sub(u'[^\u05d0-\u05ea\u05b0-\u05c7 ]', '', t).split()
            d = [(x, y) for x, y in zip(f(a1), f(a2)) if x != y]
            print('typed perek', P, 'words', len(f(a1)), len(f(a2)), 'different', len(d), d[:8]); continue
        hals = []
        for k, t in enumerate(TX[P], 1):
            sp = []; t2 = re.sub('<span class="mq">.*?</span>', lambda m: sp.append(m.group(0)) or u'\u0001%d\u0001' % (len(sp) - 1), t)
            tk = t2.split(' '); nk = [n0(w) if u'\u0001' not in w else '' for w in tk]; pos = 0; hal = []; carry = u''
            def emit(i0, i1, gloss, srcs):
                global carry
                b = carry + u' '.join(tk[i0:i1]); carry = u''
                m = re.search(u'[.,;:?!]+$', b)
                if m and gloss is not None: carry = m.group(0) + u' '; b = b[:m.start()]
                b = re.sub(u'\u0001(\d+)\u0001', lambda m: sp[int(m.group(1))], b)
                if gloss and gloss.startswith('@'): hal.append((b + u' <span class="mq">(%s)</span>' % gloss[1:], u'', srcs))
                else: hal.append((b, gloss or u'', srcs))
            for anc, gloss, srcs in D.GL.get((P, k), []):
                aw = [n0(w) for w in anc.split()]; hit = -1
                for i in range(pos, len(tk) - len(aw) + 1):
                    if nk[i:i + len(aw)] == aw: hit = i + len(aw); break
                assert hit > 0, ('anchor not found', P, k, anc)
                emit(pos, hit, gloss, srcs); pos = hit
            if pos < len(tk): emit(pos, len(tk), None, [])
            elif carry.strip(): hal.append((carry.strip(), u'', []))
            hals.append(hal)
        D.GUF[P] = hals
# ---- השוואה אוטומטית לדפוס וילנא: שינויי לשון של ממש (לא כתיב מלא/חסר, לא ראשי תיבות, לא ין/ים), ומספר ההלכה שם
import difflib
EXP = {u'רשב"א': u'רבי שמעון בן אלעזר', u'אר"ש': u'אמר רבי שמעון', u'בר"מ': u'ברבי מאיר', u'י"ח': u'ידי חובתן', u'בד"א': u'במה דברים אמורים', u'שר"ח': u'שראש חדש', u'בר"ח': u'בראש חדש', u'בע"ש': u'בערב שבת', u'יו"ט': u'יום טוב', u'ביו"ט': u'ביום טוב', u'ביוה"כ': u'ביום הכפורים', u'בר"ה': u'בראש השנה', u'וי"א': u'ויש אומרים', u'ה"ז': u'הרי זה', u"פ'": u'פרשת', u"ה'": u'יי', u"וה'": u'ויי', u"ואפי'": u'ואפילו', u'ע"פ': u'על פי', u'אעפ"כ': u'אף על פי כן', u'וכו\'': u'', u'ב"ד': u'בית דין', u'ת"ל': u'תלמוד לומר', u'שנא\'': u'שנאמר', u'א"כ': u'אם כן', u'מ"מ': u'מכל מקום', u'כ"ש': u'כל שכן', u'ר"ע': u'רבי עקיבא', u'ריב"ז': u'רבן יוחנן בן זכאי', u'אמ"ר': u'אמר רבי', u'רה"ר': u'רשות הרבים', u'רה"י': u'רשות היחיד', u'בעה"ב': u'בעל הבית', u'חכ"א': u'וחכמים אומרים', u'אא"כ': u'אלא אם כן', u"ר'": u'רבי', u'ר"מ': u'רבי מאיר', u'ר"א': u'רבי אליעזר', u'אע"פ': u'אף על פי', u'ט"ב': u'תשעה באב', u"ל'": u'שלשים', u"ד'": u'ארבעה', u"בד'": u'בארבעה', u"א'": u'אחד', u"וגו'": u'', u'בהכ"נ': u'בית הכנסת', u'ר"ש': u'רבי שמעון', u'ר"י': u'רבי יהודה', u'רשב"ג': u'רבן שמעון בן גמליאל', u'ב"ש': u'בית שמאי', u'ב"ה': u'בית הלל', u'אפי\'': u'אפילו', u'א"ר': u'אמר רבי', u'יוה"כ': u'יום הכפורים', u'ק"ש': u'קריאת שמע', u'ר"ח': u'ראש חדש', u'י"ט': u'יום טוב', u'ע"ש': u'ערב שבת', u'א"ל': u'אמר לו', u'ס"ת': u'ספר תורה', u'ע"ג': u'על גבי', u'ע"י': u'על ידי', u'שנא\'': u'שנאמר', u'אומ\'': u'אומר', u'ר"ג': u'רבן גמליאל', u'ת"ח': u'תלמיד חכם', u'כ"ג': u'כהן גדול'}
NAME = {u'יוסה': u'יוסי', u'ליעזר': u'אליעזר', u'לעזר': u'אלעזר', u'נחוניה': u'נחוניא', u'בי': u'בר', u'ברבי': u'בר', u'משם': u'משום', u'במי': u'במה', u'מכן': u'מכאן', u'קרית': u'קריאת', u'עקיבה': u'עקיבא', u'שיני': u'שני', u'רשי': u'רשאי'}
def key(w):
    w = re.sub(u'[^\u05d0-\u05ea]', '', re.sub(u'[\u0591-\u05c7]', '', w)); w = NAME.get(w, w)
    w = w.replace(u'ו', '').replace(u'י', '')
    return w.translate({ord(u'ם'): u'מ', ord(u'ן'): u'מ', ord(u'ך'): u'כ', ord(u'ף'): u'פ', ord(u'ץ'): u'צ'}) if w else w
def toks(t):
    out = []
    for w in t.replace(u'\u05be', ' ').split():
        for x in EXP.get(w.strip(u'[]().,:;'), w).split():
            if key(x): out.append(x)
    return out
def vilna(P):
    t = re.sub('<[^>]+>', '', io.open(D.VF, encoding='utf8').read()); ps = re.split(u'\nפרק [א-ת]+\n', t)
    hs = re.split(u'(?:^|\n)[(]([א-ת]{1,2})[)] ', ps[P]); W = []; H = []
    for i in range(1, len(hs), 2):
        for w in toks(re.sub(u'[(][^()]*[)]', '', hs[i + 1].replace(u'של ', u'של'))): W.append(w); H.append(hs[i])
    return W, H
def autonus(P):
    VW, VH = vilna(P); MW = []; MH = []
    for k, hal in enumerate(D.GUF[P]):
        t = re.sub('<span class="mq">.*?</span>', '', u' '.join(b for b, x, n in hal)); t = re.sub(u'[\u0591-\u05c7״]', '', t).replace(u'אי זו ', u'איזו ').replace(u'אי זהו ', u'איזהו ').replace(u'אי זה ', u'איזה ')
        for w in toks(t.replace(u'של ', u'של')): MW.append(w.strip(u'.,:;?!')); MH.append(k)
    sm = difflib.SequenceMatcher(None, [key(w) for w in MW], [key(w) for w in VW], autojunk=False)
    notes = {}; vnum = {}
    for tag, a, b2, c, d in sm.get_opcodes():
        if tag == 'equal':
            for i in range(b2 - a): vnum.setdefault(MH[a + i], []).append(VH[c + i])
            continue
        k = MH[min(a, len(MH) - 1)] if a < b2 or a == 0 else MH[a - 1]
        m, v = u' '.join(MW[a:b2]), u' '.join(VW[c:d]).replace('[', '').replace(']', '')
        km, kv = [key(w) for w in MW[a:b2]], [key(w) for w in VW[c:d]]
        strip = lambda x: re.sub(u'^[השבלומכד]+', '', x).replace(u'א', '')
        if tag == 'replace' and len(km) == len(kv) and all(strip(x) == strip(y) or x in y or y in x for x, y in zip(km, kv)): continue   # ה״א הידיעה, שי״ן, בי״ת וכדומה – אינו שינוי של ממש
        if tag != 'replace' and all(x in (u'כל', u'את', u'של', u'הוא', u'אלא') for x in (km or kv)): continue
        if tag == 'replace': n = u'״%s״ – שם: ״%s״' % (m, v)
        elif tag == 'delete': n = u'״%s״ – אינו שם' % m
        else: n = u'אחרי ״%s״ נוסף שם: ״%s״' % (u' '.join(MW[max(0, a - 2):a]), v)
        notes.setdefault(k, []).append(n)
    num = {}
    for k, v in vnum.items():
        u = sorted(set(v), key=lambda x: HEB.index(x)); num[k] = u[0] if len(u) == 1 else u'%s–%s' % (u[0], u[-1])
    return notes, num
used = set(); body = []
import json, os
PSK = json.load(io.open(OUT + 'pesukim.json', encoding='utf8')) if os.path.exists(OUT + 'pesukim.json') else []   # made by tos_pesukim.py from the Tanach text
def psk(P, k):
    # פסוקי הפרק, כמו במשנה: הפסוקים של כל הלכה, בשלמותם ובטעמיהם, זה אחר זה
    run = u''
    for e in PSK:
        if e['p'] != P or e['m'] != k: continue
        vs = u' '.join((u'<span class="pn">%s</span> ' % p if len(e['pss']) > 1 else u'') + v for p, v in zip(e['pss'], e['verses']))
        run += u'<span class="pe">%s<span class="ps">%s</span> <span class="src">(%s)</span></span> ' % ((u'<span class="pl">%s:</span> ' % e['label']) if e['label'] else u'', vs, e['ref'])
    return run
def rt(hal):
    # ראשי תיבות לחזרה בעל פה, כמו במשנה: האות הראשונה של כל מילה, עם הפיסוק של התוספתא
    t = u' '.join(b for b, x, n in hal); t = re.sub('<span class="mq">.*?</span>', '', t)
    t = re.sub(u'[\u0591-\u05c7]', '', t).replace(u'\u05be', ' '); t = re.sub(u' +([.,;:?])', u'\\1', t); out = []
    for w in t.split():
        m = re.search(u'[\u05d0-\u05ea]', w)
        if not m: continue
        out.append(m.group(0) + ''.join(c for c in w[m.start():] if c in ',.;:?'))
    return ' '.join(out)
css = re.search(r'<style>(.*?)</style>', io.open('/home/claude/mishnah-rav/index.html', encoding='utf8').read(), re.S).group(1)
css += u'\n.fn{font-family:"David Libre",serif;font-size:11px;font-weight:400;vertical-align:super;line-height:0;color:var(--lt);margin:0 1px}\n.mq{font-family:"David Libre",serif;font-size:12.5px;font-weight:400;color:var(--lt)}\n.rav::before{content:"מקורות"}\n.rv .dh{margin-left:3px}\n.rv.hag{border-right:3px double var(--fg);padding-right:6px}\n@media print{.fn{font-size:7pt}.mq{font-size:8pt}}\n'
for P in sorted(D.GUF):
    body.append(u'<h2 class="prk" id="p%d">תוספתא · פרק %s</h2>' % (P, HEB[P-1]))
    _pk = u''.join(u'<p class="pk" data-m="%s">%s%s</p>\n' % (HEB[k-1], u'<span class="rtn">%s</span> ' % HEB[k-1], x) for k in range(1, len(D.GUF[P]) + 1) for x in [psk(P, k)] if x)
    if _pk: body.append(u'<section class="x" id="p%d-psk">\n<h2>פסוקי הפרק</h2>\n%s</section>\n' % (P, _pk))
    AN = autonus(P)
    for k, hal in enumerate(D.GUF[P], 1):
        g = []; ns = []
        for b, x, n in hal:
            fn = u''.join(u'<span class="fn">%d</span>' % i for i in n); ns += n
            if b in (u'.', u',', u';', u':', u'?', u'!'): g.append(('P', b)); continue
            s = u'<b>%s</b>' % b
            if x: s += u' <span class="g">– %s%s –</span>' % (x, fn)
            else: s += fn
            g.append(('S', s))
        o = u''
        for t, s in g:
            if t == 'P': o = re.sub(u' –</span>$', u'</span>', o) if False else o; o += u'<b>%s</b>' % s
            else: o += (u' ' if o else u'') + s
        o = re.sub(u' –</span>(?= ?<b>[.,;:?!])', u'</span>', o)     # ביאור בסוף משפט: בלי מקף סוגר לפני הנקודה
        o = re.sub(u'</b> <b>([.,])', u'</b><b>\\1', o).replace(u'</span> <b>.', u'</span><b>.').replace(u'</span> <b>,', u'</span><b>,')
        rv = []
        for i in ns:
            if i in used: continue
            used.add(i); ref, qs = D.SRC[i]
            for f, q in qs: chk(f, q)
            rv.append(u'<p class="rv"><b class="dh">%d</b> %s</p>' % (i, ref % tuple(q for f, q in qs) if qs else ref))
        # שני סוגי הערות (אליעזר, י״א טבת תשפ״ז): (1) מקורות הפירוש, ממוספרים; (2) שינויים מנוסח וילנא – כולל מספר ההלכה שם כשהוא שונה
        man = getattr(D, 'NUS', {}).get(P, []); parts = []
        vn = AN[1].get(k - 1)
        if vn and vn != HEB[k-1]: parts.append(u'שם זו הלכה %s.' % vn)
        ov = getattr(D, 'NUSK', {}).get((P, k))
        if ov:
            for f, q in ov[1]: chk(f, q)
            parts.append(ov[0] % tuple(q for f, q in ov[1]))
        elif k - 1 < len(man):
            for kd, fmt, qs in man[k-1]:
                for f, q in qs: chk(f, q)
                parts.append(fmt % tuple(q for f, q in qs))
        elif AN[0].get(k - 1): parts.append(u'; '.join(AN[0][k - 1]) + u'.')
        if parts: rv.append(u'<p class="rv nus"><b class="dh">נוסח וילנא:</b> %s</p>' % u' '.join(parts))
        body.append(u'<section class="m" id="p%d-m%d">\n<h2>הלכה %s%s</h2>\n<p class="guf">%s</p>\n<p class="rt"><span class="rtl">ראשי תיבות</span> %s</p>\n<div class="rav">\n%s\n</div>\n</section>\n' % (P, k, HEB[k-1], u'', o, rt(hal), u'\n'.join(rv)))
    body.append(u'<section class="x" id="p%d-rtp">\n<h2>ראשי תיבות של כל הפרק</h2>\n<p class="rt all">%s</p>\n</section>\n' % (P, u' '.join(u'<span class="rtn">%s</span> %s' % (HEB[k], rt(h)) for k, h in enumerate(D.GUF[P]))))
PN = sorted(D.GUF)
if getattr(D, 'DONE', False):
    body.append(u'<section class="x" id="rtm">\n<h2>ראשי תיבות של כל המסכת</h2>\n%s</section>\n' % u''.join(u'<p class="rt all"><span class="rtl">פרק %s</span> %s</p>\n' % (HEB[P-1], u' '.join(u'<span class="rtn">%s</span> %s' % (HEB[k], rt(h)) for k, h in enumerate(D.GUF[P]))) for P in PN))
    mg = io.open('/home/claude/mishnah-rav/index.html', encoding='utf8').read()
    body.append(u'<section class="x" id="chz">%s</section>\n' % re.search(r'<section class="x" id="chz">(.*?)</section>', mg, re.S).group(1))
miss = set(D.SRC) - used
html = u'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>תוספתא בבהירות – מסכת %s</title>
<style>%s</style></head><body><main>
<header><div class="bsd">בס״ד</div><h1>תוספתא בבהירות</h1><div class="sub">מסכת %s</div></header>
<p class="legend">למעלה התוספתא עם <b>ביאור משולב</b> מדברי הגמרא והמפרשים; למטה מקורות הפירוש, ותחתיהם, בחלק לעצמו, השינויים מנוסח וילנא. הנוסח: כתב יד וינה, מנוקד בידי הרב דן בארי.</p>
%s
</main></body></html>''' % (D.TITLE, css, D.TITLE, u'\n'.join(body))
io.open(OUT + 'index.html', 'w', encoding='utf8').write(html)
print('halachos', sum(len(v) for v in D.GUF.values()), 'sources', len(used), 'unused', sorted(miss), 'bad quotes', bad)
