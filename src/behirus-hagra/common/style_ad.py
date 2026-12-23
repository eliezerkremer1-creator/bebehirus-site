# -*- coding: utf-8 -*-
# Common style for בהירות הגר"א, matched to the original א'-ד' PDF (David Libre, same sizes/colours)
F = '/home/claude/fonts'

CSS = f"""
@font-face {{ font-family: 'DL'; font-weight: 400; src: url(file://{F}/david-libre-400.ttf); }}
@font-face {{ font-family: 'DL'; font-weight: 700; src: url(file://{F}/david-libre-700.ttf); }}
@font-face {{ font-family: 'FR'; font-weight: 400; src: url(file://{F}/frank-ruhl-libre-400.ttf); }}
@page {{
  size: A4; margin: 20mm 15mm 15mm 15mm;
  @top-right {{ content: 'בהירות הגר"א'; font-family: 'DL'; font-size: 9pt; color:#8a6d4a; vertical-align: bottom; padding-bottom: 1.5mm; border-bottom: .6pt solid #c9a978; }}
  @top-left {{ content: 'שולחן ערוך אורח חיים · ' string(siman); font-family: 'DL'; font-size: 9pt; color:#8a6d4a; vertical-align: bottom; padding-bottom: 1.5mm; border-bottom: .6pt solid #c9a978; }}
}}
@page :first {{ @top-right {{ content: none; border: none; }} @top-left {{ content: none; border: none; }} }}
html {{ direction: rtl; }}
body {{ font-family: 'DL', 'FR'; font-size: 13.6pt; color:#1d1a16; margin:0; }}
.sim {{ string-set: siman content(); font-size: 1px; color: transparent; height: 0; overflow: hidden; line-height: 0; margin:0; }}
.newsiman {{ break-before: page; }}
.top {{ text-align:center; margin: 0 0 5mm; }}
.top .sm {{ font-size: 12pt; color:#5b4a3a; font-weight:700; }}
.top h1 {{ font-size: 30pt; color:#7a2e1d; margin: 3mm 0 3mm; font-weight:700; }}
.top h2 {{ font-size: 17pt; color:#1f4e5f; margin: 0 0 2mm; font-weight:700; }}
.top .desc {{ font-size: 12pt; color:#5b4a3a; }}
.top .rule {{ border-top: 1.5pt solid #7a2e1d; margin: 3mm 0 0; }}
.stitle {{ text-align:center; font-size: 17pt; font-weight:700; color:#1f4e5f; margin: 0 0 2mm; }}
.srule {{ border-top: 1.5pt solid #7a2e1d; margin: 0 0 5mm; }}
.sheet {{ margin: 0 0 6mm; }}
.pill {{ display:inline-block; font-weight:700; font-size: 11pt; color:#fff; padding: .8mm 3.5mm; border-radius: 2.5mm; margin-bottom: 2.5mm; }}
.p-sa {{ background:#7a2e1d; }} .p-gra {{ background:#1f4e5f; }} .p-mk {{ background:#2f6b4f; }}
.box {{ background:#f7efe0; border: .8pt solid #b98b4a; border-radius: 2.5mm; padding: 3mm 4.5mm 3mm; margin: 0 0 4mm; break-inside: avoid; }}
.sa {{ font-weight:700; font-size: 14.6pt; line-height: 1.7; text-align: justify; }}
.sa p {{ margin: 0 0 1mm; }}
.sa .head {{ display:block; text-align:center; color:#7a2e1d; margin-bottom: 1mm; }}
.sa .l {{ color:#1d1a16; }}
.sa .hg {{ color:#7a2e1d; font-weight:700; }}
.sa small, .sa .rema {{ font-weight:400; font-size: 12.8pt; }}
.gra {{ border-right: 3pt solid #1f4e5f; padding-right: 4mm; margin: 0 0 5mm; }}
.seif {{ font-weight:700; color:#7a2e1d; font-size:11.5pt; display:inline-block; border-bottom: .8pt solid #b98b4a; padding-bottom: .5mm; margin: 1mm 0 2.5mm; break-after: avoid; }}
.gra p {{ margin: 0 0 3mm; font-size: 13.6pt; line-height: 1.7; text-align: justify; orphans: 2; widows: 2; }}
.dh {{ font-weight:700; color:#1f4e5f; }}
.q {{ font-weight:700; color:#8a3a1c; }}
sup {{ font-size: 9.5pt; color:#b0412b; font-weight:700; line-height: 0; }}
.mk {{ border-top: 1pt solid #2f6b4f; padding-top: 1.5mm; }}
.mk > .pill {{ margin-top: 0; }}
.src {{ margin: 0 0 3mm; }}
.src .t {{ font-weight:700; font-size: 11.4pt; color:#2f6b4f; break-after: avoid; }}
.num {{ display:inline-block; width: 5mm; height:5mm; line-height:5mm; border-radius: 50%; background:#b0412b; color:#fff; text-align:center; font-size: 9.5pt; font-weight:700; margin-left: 1.5mm; }}
.src .note {{ font-size: 10.5pt; color:#6b6158; margin-top:.5mm; break-after: avoid; }}
.src .body {{ font-size: 12.2pt; line-height: 1.7; text-align: justify; margin-top: .8mm; orphans: 2; widows: 2; }}
.src .body b {{ color:#8a3a1c; }}
"""


def sheet(siman, sa, gra, srcs, top=None, V=lambda x: x):
    """one SA chunk + its Gra + its sources; sheets flow (no forced page break)."""
    head = f'<div class="sim">{siman}</div>'
    cls = 'sheet'
    if top == 'book':
        head += (f'<div class="top"><div class="sm">שולחן ערוך אורח חיים</div>'
                 f'<h1>בהירות הגר"א</h1><h2>{siman}</h2>'
                 f'<div class="desc">ביאור הגר"א בלי ראשי תיבות, ותחתיו לשון כל מקור שהגר"א מביא</div>'
                 f'<div class="rule"></div></div>')
    elif top == 'siman':
        cls += ' newsiman'
        head += f'<div class="stitle">{siman}</div><div class="srule"></div>'
    g = ''.join((f'<div class="seif">{s}</div>' if s else '') + ''.join(ps) for s, ps in gra)
    s = ''.join(f'<div class="src"><div class="t"><span class="num">{n}</span>{t}</div>'
                + (f'<div class="note">{note}</div>' if note else '')
                + f'<div class="body">{V(b)}</div></div>' for n, t, note, b in srcs)
    mk = f'<div class="mk"><div class="pill p-mk">מקורות</div>{s}</div>' if srcs else ''
    return (f'<div class="{cls}">{head}'
            f'<div class="box"><div class="pill p-sa">שולחן ערוך</div><div class="sa">{sa}</div></div>'
            f'<div class="gra"><div class="pill p-gra">ביאור הגר"א</div>{g}</div>{mk}</div>')


def page_html(body):
    return (f'<html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body>{body}</body></html>')
