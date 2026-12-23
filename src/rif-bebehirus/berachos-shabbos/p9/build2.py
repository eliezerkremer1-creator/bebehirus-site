import re, sys, html
from pasuk import lookup
from weasyprint import HTML

src, out = sys.argv[1], sys.argv[2]
import os
TITLE_CENTER = os.environ.get("RIF_TITLE", "רי״ף\u2003\u2003מאימתי\u2003\u2003פרק ראשון\u2003\u2003ברכות")
HEB = "אבגדהוזחטיכלמנסעפצקרשת"

def heb(n):
    if n <= 22:
        return HEB[n - 1]
    return HEB[n - 23] * 2  # after ת: אא, בב, גג ...

state = {"rashi": 0}

def inline(s):
    notes = []
    def keep(m):
        notes.append((m.group(1), m.group(2)))
        return "\x00%d\x00" % (len(notes) - 1)
    s = re.sub(r"<<(.+?)\|(.+?)>>", keep, s)
    nms = []
    def nmk(m):
        nms.append(m.group(1).strip())
        return "\x02%d\x02" % (len(nms) - 1)
    s = re.sub(r"\^\^([^\x00]+?)(?=\x00|$)", nmk, s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\x02(\d+)\x02", lambda m: '<span class="nm">[' + html.escape(nms[int(m.group(1))]) + ']</span>', s)
    def pas(m):
        ref, plain = m.group(1), m.group(2)
        v = lookup(ref, plain)
        if not v:
            print("PASUK NOT FOUND", ref, plain); v = plain
        return '<span class="mm">(' + ref + ')</span> <span class="pasuk">״' + v + '״' + m.group(3) + '</span>'
    s = re.sub(r"\[\[(.+?)\|(.+?)\]\]([;,.:!?]*)", pas, s)
    s = re.sub(r"\{(.+?)\}", r'<span class="mm">(\1)</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    def fnrun(m):
        ids = [int(x) for x in re.findall(r"\x00(\d+)\x00", m.group(0))]
        state["rashi"] += 1
        n = state["rashi"]
        inner = " ".join('<b class="dh">' + html.escape(notes[i][0]) + '.</b> ' + html.escape(notes[i][1]) for i in ids)
        return ('<sup class="rc" id="c%d">' % n + str(n) + '</sup><span class="fn rs" id="r%d"><b class="num">%d</b> ' % (n, n)
                + inner + '</span>')
    s = re.sub(r"(?:\x00\d+\x00)+", fnrun, s)
    return s


FORCE = set()
HADRAN_P = []

import json as _js
SPLIT = _js.loads(os.environ.get("HG_SPLIT", "{}") or "{}")
CONT = {}
def build(order=None):
    """order: dict hagaha_id -> rashi_id it must be placed before (None = keep at its place)."""
    state["rashi"] = 0
    CONT.clear()
    HADRAN_P.clear()
    lines = open(src, encoding="utf-8").read().split("\n")
    if os.environ.get("HG_MAXLINE"):
        lines = lines[:int(os.environ["HG_MAXLINE"])]
    body = []
    hg = {}
    pending = None
    gap = False
    first = True
    hcount = 0
    for lno, ln in enumerate(lines):
        ln = ln.rstrip()
        if not ln:
            gap = True
            continue
        if ln.startswith("&"):
            HADRAN_P.append(ln[1:].strip())
            continue
        if ln.startswith("@"):
            pending = ln[1:].strip()
            continue
        if ln.startswith("%"):
            txt, src_ = ln[1:].split("|", 1)
            hcount += 1
            L = heb(hcount)
            _fmt = lambda s: re.sub(r'\{\{(.+?)\}\}', r'<b class="hs">\1:</b>', html.escape(s, quote=False))
            _srcs = ((' <b class="hs">(' + html.escape(src_, quote=False) + ')</b>') if src_.strip() else '')
            _sp = SPLIT.get(str(hcount))
            if _sp:
                _w = txt.split(' '); _n = _sp[0]
                while _n > 1 and ' '.join(_w[:_n]).count('{{') != ' '.join(_w[:_n]).count('}}'): _n -= 1
                note = ('<span class="fn hn" id="h%d"><b class="hl">(%s)</b> ' % (hcount, L) + _fmt(' '.join(_w[:_n])) + '</span>')
                CONT[_sp[1]] = ('<span class="fn hn hlast" id="hx%d"><b class="hl">(%s)</b> <b class="hs">המשך:</b> ' % (hcount, L)
                                + _fmt(' '.join(_w[_n:])) + _srcs + '</span>')
            else:
                note = ('<span class="fn hn" id="h%d"><b class="hl">(%s)</b> ' % (hcount, L) + _fmt(txt) + _srcs + '</span>')
            hg[hcount] = note
            marker = '<sup class="hc" id="hm%d">(%s)</sup>' % (hcount, L) + "\x01H%d\x01" % hcount
            body[-1] = body[-1].replace("‡", marker, 1) if "‡" in body[-1] else body[-1][:-4] + marker + "</p>"
            continue
        cls = ["l"]
        if ln.startswith("!"):
            ln = ln[1:]
            cls.append("cb")
        if gap and not first:
            cls.append("gap")
        gap = False
        if ln.startswith("#"):
            cls = ["h"] + (["gap"] if not first else []) + (["cb"] if "cb" in cls else [])
            content = "<b>" + inline(ln[1:]) + "</b>"
        else:
            content = inline(ln)
        mark = ""
        if pending:
            mark = f'<span class="amud" data-d="דף {pending}">{pending}</span>'
            pending = None
        body.append(f'<p class="{" ".join(cls)}" id="L{lno}">{mark}{content}</p>')
        first = False
    text = "".join(body)
    for _ln, _span in CONT.items():
        text = text.replace('id="L%d">' % _ln, 'id="L%d">' % _ln + _span, 1)
    order = order or {}
    # place each hagaha note: before its target rashi note (same page), else at its marker
    moved = {}
    for h, r in order.items():
        if r is not None:
            moved.setdefault(r, []).append(h)
    # new placement: keep the hagaha note at its own marker, and move down to it the bodies of the
    # rashi notes of that page that precede the marker (so hagaha prints first, rashi order kept)
    NEWMODE = {int(x) for x in os.environ.get("HG_NEWMODE", "").split(",") if x.strip()} | set(FORCE)
    for r, hs in list(moved.items()):
        if not (set(hs) & NEWMODE):
            hs = sorted(hs)
            notes = "".join(hg[h] for h in hs)
            notes = notes.replace('class="fn hn" id="h%d"' % hs[-1], 'class="fn hn hlast" id="h%d"' % hs[-1])
            for h in hs:
                text = text.replace("\x01H%d\x01" % h, "")
            anchor = '<sup class="rc" id="c%d">%d</sup>' % (r, r)
            text = text.replace(anchor, notes + anchor, 1)
            continue
        hs = sorted(hs)
        first_ph = "\x01H%d\x01" % hs[0]
        pos = text.find(first_ph)
        notes = "".join(hg[h] for h in hs)
        notes = notes.replace('class="fn hn" id="h%d"' % hs[-1], 'class="fn hn hlast" id="h%d"' % hs[-1])
        pulled = ""
        if pos >= 0:
            before = text[:pos]
            spans = [m for m in re.finditer(r'<span class="fn rs" id="r(\d+)">.*?</span>', before) if int(m.group(1)) >= r]
            for m in reversed(spans):
                pulled = m.group(0) + pulled
                before = before[:m.start()] + before[m.end():]
            text = before + text[pos:]
        text = text.replace(first_ph, notes + pulled, 1)
    for h, note in hg.items():
        if order.get(h) is None:
            text = text.replace("\x01H%d\x01" % h, note)
        else:
            text = text.replace("\x01H%d\x01" % h, "")
    # hagahot kept in place that sit on a page with no rashi still get the line
    for h in hg:
        if order.get(h) is None:
            text = text.replace('class="fn hn" id="h%d"' % h, 'class="fn hn hlast" id="h%d"' % h)
    return text, len(hg)


css = f"""
@page {{
  size: A4; margin: 24mm 20mm 20mm 20mm;
  @top-right {{ content: string(daf, start); width: 32mm; white-space: nowrap; text-align: right; font: 700 14pt 'Frank Ruhl Libre'; vertical-align: bottom; padding-bottom: 2mm; border-bottom: .8pt solid #000; }}
  @top-center {{ content: "{TITLE_CENTER}"; font: 700 15pt 'Frank Ruhl Libre'; vertical-align: bottom; padding-bottom: 2mm; border-bottom: .8pt solid #000; width: 106mm; }}
  @top-left {{ content: ""; width: 32mm; border-bottom: .8pt solid #000; }}
  @bottom-center {{ content: counter(page); font: 10pt 'Frank Ruhl Libre'; }}
  @footnote {{ border-top: .6pt solid #000; padding-top: 2mm; margin-top: 3mm; }}
}}
html {{ direction: rtl; }}
body {{ font-family: 'Frank Ruhl Libre'; font-size: 13.2pt; line-height: 1.45; }}
.cols {{ column-count: 2; column-gap: 9mm; column-fill: auto; }}
p {{ footnote-policy: block; margin: 0; padding-right: calc(1.3em + 5.5mm); text-indent: -1.3em; orphans: 1; widows: 1; position: relative; }}
p.gap {{ margin-top: .75em; }}
p.h {{ font-size: 15pt; margin-bottom: .15em; break-after: avoid; break-inside: avoid; }}
.pasuk {{ font-family: 'Taamey Ashkenaz'; font-size: 1.12em; }}
.pb {{ break-before: page; }}
.cb {{ break-before: column; }}
.nm {{ font-family: 'Frank Ruhl Libre'; font-size: 8.3pt; color: #444; white-space: nowrap; margin-right: 1mm; }}
.hadran {{ font-size: 14pt; line-height: 1.7; text-align: center; border: .8pt solid #000; padding: 3mm 4mm; margin-top: 5mm; break-inside: avoid; }}
.hadran {{ break-before: page; break-inside: auto; font-family: 'Frank Ruhl Libre'; font-size: 13.6pt; line-height: 1.8; text-align: center; border: .8pt solid #000; padding: 4mm 6mm; margin-top: 6mm; }}
.hadran p.hp {{ padding: 0; text-indent: 0; margin: 0 0 .45em 0; }}
.hadran p.hp:first-child {{ font-size: 14pt; font-weight: 700; }}
.hadran small {{ font-size: .78em; }}
.mm {{ font-size: 9.5pt; white-space: nowrap; }}
.amud {{ string-set: daf attr(data-d); position: absolute; right: .2mm; top: .35em; text-indent: 0; font-weight: 700; font-size: 10.5pt; line-height: 1.2; }}
.dh {{ font-family: 'Frank Ruhl Libre'; font-weight: 700; }}
.rc {{ font-size: 7.5pt; line-height: 0; }}
.hc {{ font-size: 8pt; line-height: 0; font-weight: 700; }}
.fn {{ float: footnote; break-inside: avoid; font-family: 'Noto Rashi Hebrew'; font-size: 9.5pt; line-height: 1.35; text-indent: 0; text-align: justify; }}
.fn::footnote-call {{ content: none; }}
.fn::footnote-marker {{ content: none; }}
.num {{ font-family: 'Frank Ruhl Libre'; }}
.hn {{ font-family: 'Frank Ruhl Libre'; font-size: 9.6pt; }}
.hlast {{ border-bottom: .6pt solid #000; padding-bottom: 1.5mm; margin-bottom: 1.5mm; }}
.hl, .hs {{ font-family: 'Frank Ruhl Libre'; font-weight: 700; }}
.hs {{ font-size: 9pt; }}
"""

HADRAN = ('<div class="hadran">הֲדְרָן עֲלָךְ פֶּרֶק מֵאֵימָתַי וְהֲדְרָךְ עֲלָן. דַּעְתָּן עֲלָךְ פֶּרֶק מֵאֵימָתַי וְדַעְתָּךְ עֲלָן. '
          'לָא נִתְנְשֵׁי מִינָךְ פֶּרֶק מֵאֵימָתַי וְלֹא תִתְנְשֵׁי מִינָן, לָא בְּעָלְמָא הָדֵין וְלֹא בְּעָלְמָא דְאָתֵי:</div>')

def hadran_html():
    if not HADRAN_P:
        return ""
    return '<div class="hadran">' + "".join('<p class="hp">' + x + '</p>' for x in HADRAN_P) + '</div>'

def render(text):
    doc = f"<html lang='he' dir='rtl'><head><meta charset='utf-8'><style>{css}</style></head><body><div class='cols'>{text}</div>{hadran_html()}</body></html>"
    return doc, HTML(string=doc).render()

def page_ids(document):
    res = []
    for pg in document.pages:
        ids = []
        def walk(b):
            el = getattr(b, "element", None)
            if el is not None and el.get("id") and (not ids or ids[-1] != el.get("id")):
                ids.append(el.get("id"))
            for c in getattr(b, "children", []) or []:
                walk(c)
        walk(pg._page_box)
        res.append(ids)
    return res


if os.environ.get("HG_ORDER"):
    import json as _j
    _o = {int(k): v for k, v in _j.load(open(os.environ["HG_ORDER"])).items()}
    text, nh = build(_o)
    if os.environ.get("HG_HTMLONLY"):
        open(os.environ["HG_HTMLONLY"], "w", encoding="utf-8").write(text)
        _j.dump({"css": css, "hadran": hadran_html()}, open(os.environ["HG_HTMLONLY"] + ".json", "w"))
        sys.exit(0)
    doc, document = render(text)
    info = []
    for _i, ids in enumerate(page_ids(document)):
        seq = list(dict.fromkeys(ids))
        cl = {}; _cur = None
        for x in ids:
            if re.fullmatch(r"L\d+", x): _cur = int(x[1:])
            elif re.fullmatch(r"(c|hm)\d+", x) and x not in cl: cl[x] = _cur
        _fn = []
        def _fw(b):
            el = getattr(b, "element", None)
            if el is not None and el.get("id") and re.fullmatch(r"(hx|h|r)\d+", el.get("id")) and el.get("id") not in _fn:
                _fn.append(el.get("id"))
            for c in getattr(b, "children", []) or []:
                _fw(c)
        for _c in document.pages[_i]._page_box.children:
            if _c.__class__.__name__ == "FootnoteAreaBox": _fw(_c)
        info.append({"cl": cl, "notes": _fn,
                     "calls": [x for x in seq if re.fullmatch(r"(c|hm)\d+", x)],
                     "L": sorted({int(x[1:]) for x in seq if re.fullmatch(r"L\d+", x)})})
    for _i, _pg in enumerate(document.pages):
        _rows = []
        def _w(b):
            el = getattr(b, "element", None)
            if el is not None and el.get("id", "").startswith("L") and b.__class__.__name__.endswith("BlockBox"):
                _rows.append((int(el.get("id")[1:]), round(b.position_x), round(b.position_y + b.height)))
                return
            for c in getattr(b, "children", []) or []:
                _w(c)
        _w(_pg._page_box)
        info[_i]["lay"] = _rows
    _j.dump(info, open(os.environ["HG_INFO"], "w"))
    if os.environ.get("HG_WRITE"):
        open(out.replace(".pdf", ".html"), "w", encoding="utf-8").write(doc)
        document.write_pdf(out)
    sys.exit(0)
from chk import check
def misorder(document):
    bad = []
    for i, ids in enumerate(page_ids(document)):
        seq = list(dict.fromkeys(x for x in ids if re.fullmatch(r"[hr]\d+", x)))
        hs = [k for k, x in enumerate(seq) if x[0] == "h"]
        rs = [k for k, x in enumerate(seq) if x[0] == "r"]
        if hs and rs and min(rs) < max(hs):
            bad.append(("ORDER", i))
    return bad
order = {}
hist = []
best = None
for it in range(10):
    text, nh = build(order)
    doc, document = render(text)
    _b = check(document) + misorder(document)
    if best is None or len(_b) < best[0]:
        best = (len(_b), doc, document)
    if not _b:
        break
    pages = page_ids(document)
    new = {}
    for h in range(1, nh + 1):
        hid = "hm%d" % h
        pg = next((i for i, ids in enumerate(pages) if hid in ids), None)
        target = None
        if pg is not None:
            rs = [int(x[1:]) for x in pages[pg] if re.fullmatch(r"r\d+", x)]
            if rs:
                target = min(rs)
        new[h] = target
    print("iter", it, new, sorted(FORCE), "bad", _b)
    if new == order:
        break
    hist.append(dict(order))
    for h in new:
        if any(o.get(h) == new[h] for o in hist[:-1]) and new[h] != order.get(h) and h not in FORCE:
            FORCE.add(h)
            new[h] = max(new[h] or 0, order.get(h) or 0)
    order = new
_, doc, document = best

open(out.replace(".pdf", ".html"), "w", encoding="utf-8").write(doc)
document.write_pdf(out)
pg = page_ids(document)
where = {}
for i, ids in enumerate(pg):
    for x in ids:
        where.setdefault(x, i)
bad = [k for k in where if re.fullmatch(r"c\d+", k) and where.get("r" + k[1:]) != where[k]]
badh = [k for k in where if re.fullmatch(r"hm\d+", k) and where.get("h" + k[2:]) != where[k]]
from chk import check
print("OFFPAGE", check(document) + misorder(document))
import json as _json
_lay = []
for _i, _pg in enumerate(document.pages):
    _rows = []
    def _w(b):
        el = getattr(b, "element", None)
        if el is not None and el.get("id", "").startswith("L") and b.__class__.__name__.endswith("BlockBox"):
            _rows.append((int(el.get("id")[1:]), round(b.position_x), round(b.position_y + b.height)))
            return
        for c in getattr(b, "children", []) or []:
            _w(c)
    _w(_pg._page_box)
    _lay.append(_rows)
_json.dump(_lay, open("layout.json", "w"))
#print("RASHI-OFFPAGE", bad, "HAGAHA-OFFPAGE", badh, {k: where.get(k) for k in ["hm1","h1","hm2","h2","hm3","h3","hm4","h4","hm5","h5","c38","r38","c37","c39"]})
print("done", len(document.pages), "pages")
