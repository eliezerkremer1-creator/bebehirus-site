# -*- coding: utf-8 -*-
# בונה את דף התוספתא (index.html) באותה צורה של דפי המשנה: למעלה התוספתא עם ביאור משולב, למטה המקורות.
# Usage: python3 tosefta.py megillah
import io, re, sys, importlib
slug = sys.argv[1]; D = importlib.import_module('tosefta_' + slug)
OUT = '/home/claude/mishnah-rav/moed/tosefta-%s/' % slug
HEB = [u'א',u'ב',u'ג',u'ד',u'ה',u'ו',u'ז',u'ח',u'ט',u'י',u'יא',u'יב',u'יג',u'יד',u'טו',u'טז',u'יז',u'יח',u'יט',u'כ']
nrm = lambda t: re.sub(u'[^\u05d0-\u05ea]', '', re.sub(u'[\u0591-\u05c7]', '', re.sub('<[^>]+>', '', t)))
cache = {}; bad = 0
def chk(f, q):
    global bad
    if f not in cache: cache[f] = nrm(io.open(f, encoding='utf8').read())
    if nrm(q) not in cache[f]: bad += 1; print('NOT FOUND:', f.split('/')[-1], q)
used = set(); body = []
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
    for k, hal in enumerate(D.GUF[P], 1):
        g = []; ns = []
        for b, x, n in hal:
            fn = u''.join(u'<span class="fn">%d</span>' % i for i in n); ns += n
            if b in (u'.', u','): g.append(('P', b)); continue
            s = u'<b>%s</b>' % b
            if x: s += u' <span class="g">– %s%s –</span>' % (x, fn)
            else: s += fn
            g.append(('S', s))
        o = u''
        for t, s in g:
            if t == 'P': o = re.sub(u' –</span>$', u'</span>', o) if False else o; o += u'<b>%s</b>' % s
            else: o += (u' ' if o else u'') + s
        o = re.sub(u' –</span>(?= ?<b>[.,])', u'</span>', o)     # ביאור בסוף משפט: בלי מקף סוגר לפני הנקודה
        o = re.sub(u'</b> <b>([.,])', u'</b><b>\\1', o).replace(u'</span> <b>.', u'</span><b>.').replace(u'</span> <b>,', u'</span><b>,')
        rv = []
        for i in ns:
            if i in used: continue
            used.add(i); ref, qs = D.SRC[i]
            for f, q in qs: chk(f, q)
            rv.append(u'<p class="rv"><b class="dh">%d</b> %s</p>' % (i, ref % tuple(q for f, q in qs) if qs else ref))
        # שני סוגי הערות (אליעזר, י״א טבת תשפ״ז): (1) מקורות הפירוש, ממוספרים; (2) שינויים מנוסח וילנא – כולל מספר ההלכה שם כשהוא שונה
        nu = getattr(D, 'NUS', {}).get(P, [[]]*99)[k-1]; parts = []
        vn = getattr(D, 'VILNA', {}).get(P, [None]*99)[k-1]
        if vn and vn != HEB[k-1]: parts.append(u'שם זו הלכה %s.' % vn)
        for kd, fmt, qs in nu:
            for f, q in qs: chk(f, q)
            parts.append(fmt % tuple(q for f, q in qs))
        if parts: rv.append(u'<p class="rv nus"><b class="dh">נוסח וילנא:</b> %s</p>' % u' '.join(parts))
        body.append(u'<section class="m" id="p%d-m%d">\n<h2>הלכה %s%s</h2>\n<p class="guf">%s</p>\n<p class="rt"><span class="rtl">ראשי תיבות</span> %s</p>\n<div class="rav">\n%s\n</div>\n</section>\n' % (P, k, HEB[k-1], u'', o, rt(hal), u'\n'.join(rv)))
    body.append(u'<section class="x" id="p%d-rtp">\n<h2>ראשי תיבות של כל הפרק</h2>\n<p class="rt all">%s</p>\n</section>\n' % (P, u' '.join(u'<span class="rtn">%s</span> %s' % (HEB[k], rt(h)) for k, h in enumerate(D.GUF[P]))))
miss = set(D.SRC) - used
html = u'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>משנה בבהירות – תוספתא מסכת %s</title>
<style>%s</style></head><body><main>
<header><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">תוספתא · מסכת %s</div></header>
<p class="legend">למעלה התוספתא עם <b>ביאור משולב</b> מדברי הגמרא והמפרשים; למטה מקורות הפירוש, ותחתיהם, בחלק לעצמו, השינויים מנוסח וילנא. הנוסח: כתב יד וינה, מנוקד בידי הרב דן בארי.</p>
%s
</main></body></html>''' % (D.TITLE, css, D.TITLE, u'\n'.join(body))
io.open(OUT + 'index.html', 'w', encoding='utf8').write(html)
print('halachos', sum(len(v) for v in D.GUF.values()), 'sources', len(used), 'unused', sorted(miss), 'bad quotes', bad)
