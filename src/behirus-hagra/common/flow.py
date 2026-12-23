# -*- coding: utf-8 -*-
"""Flowing layout, seif by seif: the seif of the Shulchan Aruch, its Be'er HaGolah and Biur HaGra,
then all the sources (Be'er HaGolah's, then the Gra's); then the next seif. The text simply flows
from page to page. Page numbers are stamped afterwards, and every "לעיל" reference gets the page
of the source it points to (two passes, through the PDF's internal links)."""
import re, html, os, subprocess, json
from lib import CSS, CSS2
from lib2 import CSS3
from lib3 import CSS4
from lib4 import CSS5
from lib6 import CSS7
E = html.escape

CSSF = """
@page{size:A4;margin:17mm 15mm 16mm}
body{margin:0}
.head{margin-bottom:10px}
.sa{background:#f7efe0;border:1.5px solid #b98b4a;border-radius:8px;padding:7px 12px 6px;margin:14px 0 8px;break-inside:avoid}
.sa .siman{text-align:center;font-weight:800;color:#7a2e1d;font-size:14pt}
.sa .main{font-size:14.6pt;font-weight:500;text-align:justify;line-height:1.55}
.sa .rama{font-family:David,serif;font-size:12.8pt;text-align:justify}
.sa .seif{font-weight:800;color:#7a2e1d}
.blk{margin:4px 0 8px}
.blk-h{font-weight:800;color:#7a2e1d;font-size:11pt;break-after:avoid;border-bottom:1px solid #d8c09a;margin-bottom:3px}
.bhl{font-family:David,serif;font-size:11pt;color:#4b3c2e;margin:1px 0}
.gra{border-right:4px solid #1f4e5f;padding-right:10px}
.gra .blk-h{color:#1f4e5f;border-bottom-color:#a9c0c8}
.gt{font-size:13pt;margin:0 0 5px;text-align:justify;break-inside:auto}
.srcs .lbl{margin:8px 0 4px;break-after:avoid}
.srcs .lbl.blbl{background:#b98b4a}
.fn{break-inside:auto}
.fn .head2{break-after:avoid}
.fn .note{font-size:10.5pt;color:#6a5a48}
.fn .q{display:inline}
.pg{white-space:nowrap}
a.ref{color:inherit;text-decoration:none}
"""


def render_flow(siman_heb, sa_title, seifim, labels, bhg_items, bhg_notes, gra, notes, out_pdf, chelek='יורה דעה',
                haga_force=(), paren_nolabel=False, ref_alias=None, page_offset=1):
    LET = labels
    ref_alias = ref_alias or {}

    def gtext(t):
        h = re.sub(r'\{(\d+)\}', lambda m: f'<sup>{m.group(1)}</sup>', E(t))
        return re.sub(r'⟨(.*?)⟩', lambda m: '<span class=cit>&quot;' + m.group(1) + '&quot;</span>', h)

    def qtext(q):
        return E(q or '').replace('&lt;br&gt;', '<br>').replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')

    groups, cur = {}, 0
    for d, t in gra:
        if d == '#':
            cur = LET.index(t.replace('סעיף', '').replace("'", '').replace('"', '').strip()); continue
        groups.setdefault(cur, []).append((d, t))

    # every source with full text gets an anchor; a reference points to the anchor of its title
    anchors, n_anchor = {}, [0]

    def anchor_for(title):
        if title not in anchors:
            n_anchor[0] += 1; anchors[title] = f's{n_anchor[0]}'
        return anchors[title]

    def src_html(badge, title, note, q):
        t = title or ''
        if q:
            aid = anchor_for(t) if t else None
            idattr = f' id="{aid}"' if aid and not anchors.get('_used_' + t) else ''
            if t: anchors['_used_' + t] = True
            head = badge + (f'<span class="srct">{E(t)}</span>' if t else '') + (f'<div class="note">{E(note)}</div>' if note else '')
            return f'<div class="fn"{idattr}><div class="head2">{head}</div><div class="q">{qtext(q)}</div></div>'
        pg = ''
        if t:
            tgt = ref_alias.get(t, t)
            pg = f'<a class="ref" href="#@{E(tgt)}"><span class="pg"> (עמוד 00)</span></a>'
        head = badge + (f'<span class="srct">{E(t)}</span>' if t else '') + (f'<div class="note">{E(note or "")}{pg}</div>' if (note or pg) else '')
        return f'<div class="fn"><div class="head2">{head}</div></div>'

    body = []
    seen = set()
    for s, segs in enumerate(seifim):
        # Shulchan Aruch
        h = f'<div class="siman">{E(sa_title)}</div>' if s == 0 else ''
        first = True
        for k, v in segs:
            words = v.split()
            if k == 'm':
                h += '<div class="main">' + (f'<span class="seif">({LET[s]})</span> ' if first else '') + v + '</div>'
            else:
                paren = paren_nolabel and words and words[0].startswith('(') and s not in haga_force
                lab = '' if (paren or 'הגה' in words) else '<b>הגה:</b> '
                txt = ' '.join('<b>הגה:</b>' if w == 'הגה' else E(w) for w in words)
                h += '<div class="rama">' + (f'<span class="seif">({LET[s]})</span> ' if first else '') + lab + txt + '</div>'
            first = False
        body.append(f'<div class="sa">{h}</div>')
        # Be'er HaGolah and Biur HaGra on this seif
        bl = bhg_items[s]
        if bl:
            body.append('<div class="blk"><div class="blk-h">באר הגולה</div>' +
                        ''.join(f'<div class="bhl"><span class="bl">{E(lab)}</span> <b>{E(w)}</b> – {E(txt)}.</div>' for lab, w, txt in bl) + '</div>')
        gl = groups.get(s, [])
        if gl:
            body.append('<div class="blk gra"><div class="blk-h">ביאור הגר"א</div>' +
                        ''.join(f'<p class="gt"><b>{E(d)}</b> {gtext(t)}</p>' for d, t in gl) + '</div>')
        # sources
        out = []
        bn = bhg_notes.get(s, [])
        if bn:
            out.append('<div class="lbl blbl">מקורות הבאר הגולה</div>')
            for (letter, title, note, q) in bn:
                badge = f'<span class="num bnum">{E(letter)}</span>' if letter else '<span class="num bnum" style="visibility:hidden">א</span>'
                out.append(src_html(badge, title, note, q))
        gsrc = []
        for d, t in gl:
            for n in dict.fromkeys(int(x) for x in re.findall(r'\{(\d+)\}', t)):
                if n not in seen: seen.add(n); gsrc.append(n)
        if gsrc:
            out.append('<div class="lbl">מקורות הגר"א</div>')
            for n in gsrc:
                tt, note, dh, q = notes[n]
                out.append(src_html(f'<span class="num">{n}</span>', tt, note, q))
        if out: body.append('<div class="srcs">' + ''.join(out) + '</div>')

    # references: point to the anchor of the target title
    doc_body = '\n'.join(body)
    missing = []
    def fix(m):
        t = html.unescape(m.group(1))
        a = None if anchors.get('_used_' + t) is None else anchors[t]
        if a is None: missing.append(t); return 'href="#none"'
        return f'href="#{a}"'
    doc_body = re.sub(r'href="#@([^"]*)"', fix, doc_body)
    HEAD = (f'<div class="head"><div class="pre">שולחן ערוך {chelek}</div><h1>בהירות הגר"א</h1>'
            f'<div class="siman2">סימן {siman_heb}</div><div class="sub">עם באר הגולה, ולשון כל המקורות</div></div>')
    page = lambda b: f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}{CSS2}{CSS3}{CSS4}{CSS5}{CSS7}{CSSF}</style></head><body>{HEAD}{b}</body></html>"""
    hpath = out_pdf + '.html'
    run = f'בהירות הגר"א · שולחן ערוך {chelek} · סימן {siman_heb}'

    def make(b):
        open(hpath, 'w', encoding='utf8').write(page(b))
        code = f'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(); pg.goto("file://{os.path.abspath(hpath)}")
    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
    pg.pdf(path={json.dumps(out_pdf)}, format="A4", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template={json.dumps('<div style="width:100%;font-size:8pt;color:#8a6d4a;font-family:FreeSerif,serif;direction:rtl;text-align:right;padding:0 15mm">' + run + '</div>')},
           footer_template="<div></div>")
    br.close()'''
        subprocess.run(['python3', '-c', code], check=True, env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'})

    make(doc_body)
    # pass 2: the page of each anchor, from the PDF's link destinations
    from pypdf import PdfReader
    rd = PdfReader(out_pdf)
    where = {}
    for i, pgo in enumerate(rd.pages):
        for an in pgo.get('/Annots') or []:
            a = an.get_object()
            dest = a.get('/Dest') or (a.get('/A') or {}).get('/D')
            if dest is None: continue
            if isinstance(dest, str) or hasattr(dest, 'startswith'):
                d = rd.named_destinations.get(str(dest))
                if d is None: continue
                tp = rd.get_destination_page_number(d)
            else:
                tp = rd.get_page_number(dest[0].get_object() if hasattr(dest[0], 'get_object') else dest[0])
            where.setdefault((i, a.get('/Rect')[1] if a.get('/Rect') else 0), tp)
    # map anchor ids to pages using named destinations directly
    nd = {}
    for name, d in rd.named_destinations.items():
        try: nd[str(name).lstrip('/')] = rd.get_destination_page_number(d)
        except Exception: pass
    def setpg(m):
        a = m.group(1)
        if a in nd: return f'href="#{a}"><span class="pg"> (עמוד {nd[a] + 1 + page_offset})</span>'
        return f'href="#{a}"><span class="pg"></span>'
    b2 = re.sub(r'href="#([^"]+)"><span class="pg"> \(עמוד 00\)</span>', setpg, doc_body)
    make(b2)
    if not os.environ.get('KEEPHTML'): os.remove(hpath)
    return missing, len(nd)


def stamp_numbers(pdf, first_numbered=2):
    """page numbers at the bottom centre (the cover, page 1, gets none)"""
    from pypdf import PdfReader, PdfWriter
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    import io
    rd = PdfReader(pdf); w = PdfWriter()
    for i, p in enumerate(rd.pages):
        if i + 1 >= first_numbered:
            buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=A4)
            c.setFont('Times-Roman', 10); c.setFillColorRGB(0.54, 0.43, 0.29)
            c.drawCentredString(A4[0] / 2, 8 * 2.835, str(i + 1)); c.save()
            buf.seek(0); p.merge_page(PdfReader(buf).pages[0])
        w.add_page(p)
    tmp = pdf + '.tmp'; w.write(tmp); os.replace(tmp, pdf)
