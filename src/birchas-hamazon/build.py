import re,html,base64
exec(open('content.py').read())
def esc(s):
    s=html.escape(s)
    return re.sub(r'\{([^}]*)\}',r'<span class="ins">\1</span>',s)
def render(items,acc):
    o=[]
    for it in items:
        k=it[0]
        if k in('line','big','bighl','pasuk'):
            cls={'line':'ln','big':'ln big','bighl':'ln big hl','pasuk':'ln pasuk'}[k]
            o.append(f'<div class="row {"first" if it[1] else "cont"}"><div class="{cls}">{esc(it[2])}</div></div>')
        elif k=='chatima': o.append(f'<div class="chat"><span>{esc(it[1])}</span></div>')
        elif k=='note': o.append(f'<div class="note">{esc(it[1])}</div>')
        elif k=='small': o.append(f'<div class="small">{esc(it[1])}</div>')
        elif k=='title': o.append(f'<div class="title">{esc(it[1])}</div>')
        elif k=='sub': o.append(f'<div class="sub">{esc(it[1])}</div>')
        elif k=='box': o.append(f'<div class="box"><div class="boxt">{esc(it[1])}</div>{"".join(render(it[2],acc))}</div>')
    return o
pages=[]
def img(p): return 'file:///home/claude/bench/'+p
pages.append(f'<section class="full"><img src="{img("hi-01.jpg")}"></section>')
pages.append(f'<section class="full"><img src="{img("hi-02.jpg")}"></section>')
for s in S:
    pages.append(f'<section class="sec h%d" style="--bg:{s["bg"]};--acc:{s["acc"]}"><img class="head" src="{img("head%d.jpg"%s["head"])}"><div class="body">{"".join(render(s["items"],s["acc"]))}</div></section>'.replace('sec h%d','sec h%d'%s["head"]))
css='''
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;direction:rtl;font-family:"Frank Ruehl CLM";color:#211b14}
section{page-break-before:always;break-before:page}
section:first-child{break-before:auto}
.full img{width:210mm;height:297mm;display:block}
.sec{background:transparent;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.head{width:210mm;display:block}
.body{padding:5mm 13mm 8mm 13mm}
.row{break-inside:avoid}
.row.first{margin-top:2.2mm}
.row.cont .ln{padding-right:7mm}
.ln{font-size:20.5px;line-height:1.5;font-weight:500}
.ln.big{font-size:22px;line-height:1.45}
.ln.hl{color:#0c5c6c;font-weight:700}
.ln.pasuk{font-size:19.5px}
.lab{font-family:"David CLM";font-weight:700;font-size:12.5px;color:var(--acc);border-right:2px solid var(--acc);padding-right:2mm;align-self:stretch;padding-top:1.4mm;line-height:1.25}
.lab.e{border-right:2px solid var(--acc);opacity:.45}
.row.cont .lab{border-right-style:dotted}
.ins{font-family:"David CLM";font-weight:700;font-size:.7em;color:var(--acc)}
.chat{text-align:center;margin:4mm 0 3mm;break-inside:avoid}
.chat span{display:inline-block;background:var(--acc);color:#fff;border-radius:20px;padding:1.5mm 7mm;font-size:20px;font-weight:700}
.chat .ins{color:#fff}
.note{font-family:"David CLM";font-weight:700;font-size:13.5px;color:var(--acc);text-align:center;margin:3mm 6mm;line-height:1.45}
.small{font-family:"David CLM";font-size:11.5px;color:var(--acc);text-align:center;margin:5mm 8mm 0;line-height:1.4}
.title{font-weight:700;font-size:21px;color:var(--acc);text-align:center;margin:6mm 0 1mm}
.sub{font-weight:700;font-size:16px;color:var(--acc);margin:3mm 0 0;border-bottom:1px solid var(--acc);display:inline-block}
.box{border:1.6px solid var(--acc);border-radius:10px;padding:1mm 5mm 2mm;margin:3mm 0;background:rgba(255,255,255,.5);break-inside:auto}
.boxt{font-family:"David CLM";font-weight:700;font-size:14px;color:var(--acc);text-align:center;margin-top:1mm}
.box .ln{font-size:17.5px;line-height:1.45}
.box .chat span{font-size:17px}
.h10 .ln{font-size:18.6px;line-height:1.42}
.h10 .row.first{margin-top:1.5mm}
.h10 .title{margin:3mm 0 0}
.h10 .body{padding-top:3mm;padding-bottom:3mm}
'''
open('bench.html','w').write(f'<!doctype html><html lang="he"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(pages)}</body></html>')
