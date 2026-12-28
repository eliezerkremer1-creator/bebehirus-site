# -*- coding: utf-8 -*-
# Builds the print page (A4, two columns, every mishnah on a fresh page) from index.html.
# Usage: python3 make_pdf.py <fonts-dir>   -> print.html ; then Chrome headless prints it to PDF.
import io, re, sys
F = sys.argv[1]
s = io.open('index.html', encoding='utf8').read()
main = s[s.index('<main'):s.index('</main>')]
main = main[main.index('>')+1:]
main = re.sub(r'<nav class="nav">.*?</nav>', '', main, flags=re.S)
main = re.sub(r'<style>.*?</style>', '', main, flags=re.S)
main = re.sub(r'<script.*?</script>', '', main, flags=re.S)
i_k = main.index('<section class="box klali"'); i_m = main.index('<section class="mishna"')
front_head = main[:i_k]; front = main[i_k:i_m]; rest = main[i_m:]
parts = re.split(r'(?=<section class="mishna")', rest)
import json, os
TIGHT = json.load(open('tight.json')) if os.path.exists('tight.json') else {}
groups = []
for p in parts:
    if not p.strip(): continue
    h = re.search(r'<h2>([^<]*)</h2>', p).group(1)
    k = re.search(r'<p class="kesher">(.*?)</p>', p, flags=re.S)
    p = re.sub(r'<h2>[^<]*</h2>', '', p, count=1)
    if k: p = p.replace(k.group(0), '', 1)
    top = '<div class="top"><div class="rh"><span>מסכת מגילה · פרק א</span><b>%s</b><span>משנה בבהירות</span></div>%s</div>' % (h, ('<p class="kesher">%s</p>' % k.group(1)) if k else '')
    boxes = re.findall(r'<section class="box">.*?</section>', p, flags=re.S)
    mish = p[:p.index(boxes[0])]
    mek = ''.join(b for b in boxes if 'מקורות הפירוש' in b).replace('<section class="box">', '<section class="box mekor">')
    def title(b): return re.search(r'<h3>([^<]*)</h3>', b).group(1)
    def sec(name, bs, sub=False):
        if not bs: return ''
        inner = ''
        for b in bs:
            body = re.sub(r'<h3>[^<]*</h3>', '', b, count=1).replace('<section class="box">', '').replace('</section>', '')
            lab = ('<div class="subh">%s</div>' % title(b).replace('רקע – ', '')) if sub else ''
            inner += '<div class="sub">%s%s</div>' % (lab, body)
        return '<div class="sec"><div class="sech"><span>%s</span></div><div class="cols">%s</div></div>' % (name, inner)
    others = [b for b in boxes if 'מקורות הפירוש' not in b]
    rest = (sec('רקע', [b for b in others if title(b).startswith('רקע')], sub=True)
            + sec('ביאור השיטות', [b for b in others if title(b) == 'ביאור השיטות'])
            + sec('ביאור הטעמים', [b for b in others if title(b) == 'ביאור הטעמים']))
    assert sum(len(re.findall(r'class="n', x)) for x in others) == len(re.findall(r'class="n', rest)), h
    groups.append('<div class="grp t%d">' % TIGHT.get(h, 0) + '%s<div class="head">%s%s</div>%s</div>' % (top, mish, mek, rest))
css = '''
@font-face{font-family:FR;src:url("file://%(F)s/FrankRuhlLibre[wght].ttf");font-weight:300 900}
@font-face{font-family:KT;src:url("file://%(F)s/KeterYG-Bold.ttf");font-weight:700}
@font-face{font-family:KT;src:url("file://%(F)s/KeterYG-Medium.ttf");font-weight:400}
@font-face{font-family:DV;src:url("file://%(F)s/DavidLibre-Regular.ttf");font-weight:400}
@font-face{font-family:DV;src:url("file://%(F)s/DavidLibre-Medium.ttf");font-weight:500}
@font-face{font-family:DV;src:url("file://%(F)s/DavidLibre-Bold.ttf");font-weight:700}
@page{size:A4;margin:15mm 15mm 16mm}
*{box-sizing:border-box}
body{margin:0;font-family:DV,serif;font-size:11pt;line-height:1.48;color:#000;direction:rtl}
a{color:inherit;text-decoration:none}
.grp{break-before:page}
.cols{column-count:2;column-gap:9mm;column-rule:.4pt solid #999}
.top{margin-bottom:4mm}
.rh{display:flex;justify-content:space-between;align-items:baseline;border-bottom:.6pt solid #000;padding-bottom:1.2mm;font-size:9.5pt;color:#444}
.rh b{font-family:FR,serif;font-size:17pt;font-weight:700;color:#000}
.kesher{font-size:10pt;color:#444;margin:2mm 0 0;text-align:justify}
.guf{font-family:DV,serif;font-size:13.5pt;line-height:1.7;text-align:justify;margin:0 0 2.5mm}
.head{border-bottom:.8pt solid #000;margin-bottom:5mm;padding-bottom:2mm}
.mekor{font-size:9.5pt;line-height:1.4;margin:0;border-top:.4pt solid #999;padding-top:1.5mm;column-count:2;column-gap:9mm}
.mekor h3{display:none}
.mekor .n{margin:0 0 .8mm;break-inside:avoid}
.mekor .dh{font-size:10pt}
.mekor .src{font-size:8.5pt}
.guf b{font-family:KT,FR,serif;font-weight:700;font-size:16pt}
.guf .q{color:#333}
.guf sup{font-size:7.5pt;font-weight:700;line-height:0}
.box{margin:0 0 3.5mm}
.sec{margin:0 0 5mm}
.t1{font-size:10.5pt}.t1 .guf{font-size:13pt;line-height:1.62}.t1 .guf b{font-size:15.2pt}.t1 .sec{margin-bottom:3.5mm}
.t2{font-size:10pt;line-height:1.42}.t2 .guf{font-size:12.5pt;line-height:1.55}.t2 .guf b{font-size:14.5pt}.t2 .sec{margin-bottom:3mm}.t2 .sech span{font-size:12.5pt}
.sech{display:flex;align-items:center;gap:4mm;margin:0 0 2.5mm;break-after:avoid}
.sech::before,.sech::after{content:"";flex:1;border-top:.8pt solid #000}
.sech span{font-family:FR,serif;font-weight:700;font-size:14pt;letter-spacing:.4pt;border:.8pt solid #000;padding:.4mm 5mm}
.sub{margin:0 0 2mm}
.subh{font-family:FR,serif;font-weight:700;font-size:10.5pt;margin:0 0 1mm;break-after:avoid;border-bottom:.4pt solid #999;display:inline-block;padding-left:3mm}
.head{border-bottom:0 !important;margin-bottom:4mm !important}
.box h3{font-family:FR,serif;font-size:12pt;font-weight:700;margin:0 0 1.2mm;text-align:center;letter-spacing:.3pt;break-after:avoid}
.box h3::before,.box h3::after{content:" · ";color:#777}
.n{margin:0 0 1.8mm;text-align:justify;orphans:2;widows:2}
.dh{font-family:KT,FR,serif;font-weight:700;font-size:12.5pt}
.ps{font-family:FR,serif}
.src{color:#555;font-size:9.5pt}
.mk{padding-right:5mm;position:relative}
.mk .mkn{position:absolute;right:0;top:0;font-weight:700}
.num{font-weight:700;margin-left:1.5mm}
.title{text-align:center;margin:0 0 6mm;border-bottom:.6pt solid #000;padding-bottom:4mm}
.title .bsd{font-size:9pt;text-align:left;color:#444}
.title h1{font-family:FR,serif;font-size:30pt;font-weight:700;margin:2mm 0 0}
.title .sub{font-family:FR,serif;font-size:15pt;margin-top:1mm}
.klali h2,.perek h2{font-family:FR,serif;font-size:15pt;text-align:center;margin:0 0 2.5mm}
.perek{margin-top:5mm;border-top:.6pt solid #000;padding-top:3mm}
.perek .kesher{font-size:11pt;color:#000}
''' % {'F': F}
title = '<div class="title"><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">מסכת מגילה · פרק א</div></div>'
front = re.sub(r'<section class="box klali"[^>]*>\s*(<h2>[^<]*</h2>)', r'<section class="klali">\1<div class="cols">', front, count=1)
front = front.replace('</section>', '</div></section>', 1)
out = '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body>%s%s%s</body></html>' % (css, title, front, ''.join(groups))
io.open('print.html', 'w', encoding='utf8').write(out)
print(len(groups), 'mishnayos')
