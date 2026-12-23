"""Flowing layout, unit by unit: each piece of the Shulchan Aruch (a sentence or a few), with the
Be'er HaGolah letters beside it, then the sources of those Be'er HaGolah letters, then the Gra on
that piece and the Gra's sources. Every block in its place; long blocks continue on the next page."""
import re, json, html, subprocess, os
from lib import CSS, CSS2
from lib2 import CSS3
from lib3 import CSS4
E = html.escape


def norm(w):
    return re.sub(r'[^א-ת]', '', re.sub(r'<[^>]+>', '', w))


def wrap_words(h):
    """split an html fragment into words, keeping every word self-contained (spans repeated per word)"""
    out = []
    for part in re.split(r'(<span class=cit>.*?</span>)', h):
        if part.startswith('<span class=cit>'):
            inner = part[len('<span class=cit>'):-len('</span>')]
            out += [f'<span class=cit>{w}</span>' for w in inner.split(' ') if w]
        else:
            out += [w for w in part.split(' ') if w]
    return out


def render(siman_heb, sa_title, seifim, labels, bhg_items, bhg_notes, gra, notes, out_pdf, chelek='יורה דעה', max_unit=45):
    LET = labels
    LETG = [l + "'" if len(l) == 1 else l[:-1] + '"' + l[-1] for l in LET]

    def gtext(t):
        h = re.sub(r'\{(\d+)\}', lambda m: f'<sup>{m.group(1)}</sup>', E(t))
        return re.sub(r'⟨(.*?)⟩', lambda m: '<span class=cit>&quot;' + m.group(1) + '&quot;</span>', h)

    # Gra paragraphs per seif
    groups, cur = {}, 0
    for d, t in gra:
        if d == '#':
            cur = LET.index(t.replace('סעיף', '').replace("'", '').replace('"', '').strip()); continue
        groups.setdefault(cur, []).append((d, t))

    nd = {}
    for n, (t, note, dh, q) in notes.items():
        head = f'<span class="num">{n}</span><span class="srct">{E(t)}</span>' + (f'<div class="note">{E(note)}</div>' if note else '')
        qq = E(q or '').replace('&lt;br&gt;', '<br>')
        nd[n] = {'head': head, 'chead': f'<span class="num">{n}</span><span class="cont">(המשך)</span> ', 'words': qq.split(' ') if q else []}

    blocks = []   # each: {'k': kind, 'h': html (unsplittable) or head/words, 'keep': keep-with-next}
    seen_notes = set()
    for s, segs in enumerate(seifim):
        # tokens of the seif
        toks = []
        for g, (k, v) in enumerate(segs):
            v2 = v if k == 'm' else E(v)
            v2 = re.sub(r'\([^()]{1,80}\)', lambda m: m.group(0).replace(' ', ' '), v2)
            for w in v2.split(' '):
                if w: toks.append({'t': k, 'g': g, 'w': w})
        nt = [norm(t['w']) for t in toks]

        def find(words, pos, after=False):
            ws = [norm(w) for w in words.split()]
            ws = [w for w in ws if w]
            for L in range(len(ws), 0, -1):
                for i in range(pos, len(toks)):
                    if nt[i:i + L] == ws[:L]:
                        return (i + L) if after else i
            return None
        # Be'er HaGolah letters: position in the text
        bpos, pos = [], 0
        for lab, w, txt in bhg_items[s]:
            if lab == '°':
                p = find(w, pos, after=True)
                p = (p - 1) if p is not None else pos
            else:
                p = find(w, pos)
                p = p if p is not None else pos
            bpos.append((lab, p, txt, w)); pos = max(pos, p)
        # Gra paragraphs: anchor position
        gpos, pos = [], 0
        for d, t in groups.get(s, []):
            dw = ' '.join(d.replace('וכולי', ' ').replace('(ליקוט)', ' ').split()[:3])
            p = find(dw, pos)
            if p is None: p = pos
            gpos.append((p, d, t)); pos = max(pos, p)
        # units: break at segment changes and sentence ends, at most max_unit words
        cuts = [0]
        for i in range(1, len(toks)):
            w = norm(toks[i - 1]['w']) and toks[i - 1]['w']
            seg_change = toks[i]['g'] != toks[i - 1]['g']
            sent_end = bool(re.search(r'[:.]\)?$', re.sub(r'<[^>]+>', '', toks[i - 1]['w'])))
            if (seg_change or sent_end) and i - cuts[-1] >= 6:
                cuts.append(i)
        # merge into units of reasonable size (keep short sentences together)
        units, a = [], 0
        for c in cuts[1:] + [len(toks)]:
            if c - a >= 12 or c == len(toks):
                units.append((a, c)); a = c
        # very long units are left whole (they are one sentence)
        letter_seen = set()
        for ui, (a, b) in enumerate(units):
            # SA box
            h = '<div class="ptop">'
            if s == 0 and ui == 0: h += f'<div class="lbl">שולחן ערוך</div><div class="siman">{E(sa_title)}</div>'
            elif ui == 0: h += '<div class="lbl">שולחן ערוך</div>'
            body, curg = '', None
            marks = {}
            for lab, p, txt, w in bpos:
                if a <= p < b or (ui == len(units) - 1 and p >= b):
                    marks.setdefault(min(p, b - 1), []).append(lab)
            for i in range(a, b):
                t = toks[i]
                if t['g'] != curg:
                    if curg is not None: body += '</div>'
                    segstart = i == 0 or toks[i - 1]['g'] != t['g']
                    if t['t'] == 'r': body += '<div class="rama">' + ('<b>הגה:</b> ' if segstart else '')
                    else: body += '<div class="main">' + (f'<span class="seif">({LET[s]})</span> ' if i == 0 else '')
                    curg = t['g']
                for lab in marks.get(i, []):
                    if lab != '°': body += f'<span class="bl">{lab}</span>'
                body += t['w']
                for lab in marks.get(i, []):
                    if lab == '°': body += '<span class="bl">°</span>'
                body += ' '
            body += '</div>'
            ulet = [x for x in bpos if a <= x[1] < b or (ui == len(units) - 1 and x[1] >= b)]
            if ulet:
                items = ''.join(f'<div><span class="bl">{lab}</span> <b>{E(w)}</b> – {E(txt)}.</div>' for lab, p, txt, w in ulet)
                h += f'<div class="sa-wrap"><div class="bhg"><div class="bhg-h">באר הגולה</div>{items}</div><div class="sa-text">{body}</div></div>'
            else:
                h += body
            h += '</div>'
            blocks.append({'k': 'fix', 'h': h, 'keep': True})
            # sources of the Be'er HaGolah letters in this unit
            labs = [x[0] for x in ulet]
            cur_lab, srcs = None, []
            for (letter, title, note, q) in bhg_notes.get(s, []):
                if letter: cur_lab = letter
                if cur_lab in labs and (cur_lab, title, note) not in letter_seen:
                    letter_seen.add((cur_lab, title, note)); srcs.append((letter, title, note, q))
            if srcs:
                blocks.append({'k': 'lbl', 'h': '<div class="lbl blbl">מקורות הבאר הגולה</div>', 'keep': True})
                for (letter, title, note, q) in srcs:
                    badge = f'<span class="num bnum">{letter}</span>' if letter else '<span class="num bnum" style="visibility:hidden">א</span>'
                    head = badge + (f'<span class="srct">{E(title)}</span>' if title else '') + (f'<div class="note">{E(note)}</div>' if note else '')
                    qq = E(q or '').replace('&lt;br&gt;', '<br>')
                    blocks.append({'k': 'src', 'cls': 'fn bsrc', 'head': head, 'chead': badge + '<span class="cont">(המשך)</span> ', 'words': qq.split(' ') if q else []})
            # the Gra on this unit, then its sources
            ug = [x for x in gpos if a <= x[0] < b or (ui == len(units) - 1 and x[0] >= b)]
            if ug:
                first_g = gpos.index(ug[0]) == 0
                blocks.append({'k': 'lbl', 'h': '<div class="lbl glbl">ביאור הגר"א</div>' + (f'<div class="gsub">סעיף {LETG[s]}</div>' if first_g else ''), 'keep': True})
                unotes = []
                for p, d, t in ug:
                    blocks.append({'k': 'para', 'head': f'<b>{E(d)}</b>', 'words': wrap_words(gtext(t))})
                    for n in dict.fromkeys(int(x) for x in re.findall(r'\{(\d+)\}', t)):
                        if n not in seen_notes: seen_notes.add(n); unotes.append(n)
                if unotes:
                    blocks.append({'k': 'lbl', 'h': '<div class="lbl">מקורות הגר"א</div>', 'keep': True})
                    for n in unotes:
                        blocks.append({'k': 'src', 'cls': 'fn', 'head': nd[n]['head'], 'chead': nd[n]['chead'], 'words': nd[n]['words']})
    HEAD = (f'<div class="head"><div class="pre">שולחן ערוך {chelek}</div><h1>בהירות הגר"א</h1>'
            f'<div class="siman2">סימן {siman_heb}</div>'
            f'<div class="sub">ביאור הגר"א בלי ראשי תיבות, ותחתיו לשון כל מקור שהגר"א מביא</div></div>')
    RUN = f'<span>בהירות הגר"א</span><span>שולחן ערוך {chelek} · סימן {siman_heb}</span>'
    js = open('./flow.js', encoding='utf8').read()
    J = lambda x: json.dumps(x, ensure_ascii=False)
    doc = f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}{CSS2}{CSS3}{CSS4}{CSS5}</style></head><body>
<div id="book"></div>
<script>const BLOCKS={J(blocks)};const HEAD={J(HEAD)};const RUN={J(RUN)};
{js}</script></body></html>"""
    h = out_pdf + '.html'
    open(h, 'w', encoding='utf8').write(doc)
    subprocess.run(['python3', './pdf2.py', os.path.abspath(h), out_pdf], check=True,
                   env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'})
    if not os.environ.get('KEEPHTML'): os.remove(h)


CSS5 = """
.flow{flex:1;overflow:hidden}
.flow>.ptop{margin-bottom:6px}
.flow>.lbl{margin:6px 0 4px}
.flow>.gsub{display:block;width:fit-content}
.flow>.fn{margin-bottom:5px}
.flow>.gt{margin:0 0 6px;padding-right:12px;border-right:4px solid #1f4e5f}
.bsrc{border-right:3px solid #b98b4a;padding-right:8px}
.ptop .bhg div{margin-bottom:2px}
"""
