# -*- coding: utf-8 -*-
# משנה בבהירות – שאר סדר מועד. Usage: python3 build.py <slug>   (data in data_<slug>.py, texts in ../src, output in ../<slug>/index.html)
import io, os, re, sys, importlib
SLUG = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
D = importlib.import_module('data_' + SLUG)
OUT = os.path.join(ROOT, SLUG, ''); os.makedirs(OUT, exist_ok=True)
MISH, RAV = [os.path.join(ROOT, 'src', SLUG + x) for x in ('_mish.txt', '_rav.txt')]
TITLE, DARK, GUF = D.TITLE, D.DARK, D.GUF
MREFS, MOVE, FIX = [getattr(D, x, {}) for x in ('MREFS', 'MOVE', 'FIX')]
PERAKIM = sorted(DARK)
def gem(n):
    if n in (15, 16): return u'ט' + (u'ו' if n == 15 else u'ז')
    return ([''] + list(u'יכלמ'))[n // 10] + ([''] + list(u'אבגדהוזחט'))[n % 10]
HEB = [gem(n) for n in range(1, 41)]
NM = {}                   # number of mishnayos in each perek

def perek(path, n):
    s = io.open(path, encoding='utf8').read()
    idx = [m.start() for m in re.finditer('<h2>', s)] + [len(s)]
    return re.split(r'<h3>[^<]*</h3>', s[idx[n - 1]:idx[n]])[1:]

# ---------- Mishnah
mish_html = {}
mish_run = {}
def _mish(P, k, t):
    for a, b in getattr(D, 'MFIX', {}).get((P, k), []):     # clear typing errors in the source text of the Mishnah
        assert a in t, (P, k, a); t = t.replace(a, b)
    t = re.sub(u'לּ(?=[ :.,])', u'ל', t)   # a stray dagesh in a final lamed in the source text (כל הלילה, מגילה ב, ו)
    t = re.sub(r'\{[^}]*\}', '', re.sub(r'<[^>]+>', '', t)).strip()
    toks = t.split()
    mish_run[(P, k)] = re.sub(r' ([,.:])', r'\1', ' '.join(toks)).rstrip(':').rstrip().rstrip('.') + '.'
for P in PERAKIM:
    ms = perek(MISH, P); NM[P] = len(ms)
    for k, t in enumerate(ms, 1): _mish(P, k, t)

# ---------- Bartenura
rav_html = {}
def _rav(P, k, t):
    for a, b in FIX.get((P, k), []):
        assert a in t, (P, k, a); t = t.replace(a, b)
    t = re.sub(r'\{[^}]*\}', '', t).strip()
    t = re.sub(r'\n!\s*\.\s.*', '', t, flags=re.S)      # the source text repeats the whole paragraph after '! .' (תענית א, א)
    t = t.replace(u'</b> !', u'</b>')          # a stray mark of the source text after two dibburim hamaschilim (מגילה ד, י)
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' ([,.:])', r'\1', t)
    segs = re.findall(r'<b>(.*?)</b>\.?\s*(.*?)(?=<b>|$)', t, flags=re.S)
    assert segs or u'אין פירוש למשנה זו' in t, k      # a mishnah with no Bartenura
    darks = list(DARK[P].get(k, [])); paras = []
    for dh, body in segs:
        body = body.strip().rstrip(':').strip()
        marked, pos = '', 0
        while darks:
            d = re.sub(r' ([,.:])', r'\1', re.sub(r'\s+', ' ', darks[0]))
            if u'…' in d:                      # 'beginning…end': the whole stretch between them (shorthand in the data file)
                d1, d2 = d.split(u'…'); i1 = body.find(d1, pos); i2 = body.find(d2, i1 + len(d1)) if i1 >= 0 else -1
                d = body[i1:i2 + len(d2)] if i1 >= 0 and i2 >= 0 else d
            at = body.find(d, pos)
            if at < 0: break
            marked += '<span class="lt">%s</span>' % body[pos:at] if body[pos:at].strip() else body[pos:at]
            marked += '<span class="dk">%s</span>' % d
            pos = at + len(d); darks.pop(0)
        rest = body[pos:]
        marked += ('<span class="lt">%s</span>' % rest) if rest.strip() else rest
        if body and not body.endswith('.'): marked += '.'
        paras.append('<p class="rv"><b class="dh">%s.</b> %s</p>' % (dh.strip(), marked))
    assert not darks, (P, k, darks)
    rav_html[(P, k)] = paras
for P in PERAKIM:
    for k, t in enumerate(perek(RAV, P), 1): _rav(P, k, t)

CSS = '''
@font-face{font-family:"Keter YG";src:url("fonts/KeterYG-Bold.ttf") format("truetype");font-weight:700;font-display:swap}
@font-face{font-family:"Keter YG";src:url("fonts/KeterYG-Medium.ttf") format("truetype");font-weight:500;font-display:swap}
@font-face{font-family:"Frank Ruhl Libre";src:url("fonts/FrankRuhlLibre[wght].ttf") format("truetype");font-weight:300 900;font-display:swap}
@font-face{font-family:"David Libre";src:url("fonts/DavidLibre-Regular.ttf") format("truetype");font-weight:400;font-display:swap}
@font-face{font-family:"David Libre";src:url("fonts/DavidLibre-Bold.ttf") format("truetype");font-weight:700;font-display:swap}
:root{--bg:#fff;--fg:#111;--lt:#6f6f6f;--line:#bbb;--soft:#f4f1ea}
@media (prefers-color-scheme:dark){:root{--bg:#16150f;--fg:#f1ede3;--lt:#9a968c;--line:#444;--soft:#22201a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:"David Libre",serif;font-size:19px;line-height:1.6;direction:rtl}
main{max-width:1050px;margin:0 auto;padding:18px 16px 80px}
header{text-align:center;border-bottom:1px solid var(--fg);padding-bottom:12px;margin-bottom:10px}
header .bsd{font-size:13px;text-align:left;color:var(--lt)}
header h1{font-family:"Frank Ruhl Libre",serif;font-size:40px;margin:4px 0 0;font-weight:700}
header .sub{font-family:"Frank Ruhl Libre",serif;font-size:20px}
.legend{font-size:15px;color:var(--lt);text-align:center;margin:8px 0 22px}
.legend b{color:var(--fg)}
.m{border-top:3px double var(--line);padding:12px 0 2px;margin-top:14px}
.m h2{font-family:"Frank Ruhl Libre",serif;font-size:21px;margin:0 0 6px;font-weight:700}
.guf{margin:0 0 12px;text-align:justify;line-height:1.75}
.guf b{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:700;font-size:25px}
.guf .g{font-size:19px}
.rt{margin:0 0 12px;font-family:"Frank Ruhl Libre",serif;font-size:17px;letter-spacing:.06em;line-height:1.7;color:var(--fg)}
.rtl{margin-right:2px;font-size:12px;letter-spacing:0;color:var(--lt);border:1px solid var(--line);padding:0 6px;margin-left:6px}
.rtn{margin-right:2px;font-weight:700;border:1px solid var(--fg);padding:0 5px;letter-spacing:0;font-size:13px}
.pk{margin:0 0 8px;text-align:justify;line-height:1.7;font-size:18px}
.skip{margin:0 0 12px;font-size:15px}
.ps{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:500;font-size:20px;line-height:1.9}
.pl{font-weight:700;font-size:15px}
.pn{font-size:11px;color:var(--lt)}
.pk .src{font-size:12.5px;color:var(--lt)}
.prk{font-family:"Frank Ruhl Libre",serif;font-size:30px;text-align:center;margin:34px 0 4px;border-top:4px double var(--fg);padding-top:14px}
.pnav{text-align:center;font-family:"Frank Ruhl Libre",serif;font-size:16px;margin:6px 0}
.pnav a{color:inherit}
.x{border-top:3px double var(--line);padding:12px 0 2px;margin-top:14px}
.x h2{font-family:"Frank Ruhl Libre",serif;font-size:21px;margin:0 0 6px;font-weight:700}
.mam{text-align:center;font-family:"Frank Ruhl Libre",serif;font-size:21px;font-weight:700;margin:6px 0 12px}
.mam .src{font-weight:400;font-size:14px;color:var(--lt)}
.grid{display:grid;grid-template-columns:repeat(17,1fr);gap:4px;direction:rtl}
.grid .c{border:1px solid var(--fg);aspect-ratio:1;display:flex;align-items:flex-start;justify-content:flex-start;font-size:9px;color:var(--lt);padding:1px 2px}
.rav{border-top:1px solid var(--line);padding-top:8px}
.rav::before{content:"רבי עובדיה מברטנורא";display:block;font-family:"Frank Ruhl Libre",serif;font-size:13px;color:var(--lt);margin-bottom:4px}
.rv{margin:0 0 5px;text-align:justify;font-size:16.5px;line-height:1.5}
.dh{font-family:"Frank Ruhl Libre",serif;font-weight:700}
.dk{font-weight:700}
.lt{color:var(--lt)}
@page{size:A4;margin:15mm}
@media print{
 :root{--bg:#fff;--fg:#000;--lt:#4a4a4a;--line:#777}
 body{font-size:11pt;line-height:1.5}
 main{max-width:none;padding:0}
 header{padding-bottom:2mm;margin-bottom:1mm}
 header h1{font-size:24pt;margin:0}header .sub{font-size:13pt}
 .legend{font-size:9pt;margin:1.5mm 0 1mm}
 .m{padding:2mm 0 0;margin-top:3mm;border-top:1.5pt double var(--line)}
 .m h2{font-size:12pt;break-after:avoid;margin:0 0 1mm}
 .guf{line-height:1.6;margin-bottom:2mm;orphans:2;widows:2}
 .guf b{font-size:15pt}.guf .g{font-size:11.5pt}
 .rt{font-size:10.5pt;margin-bottom:2mm}.rtl{font-size:7.5pt}.rtn{font-size:8.5pt}
 .x{padding:2mm 0 0;margin-top:3mm;border-top:1.5pt double var(--line);break-inside:avoid}.x h2{font-size:12pt}.mam{font-size:14pt}.grid .c{font-size:6pt}
 .rav{column-count:2;column-gap:7mm;padding-top:1.5mm;border-top:.6pt solid var(--line)}
 .rav::before{display:none}
 .rv{font-size:9.8pt;line-height:1.4;margin-bottom:.8mm;orphans:2;widows:2}
}
'''
def guf(P, k):
    import unicodedata as U
    t, pos, out = mish_run[(P, k)], 0, ''
    for anc, g in GUF[P].get(k, []):
        # the anchor is written without nikud; the punctuation after it is replaced by the gloss's own
        rx = u'\\s+'.join(u''.join(re.escape(c) + u'[\u0591-\u05c7]*' for c in wd) for wd in anc.split()) + u'(?![\u05d0-\u05ea])'
        m = re.compile(u'(?<![\u05d0-\u05ea\u0591-\u05c7])' + rx).search(t, pos); assert m, (P, k, anc, re.sub(u'[\u0591-\u05c7]', '', t[pos:]))
        end = m.end(); p = ''
        if end < len(t) and t[end] in ',.': p = t[end]; end += 1
        out += '<b>%s</b>' % t[pos:end - len(p)]
        last = end >= len(t)
        out += ' <span class="g">– %s%s</span> ' % (g, '.' if (p == '.' or last) else ' –')
        pos = end
    if t[pos:].strip(): out += '<b>%s</b>' % t[pos:].strip()
    out = re.sub(u'\\(([א-ת "\'׳״]+)\\)', u'</b><small class="rf">(\\1)</small><b>', out)
    # the source text puts the mareh makom before the pasuk; like all the others it comes after it
    for src, ref, words in MOVE.get((P, k), []):       # src: the ref as the source text has it (perek only); ref: the full one; words: the end of the pasuk
        tag = u'</b><small class="rf">(%s)</small><b>' % src
        assert out.count(tag) == 1, (P, k, src, out[-900:]); out = re.sub(' ?' + re.escape(tag) + '(?=[,.])', '', out).replace(tag, '')
        m = re.search(u'\\s+'.join(u''.join(c + u'[\u0591-\u05c7]*' for c in wd) for wd in words.split()), out)
        assert m, (P, k, words); out = out[:m.end()] + u'</b> <small class="rf">(%s)</small><b>' % ref + out[m.end():]
    for words, ref in MREFS.get((P, k), []):          # a pasuk the Mishnah itself quotes: its mareh makom, small, right after the words
        rx = u'\\s+'.join(u''.join(c + u'[\u0591-\u05c7]*' for c in wd) for wd in words.split())
        m = re.search(rx, out)
        assert m, (P, k, words)
        out = out[:m.end()] + u'</b> <small class="rf">(%s)</small><b>' % ref + out[m.end():]   # a mareh makom inside the Mishnah text (no nikud): set small
    return out
def rt(P, k):
    # rashei teivos of the whole Mishnah, for chazara be'al peh: the first letter of every word, the Mishnah's own punctuation kept
    t = re.sub(u'\\([א-ת "\'׳״]+\\)', '', mish_run[(P, k)])          # a mareh makom inside the Mishnah text is not part of the Mishnah
    t = re.sub(u'[\u0591-\u05c7]', '', t).replace(u'\u05be', ' ')
    out = []
    for w in t.split():
        pre = '(' if w.startswith('(') else ''
        m = re.search(u'[\u05d0-\u05ea]', w)
        if not m: continue
        suf = ''.join(c for c in w[m.start():] if c in ',.)')
        out.append(pre + m.group(0) + suf)
    return ' '.join(out)
import json
PSK = json.load(io.open(OUT + 'pesukim.json', encoding='utf8'))    # made by pesukim.py from the Tanach text
def psk(P, k):
    # a list of paragraphs: every whole kriya has its own paragraph (with its name above it), the single pesukim run together
    paras, run = [], ''
    for e in PSK:
        if e.get('p', 1) != P or e['m'] != k: continue
        vs = ' '.join(('<span class="pn">%s</span> ' % p if len(e['pss']) > 1 else '') + v for p, v in zip(e['pss'], e['verses']))
        x = '<span class="pe">%s<span class="ps">%s</span> <span class="src">(%s)</span></span> ' % (('<span class="pl">%s:</span> ' % e['label']) if e['label'] else '', vs, e['ref'])
        if e.get('kriya'):
            if run: paras.append(run); run = ''
            paras.append(x)
        else: run += x
    if run: paras.append(run)
    return paras
PN = [gem(n) for n in range(1, 40)]
body = '<nav class="pnav">%s</nav>\n' % ' · '.join('<a href="#p%d">פרק %s</a>' % (P, PN[P - 1]) for P in PERAKIM)
for P in PERAKIM:
    R = range(1, NM[P] + 1)
    body += '<h2 class="prk" id="p%d">פרק %s</h2>\n' % (P, PN[P - 1])
    if any(psk(P, k) for k in R): body += '<section class="x" id="p%d-psk">\n<h2>פסוקי הפרק</h2>\n<p class="skip"><a href="#p%d-m1">אל המשניות ↓</a></p>\n%s</section>\n\n' % (P, P, ''.join('<p class="pk" data-m="%s">%s%s</p>\n' % (HEB[k - 1], '<span class="rtn">%s</span> ' % HEB[k - 1] if n == 0 else '', x) for k in R for n, x in enumerate(psk(P, k))))
    for k in R:
        # top: the Mishnah in one piece with the biur woven in, then its rashei teivos; beneath: the whole Rav, the explaining parts darker
        body += '<section class="m" id="p%d-m%d">\n<h2>משנה %s</h2>\n<p class="guf">%s</p>\n<p class="rt"><span class="rtl">ראשי תיבות</span> %s</p>\n<div class="rav">\n%s\n</div>\n</section>\n\n' % (P, k, HEB[k - 1], guf(P, k), rt(P, k), '\n'.join(rav_html[(P, k)]))
    body += '<section class="x" id="p%d-rtp">\n<h2>ראשי תיבות של כל הפרק</h2>\n<p class="rt all">%s</p>\n</section>\n\n' % (P, ' '.join('<span class="rtn">%s</span> %s' % (HEB[k - 1], rt(P, k)) for k in R))
# the chazara chart (its place is the end of the masechta): 101 boxes, under the ma'amar Chazal (Chagiga 9b, checked in the Gemara text)
body += '<section class="x" id="rtm">\n<h2>ראשי תיבות של כל המסכת</h2>\n%s</section>\n\n' % ''.join('<p class="rt all"><span class="rtl">פרק %s</span> %s</p>\n' % (PN[P - 1], ' '.join('<span class="rtn">%s</span> %s' % (HEB[k - 1], rt(P, k)) for k in range(1, NM[P] + 1))) for P in PERAKIM)
body += '<section class="x" id="chz">\n<h2>חזרות</h2>\n<p class="mam">״אינו דומה שונה פרקו מאה פעמים לשונה פרקו מאה ואחד״ <span class="src">(חגיגה ט:)</span></p>\n<div class="grid">%s</div>\n</section>\n\n' % ''.join('<span class="c">%d</span>' % n for n in range(1, 102))
html = '''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>משנה בבהירות – מסכת MASECHTA</title>
<meta name="claude:search" content="משנה בבהירות, מסכת MASECHTA: המשנה באות כתר עם ביאור משולב מן הרע״ב, ותחתיה פירוש הרע״ב במלואו, פסוקי הפרק, ראשי תיבות וחזרות.">
<style>%s</style></head><body><main>
<header><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">מסכת MASECHTA</div></header>
<p class="legend">למעלה המשנה עם ביאור משולב, מדברי רבי עובדיה מברטנורא. תחתיה פירושו במלואו: <b>באות כהה</b> – פירוש דברי המשנה עצמה, שממנו נלקח הביאור; באות בהירה – הטעמים, המקורות והדינים שנוספו מן הגמרא.</p>
%s
</main>
<script>try{var K="mishnah-rav-SLUG-pos",y=+localStorage.getItem(K);if(y)scrollTo(0,y);addEventListener("scroll",function(){try{localStorage.setItem(K,scrollY)}catch(e){}},{passive:true})}catch(e){}</script>
</body></html>''' % (CSS, body)
html = html.replace('MASECHTA', TITLE).replace('SLUG', SLUG)
io.open(OUT + 'index.html', 'w', encoding='utf8').write(html)
print('ok', len(html))
