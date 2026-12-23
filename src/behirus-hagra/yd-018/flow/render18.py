# -*- coding: utf-8 -*-
# בהירות הגר"א – יורה דעה סימן י"ח – סידור רציף (סעיף אחר סעיף)
import re, json, html, os, subprocess, sys
E = html.escape
F = '/home/claude/fonts/'
LET = ['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא','יב','יג','יד','טו','טז','יז','יח','יט','כ']
CSS = f"""
@font-face{{font-family:Frank;src:url('file://{F}FrankRuhlLibre.ttf');font-weight:300 900;unicode-range:U+0590-05FF,U+FB1D-FB4F}}
@font-face{{font-family:David;src:url('file://{F}DavidLibre-Regular.ttf');font-weight:400}}
@font-face{{font-family:David;src:url('file://{F}DavidLibre-Bold.ttf');font-weight:700}}
@page{{size:A4;margin:16mm 14mm 14mm}}
body{{margin:0;font-family:Frank,David,serif;color:#1d1a16;direction:rtl}}
.head{{text-align:center;margin:0 0 6mm}}
.head .pre{{font-size:13pt;font-weight:700;color:#5b4a3a}}
.head h1{{font-size:30pt;font-weight:800;color:#7a2e1d;margin:0;line-height:1.15}}
.head .siman2{{font-size:17pt;font-weight:800;color:#1f4e5f}}
.head .sub{{font-size:12pt;color:#5b4a3a}}
.seifblk{{break-before:page}}
.seifblk.first,.seifblk.join{{break-before:auto}}
.seifblk.join{{margin-top:8mm}}
.sa{{background:#f7efe0;border:1.5px solid #b98b4a;border-radius:8px;padding:6px 12px 7px;margin:0 0 8px;break-inside:avoid}}
.sa .siman{{text-align:center;font-family:David;font-weight:700;color:#7a2e1d;font-size:14.5pt;margin-bottom:2px}}
.sa .main{{font-size:14.6pt;font-weight:500;text-align:justify;line-height:1.55;display:inline}}
.sa .rama{{font-family:David;font-size:12.8pt;text-align:justify;line-height:1.6;display:inline}}
.sa .seif{{font-weight:800;color:#7a2e1d}}
.blk{{margin:0 0 8px;padding-right:10px;border-right:3px solid #b98b4a}}
.blk-h{{font-family:David;font-weight:700;color:#7a2e1d;font-size:10.5pt;margin-bottom:2px;break-after:avoid}}
.bhl{{font-family:David;font-size:10.5pt;color:#5b4a3a;margin:1px 0;line-height:1.6}}
.bl{{display:inline-block;background:#b98b4a;color:#fff;border-radius:3px;padding:0 3px;font-size:9.5pt;font-weight:700;margin-left:4px;line-height:1.3}}
.gra{{border-right-color:#1f4e5f}}
.gt{{font-size:12.59pt;font-weight:500;margin:0 0 3pt;line-height:20.6pt;text-align:justify}}
.gt b.d{{color:#1f4e5f;font-weight:700}}
.cit{{color:#8a3a1c;font-weight:700}}
sup{{font-family:David;font-size:9.5pt;font-weight:700;color:#b0412b;line-height:0;vertical-align:4pt}}
.lbl{{display:inline-block;background:#1f4e5f;color:#fff;font-weight:700;font-size:11pt;border-radius:6px 6px 0 0;padding:2px 10px;margin:6px 0 4px;break-after:avoid}}
.lbl.blbl{{background:#b98b4a}}
.fn{{border-right:2.2px solid #b98b4a;padding-right:8px;margin:0 0 8px}}
.gsrc .fn{{border-right-color:#1f4e5f}}
.head2{{break-after:avoid;margin-bottom:1px}}
.srct{{font-weight:700;color:#2f6b4f;font-size:11.4pt}}
.num{{display:inline-block;min-width:15px;height:15px;border-radius:50%;background:#b0412b;color:#fff;font-family:David;font-weight:700;font-size:9.5pt;text-align:center;line-height:15px;margin-left:5px;padding:0 1px}}
.bnum{{border-radius:3px;background:#b98b4a;min-width:13px;padding:0 3px}}
.note{{font-size:10.6pt;color:#6a5a48;line-height:1.5}}
.q{{font-family:David;font-size:12.2pt;line-height:18.6pt;text-align:justify}}
.pg{{white-space:nowrap}}
a.ref{{color:inherit;text-decoration:none}}
"""
def gtext(t):
    h = re.sub(r'\{(\d+)\}', lambda m: f'<sup>{m.group(1)}</sup>', E(t))
    return re.sub(r'⟨(.*?)⟩', lambda m: '<span class=cit>&quot;' + m.group(1) + '&quot;</span>', h)
def build_body(M, seifim, joins=()):
    gra, notes, bn, bh = M['gra'], M['notes'], M['bn'], M['bh']
    groups, cur = {}, 0
    for d, t in gra:
        if d == '#':
            cur = LET.index(t.replace('סעיף', '').replace("'", '').replace('"', '').strip()); continue
        groups.setdefault(cur, []).append((d, t))
    def src(badge, e):
        if e.get('aid'):
            head = badge + f'<span class="srct">{E(e["title"])}</span>' + (f'<div class="note">{E(e["note"])}</div>' if e['note'] else '')
            return f'<div class="fn" id="{e["aid"]}"><div class="head2">{head}</div><div class="q">{E(e["text"])}</div></div>'
        pg = f'<a class="ref" href="#{e["target"]}"><span class="pg"> (עמוד 00)</span></a>' if e.get('target') else ''
        head = badge + f'<span class="srct">{E(e["title"])}</span>' + f'<div class="note">{E(e["note"])}{pg}</div>'
        return f'<div class="fn"><div class="head2">{head}</div></div>'
    out = []; seen = set()
    for s, segs in enumerate(seifim):
        cls = 'seifblk' + (' first' if s == 0 else '') + (' join' if s in joins else '')
        h = '<div class="siman">סימן י"ח – דין בדיקת הסכין ופגימותיו. ובו כ\' סעיפים</div>' if s == 0 else ''
        first = True; parts = []
        for k, v in segs:
            words = v.split()
            pre = f'<span class="seif">({LET[s]})</span> ' if first else ''
            if k == 'm':
                parts.append(f'<span class="main">{pre}{E(v)}</span>')
            else:
                lab = '' if (words[0].startswith('(') or 'הגה:' in words) else '<b>הגה:</b> '
                txt = ' '.join('<b>הגה:</b>' if w == 'הגה:' else E(w) for w in words)
                parts.append(f'<span class="rama">{pre}{lab}{txt}</span>')
            first = False
        b = [f'<div class="sa">{h}' + ' '.join(parts) + '</div>']
        if bh.get(str(s)):
            b.append('<div class="blk"><div class="blk-h">באר הגולה</div>' + ''.join(
                f'<div class="bhl"><span class="bl">{E(l)}</span><b>{E(w)}</b> – {E(t)}.</div>' for l, w, t in bh[str(s)]) + '</div>')
        gl = groups.get(s, [])
        if gl:
            b.append('<div class="blk gra"><div class="blk-h">ביאור הגר"א</div>' + ''.join(
                f'<p class="gt"><b class="d">{E(d)}</b> {gtext(t)}</p>' for d, t in gl) + '</div>')
        srcs = []
        if bn.get(str(s)):
            srcs.append('<div class="lbl blbl">מקורות הבאר הגולה</div>')
            for e in bn[str(s)]:
                badge = f'<span class="num bnum">{E(e["letter"])}</span>' if e['letter'] else '<span class="num bnum" style="visibility:hidden">א</span>'
                srcs.append(src(badge, e))
        g = []
        for d, t in gl:
            for n in dict.fromkeys(re.findall(r'\{(\d+)\}', t)):
                if n not in seen: seen.add(n); g.append(n)
        if g:
            srcs.append('<div class="gsrc"><div class="lbl">מקורות הגר"א</div>' + ''.join(src(f'<span class="num">{n}</span>', notes[n]) for n in g) + '</div>')
        b.append('<div class="srcs">' + ''.join(srcs) + '</div>')
        out.append(f'<div class="{cls}" data-s="{s}" id="seif{s}">' + ''.join(b) + '</div>')
    out.append('<div style="display:none">' + ''.join(f'<a href="#seif{s}">.</a>' for s in range(len(seifim))) + '</div>')
    return '\n'.join(out)
HEAD = ('<div class="head"><div class="pre">שולחן ערוך יורה דעה</div><h1>בהירות הגר"א</h1>'
        '<div class="siman2">סימן י"ח</div><div class="sub">עם באר הגולה, ולשון כל המקורות</div></div>')
def make(body, out_pdf):
    hpath = out_pdf + '.html'
    open(hpath, 'w', encoding='utf8').write(f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{HEAD}{body}</body></html>')
    code = f'''
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(); pg.goto("file://{os.path.abspath(hpath)}")
    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.pdf(path={json.dumps(out_pdf)}, format="A4", print_background=True, prefer_css_page_size=True)
    br.close()'''
    subprocess.run(['python3', '-c', code], check=True)
