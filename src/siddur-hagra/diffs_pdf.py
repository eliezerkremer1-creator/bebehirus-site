import json,html
from weasyprint import HTML
F='file:///home/claude/siddur/fonts/'
P=[]
for t,x in json.load(open('diffs.json')):
    if t=='title': P.append(f'<h1>{html.escape(x)}</h1>')
    elif t=='h': P.append(f'<h2>{html.escape(x)}</h2>')
    elif t=='note': P.append(f'<p class="n">{html.escape(x)}</p>')
    else: P.append(x)
css=f'''@font-face{{font-family:K;src:url({F}KeterYG-Medium.ttf)}}@font-face{{font-family:K;font-weight:700;src:url({F}KeterYG-Bold.ttf)}}
@page{{size:A5;margin:12mm 11mm;@bottom-center{{content:counter(page);font:8pt K}}}}
body{{direction:rtl;font-family:K;margin:0}} h1{{font-size:15pt;text-align:center}} h2{{font-size:12.5pt;margin:4mm 0 1mm}} .n{{font-size:9.5pt;color:#444}}'''
HTML(string=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(P)}</body></html>').write_pdf('diffs.pdf')
