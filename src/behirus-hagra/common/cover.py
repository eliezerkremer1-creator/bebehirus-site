# -*- coding: utf-8 -*-
# שער לספר "בהירות הגר"א" – cover(chelek, siman, title, out_pdf) ; prepend(cover_pdf, book_pdf)
import os, subprocess, sys
F = 'file:///tmp/claude-0/fonts/'
ORN = '''<svg viewBox="0 0 300 40" width="300" height="40"><g fill="none" stroke="#b98b4a" stroke-width="1.4">
<path d="M10 20 H118"/><path d="M182 20 H290"/>
<path d="M118 20 q16 -16 32 0 q16 16 32 0"/><path d="M118 20 q16 16 32 0 q16 -16 32 0"/>
<circle cx="150" cy="20" r="4" fill="#7a2e1d" stroke="none"/><circle cx="10" cy="20" r="2.4" fill="#b98b4a" stroke="none"/><circle cx="290" cy="20" r="2.4" fill="#b98b4a" stroke="none"/></g></svg>'''
CORNER = '''<svg class="c {p}" viewBox="0 0 60 60" width="60" height="60"><g fill="none" stroke="#b98b4a" stroke-width="1.6">
<path d="M4 56 V4 H56"/><path d="M12 56 V12 H56" stroke-width=".8"/><path d="M4 4 q22 6 26 26 q-20 -4 -26 -26z" fill="#e9d6b0"/>
<circle cx="20" cy="20" r="3" fill="#7a2e1d" stroke="none"/></g></svg>'''

def html(chelek, siman, title):
    corners = ''.join(CORNER.format(p=p) for p in ('tr', 'tl', 'br', 'bl'))
    return f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Frank;src:url("{F}frank.ttf");font-weight:300 900}}
@font-face{{font-family:David;src:url("{F}david.ttf")}}
@page{{size:A4;margin:0}}
body{{margin:0;font-family:Frank,David,serif;color:#1d1a16}}
.cv{{width:210mm;height:297mm;box-sizing:border-box;padding:14mm;background:#fbf6ec;position:relative}}
.fr{{height:100%;box-sizing:border-box;border:2.5px solid #7a2e1d;outline:1px solid #b98b4a;outline-offset:-7px;position:relative;
     display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:20mm 18mm}}
.c{{position:absolute}} .tr{{top:10px;right:10px;transform:scaleX(-1)}} .tl{{top:10px;left:10px}}
.br{{bottom:10px;right:10px;transform:scale(-1,-1)}} .bl{{bottom:10px;left:10px;transform:scaleY(-1)}}
.bsd{{position:absolute;top:9mm;right:11mm;font-family:David;font-size:11pt;color:#5b4a3a}}
.pre{{font-size:19pt;font-weight:700;color:#5b4a3a;letter-spacing:1px}}
h1{{font-size:62pt;font-weight:800;color:#7a2e1d;margin:4mm 0 0;line-height:1.1}}
.ch{{font-size:30pt;font-weight:800;color:#1f4e5f;margin-top:10mm}}
.si{{font-size:46pt;font-weight:800;color:#7a2e1d;margin:2mm 0}}
.t{{font-size:18pt;color:#3b3026;margin-bottom:10mm}}
.box{{border-top:1.5px solid #b98b4a;border-bottom:1.5px solid #b98b4a;padding:5mm 6mm;font-size:15.5pt;line-height:1.7;color:#3b3026;max-width:140mm}}
.box b{{color:#7a2e1d}}
.foot{{position:absolute;bottom:22mm;font-size:12pt;color:#8a6d4a}}
</style></head><body><div class="cv"><div class="fr">{corners}<div class="bsd">בס"ד</div>
<div class="pre">קונטרס</div><h1>בהירות הגר"א</h1>{ORN}
<div class="ch">שולחן ערוך {chelek}</div><div class="si">סימן {siman}</div><div class="t">{title}</div>
<div class="box">עם <b>באר הגולה</b> ו<b>ביאור הגר"א</b><br>כל ראשי התיבות והקיצורים נפתחו<br>ולשון כל המקורות במלואה</div>
<div class="foot">{ORN}</div></div></div></body></html>'''

def cover(chelek, siman, title, out_pdf):
    h = out_pdf + '.html'; open(h, 'w', encoding='utf8').write(html(chelek, siman, title))
    code = f'''from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto("file://{os.path.abspath(h)}"); pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500); pg.pdf(path="{out_pdf}", format="A4", print_background=True, prefer_css_page_size=True); b.close()'''
    subprocess.run(['python3', '-c', code], check=True, env={**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': '/opt/pw-browsers'})
    os.remove(h)

def prepend(cover_pdf, book_pdf):
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter()
    for f in (cover_pdf, book_pdf):
        for p in PdfReader(f).pages: w.add_page(p)
    tmp = book_pdf + '.tmp'; w.write(tmp); os.replace(tmp, book_pdf)

if __name__ == '__main__':
    cover('יורה דעה', "ב'", 'אם שחיטת עובד כוכבים ומומר כשרה. ובו י"א סעיפים', sys.argv[1])
