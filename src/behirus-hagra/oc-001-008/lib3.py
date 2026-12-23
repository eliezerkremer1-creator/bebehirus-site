"""Sefer layout with three fixed regions on every page (like a Mishnah Berurah page):
Shulchan Aruch on top, Biur HaGra in the middle, sources at the bottom."""
import re, json, html, subprocess, os
from lib import CSS, CSS2, LETTERS
from lib2 import CSS3
E = html.escape

def render(siman_heb, sa_title, seifim, gra, notes, out_pdf, labels=None, book_head=True):
    LET = labels or list(LETTERS)[:len(seifim)]
    LETG = [l + "'" if len(l) == 1 else l[:-1] + '"' + l[-1] for l in LET]
    def gtext(t):
        h = re.sub(r'\{(\d+)\}', lambda m: f'<sup>{m.group(1)}</sup>', E(t))
        return re.sub(r'⟨(.*?)⟩', lambda m: f'<span class="cit">&quot;{m.group(1)}&quot;</span>', h)
    groups, cur = {}, 0
    for d, t in gra:
        if d == '#':
            cur = LET.index(t.replace('סעיף', '').replace("'", '').replace('"', '').strip()); continue
        groups.setdefault(cur, []).append((d, t))
    toks, g = [], 0
    for s, segs in enumerate(seifim):
        for k, v in segs:
            # keep each gloss span as one token
            v2 = re.sub(r'<span class="gloss">(.*?)</span>', lambda m: '<gl>' + m.group(1).replace(' ', ' ') + '</gl>', v)
            if k == 'r': v2 = E(v2)
            for w in v2.split(' '):
                if w: toks.append({'s': s, 'g': g, 't': k, 'w': w})
            g += 1
    def norm(w): return re.sub(r'[^א-ת]', '', re.sub(r'<[^>]+>', '', w))
    nt = [norm(t['w']) for t in toks]
    paras = []; _seen = set()
    for s in range(len(seifim)):
        idx = [i for i, t in enumerate(toks) if t['s'] == s]
        a0, pos = idx[0], idx[0]
        for j, (d, t) in enumerate(groups.get(s, [])):
            dw = [norm(w) for w in d.replace('וכולי', ' ').split()]
            dw = [w for w in dw if w][:3]
            anchor = None; start = None
            for L in range(len(dw), 0, -1):
                for i in range(pos, idx[-1] + 1):
                    if nt[i:i + L] == dw[:L]:
                        anchor = i + L; start = i; break
                if anchor: break
            if anchor is None: anchor = max(pos, min(idx[-1] + 1, a0 + 14))
            pos = max(pos, anchor - 1)
            paras.append({'s': s, 'first': j == 0, 'anchor': anchor, 'start': start if start is not None else anchor, 'html': f'<p class="gt"><b>{E(d)}</b> {gtext(t)}</p>',
                          'notes': [n for n in dict.fromkeys(int(n) for n in re.findall(r'\{(\d+)\}', t)) if n not in _seen and not _seen.add(n)]})
    nd = {}
    for n, (t, note, dh, q) in notes.items():
        head = f'<span class="num">{n}</span><span class="srct">{E(t)}</span>'
        if note: head += f'<div class="note">{E(note)}</div>'
        nd[n] = {'head': head, 'dh': E(dh) if dh else '', 'words': E(q).split(' ')}
    if book_head:
        HEAD = (f'<div class="head"><div class="pre">שולחן ערוך אורח חיים</div><h1>בהירות הגר"א</h1>'
                f'<div class="siman2">סימן {siman_heb}</div>'
                f'<div class="sub">ביאור הגר"א בלי ראשי תיבות, ותחתיו לשון כל מקור שהגר"א מביא</div></div>')
    else:
        HEAD = f'<div class="head"><div class="siman2">סימן {siman_heb}</div></div>'
    RUN = f'<span>בהירות הגר"א</span><span>שולחן ערוך אורח חיים · סימן {siman_heb}</span>'
    js = open('./paginate2.js', encoding='utf8').read()
    J = lambda x: json.dumps(x, ensure_ascii=False)
    doc = f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}{CSS2}{CSS3}{CSS4}</style></head><body>
<div id="book"></div>
<script>const TOK={J(toks)};const PARAS={J(paras)};const NOTES={J(nd)};const HEAD={J(HEAD)};const RUN={J(RUN)};const BOOKHEAD={J(book_head)};const SATITLE={J(E(sa_title))};const LET={J(LET)};const LETG={J(LETG)};
{js}</script></body></html>"""
    h = out_pdf + '.html'
    open(h, 'w', encoding='utf8').write(doc)
    subprocess.run(['python3', './pdf2.py', os.path.abspath(h), out_pdf], check=True,
                   env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'})
    if not os.environ.get('KEEPHTML'): os.remove(h)

CSS4 = """
.ptop{background:#f7efe0;border:1.5px solid #b98b4a;border-radius:8px;padding:8px 13px 6px;margin-bottom:8px}
.ptop:empty{display:none}
.ptop .lbl{background:#7a2e1d}
.ptop .main{font-size:14.6pt;font-weight:500;text-align:justify;line-height:1.6}
.ptop .rama{margin-top:3px;font-family:David,serif;font-size:12.8pt;text-align:justify;border-top:none;padding-top:0}
gl{font-size:12pt;color:#6a5a48}
.runhead{display:flex;justify-content:space-between;font-size:9pt;color:#8a6d4a;border-bottom:.6px solid #c9a978;padding-bottom:1px;margin-bottom:5px;flex:none}
.ptop .siman{text-align:center;font-weight:800;color:#7a2e1d;font-size:14pt}
.pmid{border-right:4px solid #1f4e5f;padding:0 12px 0 0;margin-bottom:6px}
.pmid:empty{display:none}
.gsub{display:inline-block;font-weight:800;color:#7a2e1d;font-size:11.5pt;border-bottom:1.5px solid #b98b4a;margin:4px 0 4px}
.gt{margin:0 0 6px;font-size:13.6pt;text-align:justify}
"""
