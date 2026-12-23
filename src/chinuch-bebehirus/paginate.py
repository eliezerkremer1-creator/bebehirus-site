# Custom pagination: on every page, SA/Rema hagahot first, then a heading
# "שינויי נוסחאות" with the variant notes under it. Notes always stay on the
# page of their call. Units = headings / lines; heights measured with WeasyPrint.
import re
from weasyprint import HTML

NOTECSS = """
.pgx{position:relative;overflow:hidden;page-break-after:always;break-after:page}
.pgx .top{position:absolute;top:0;left:0;right:0}
.pgx .bot{position:absolute;bottom:0;left:0;right:0}
.nb{border-top:.3mm solid #999;padding-top:1.2mm}
.hg{font-family:"David Libre",serif;font-size:8.6pt;line-height:1.42;color:#10203d;background:#e9f0fa;border-right:1.2mm solid #1d4d7d;padding:.7mm 2mm;margin:0 0 .8mm 0}
.hg b.l{color:#1d4d7d;font-weight:900}
.nh{font-size:8.5pt;font-weight:900;color:#7d1d14;margin:1mm 0 .4mm}
.nv{font-size:7.8pt;line-height:1.4;color:#444;margin:0 0 .3mm}
.nv b.l{color:#7d1d14}
.cl{font-size:6.5pt;vertical-align:super;line-height:0;font-weight:700}
.cl.h{color:#1d4d7d}.cl.n{color:#7d1d14}
.u{break-inside:avoid}
"""

def _units(body):
    """split body into (html, kind) units; kind: h1,h2,h3,p,ln,gap"""
    out = []
    for m in re.finditer(r'(<h[123]>.*?</h[123]>)|(<p class="nomitz">.*?</p>)|(<div class="blk">)|(<div class="ln">.*?</div>(?=<div class="ln">|</div>))|(</div>)', body, re.S):
        if m.group(1):
            out.append((m.group(1), m.group(1)[1:3]))
        elif m.group(2):
            out.append((m.group(2), 'p'))
        elif m.group(3):
            out.append(('', 'gap'))
        elif m.group(4):
            out.append((m.group(4), 'ln'))
    return out

def _extract(html, cnt):
    """pull note spans out of a unit; return (html with calls, [notes])"""
    notes = []
    def hag(m):
        l = m.group(1); notes.append(('h', l, m.group(2)))
        return '<span class="cl h">(%s)</span>' % l
    def nus(m):
        cnt[0] += 1; notes.append(('n', str(cnt[0]), m.group(1)))
        return '<span class="cl n">%d</span>' % cnt[0]
    # nested spans inside notes: use a balanced matcher
    def repl_all(s, cls, fn, has_l):
        res = ''; i = 0
        pat = re.compile(r'<span class="%s"( data-l="([^"]*)")?>' % cls)
        while True:
            m = pat.search(s, i)
            if not m:
                res += s[i:]; break
            res += s[i:m.start()]
            j = m.end(); depth = 1
            while depth:
                a = s.find('<span', j); b = s.find('</span>', j)
                if a != -1 and a < b: depth += 1; j = a + 5
                else: depth -= 1; j = b + 7
            inner = s[m.end():j-7]
            class M: pass
            mm = M()
            if has_l:
                mm.group = lambda k, _l=m.group(2), _t=inner: _l if k == 1 else _t
            else:
                mm.group = lambda k, _t=inner: _t
            res += fn(mm); i = j
        return res
    html = repl_all(html, 'hagnote', hag, True)
    html = repl_all(html, 'fnote', nus, False)
    return html, notes

def _note_html(notes):
    hs = [n for n in notes if n[0] == 'h']; ns = [n for n in notes if n[0] == 'n']
    s = ''
    for _, l, t in hs: s += '<div class="hg"><b class="l">הגהה (%s)</b> %s</div>' % (l, t)
    if ns:
        s += '<div class="nh">שינויי נוסחאות</div>'
        for _, l, t in ns: s += '<div class="nv"><b class="l">%s.</b> %s</div>' % (l, t)
    return '<div class="nb">' + s + '</div>' if s else ''

def _measure(css, items, width_mm):
    """items: list of html strings; returns heights in mm"""
    doc = '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>' + css + NOTECSS + \
          '@page{size:%smm 3000mm;margin:0}</style></head><body>' % width_mm + \
          ''.join('<div class="u" id="u%d">%s</div>' % (i, h) for i, h in enumerate(items)) + '</body></html>'
    d = HTML(string=doc, base_url='.').render()
    hs = {}
    for p in d.pages:
        for b in p._page_box.descendants():
            e = getattr(b, 'element', None)
            if e is not None and e.get('id', '').startswith('u') and getattr(b, 'element_tag', '') == 'div':
                k = int(e.get('id')[1:])
                hs[k] = hs.get(k, 0) + b.margin_height()
    px2mm = 25.4 / 96
    return [hs.get(i, 0) * px2mm for i in range(len(items))]

def paginate(body, css, width_mm, height_mm, gap_mm=1.6):
    """returns list of sections; each section = list of page html strings"""
    secs = [s for s in re.split(r'(?=<h1>)', body) if s.strip()]
    allsecs = []
    for sec in secs:
        cnt = [0]
        units = []
        for h, k in _units(sec):
            if k == 'gap': units.append(('', 'gap', [])); continue
            h2, notes = _extract(h, cnt)
            units.append((h2, k, notes))
        # measure units and notes
        uh = _measure(css, [u[0] for u in units if u[1] != 'gap'], width_mm)
        it = iter(uh)
        heights = [gap_mm if u[1] == 'gap' else next(it) for u in units]
        flat = [n for u in units for n in u[2]]
        nh = _measure(css, [_note_html([n]) for n in flat], width_mm)
        nhead = _measure(css, ['<div class="nh">שינויי נוסחאות</div>'], width_mm)[0]
        nsep = _measure(css, ['<div class="nb"></div>'], width_mm)[0] + 1.0
        nmap = {}
        k = 0
        for ui, u in enumerate(units):
            for j in range(len(u[2])):
                nmap[(ui, j)] = nh[k] - nsep + 1.0; k += 1
        pages = []; i = 0; N = len(units)
        while i < N:
            while i < N and units[i][1] == 'gap': i += 1
            if i >= N: break
            used = 0.0; nused = 0.0; hasnus = False; hasnote = False; j = i
            while j < N:
                u = units[j]
                add = heights[j]
                addn = sum(nmap[(j, q)] for q in range(len(u[2])))
                nn = any(n[0] == 'n' for n in u[2])
                extra = (nsep if (u[2] and not hasnote) else 0) + (nhead if (nn and not hasnus) else 0)
                if used + add + nused + addn + extra > height_mm - 2 and j > i:
                    break
                used += add; nused += addn + extra
                hasnote = hasnote or bool(u[2]); hasnus = hasnus or nn
                j += 1
            # don't end a page on a heading / opening line of a block
            while j < N and j - 1 > i and units[j-1][1] in ('h1', 'h2', 'h3'):
                j -= 1
            while j < N and j - 1 > i and units[j-1][1] == 'gap':
                j -= 1
            pu = units[i:j]
            top = ''.join('<div style="height:%smm"></div>' % gap_mm if u[1] == 'gap' else u[0] for u in pu)
            notes = [n for u in pu for n in u[2]]
            pages.append('<div class="pgx" style="height:%smm"><div class="top">%s</div><div class="bot">%s</div></div>' % (height_mm, top, _note_html(notes)))
            i = j
        allsecs.append(pages)
    return allsecs
