import json,html,sys,re
sys.path.insert(0,'/home/claude/siddur')
import pesukim as PK
from weasyprint import HTML
F='/home/claude/speech/fnt/package/files/'
S=[]
for f in sys.argv[1:-1]: S+=json.load(open(f))
def _cl(x,t='t'):
    if not isinstance(x,str): return [_cl(y,t) for y in x]
    x=x.replace('\u0592','').replace('\u05ba','\u05b9')
    def _h(m):
        nxt=re.sub('[\u0591-\u05c7]','',m.group(2))
        return m.group(1)+('יְהֹוָה' if re.match('(אלה|ממקומו|הגדלה)',nxt) else 'ה׳')+' '+m.group(2)
    if t in ('t','pasuk','small','big','poem'): x=re.sub(r'(^|\s)ה׳ (\S+)',_h,x)
    x=re.sub('([בלוכד](?:\u05bc?\u05b7\u05bc?))י\u05b0(?=ה\u05b9)','\\1י',x)
    x=re.sub('([\u05b0-\u05c7])\\1+','\\1',x)
    while '\u05b0\u05b0' in x: x=x.replace('\u05b0\u05b0','\u05b0')
    return x
S=[(t,_cl(x,t)) for t,x in S]
def _c(w): return re.sub('[^\u05D0-\u05EA]','',w)
_EX={'אחרים','נכר','העמים','הגוים','מסכה','כסף','זהב','מצרים','הנכר','אלילים','אחר','זרים'}
def annot(line):
    toks=re.split(r'(\s+|\u05BE|&nbsp;)',line)
    out=[]; lastE=-99; wi=0
    for i,tk in enumerate(toks):
        c=_c(tk); nxt=''
        if c: wi+=1
        for j in range(i+1,len(toks)):
            if _c(toks[j]): nxt=_c(toks[j]); break
        lab=None
        if re.fullmatch(r'[ובלכמשה]{0,3}יהוה',c): lab='אדון הכל'
        elif (re.fullmatch(r'[ובלכמשה]{0,2}אל(ו)?ה(ים|ינו|יך|יכם|יו|יהם|יה|י|ך|נו)',c) or re.fullmatch(r'[ובלכמשה]{0,2}אלוה',c)) and nxt not in _EX:
            if wi-lastE>3: lab='תקיף ובעל היכולת<br>ובעל הכחות כולם'
            lastE=wi
        if lab: out.append(f'<span class="sh"><span class="ov">{lab}</span><span class="w">{tk}</span></span>')
        else: out.append(tk)
    return ''.join(out)
BRK=json.load(open('/home/claude/siddur/brk/breaks.json'))
def _k(t): return re.sub(r'[^\u05D0-\u05EA]','',re.sub('[\u0591-\u05C7]','',t))
def manual(g):
    br=BRK.get(_k(g))
    if not br: return None
    toks=g.split(); ks=[_k(t) for t in toks]; cut=set(); pos=1
    for e in br:
        ew=[_k(w) for w in e.split()]
        for i in range(pos,len(toks)):
            if ks[i:i+len(ew)]==ew: cut.add(i); pos=i+1; break
    return ''.join(('\n' if i in cut else (' ' if i else ''))+t for i,t in enumerate(toks))
def fw(x,bold=True):
    segs=[g for g in re.split(r'(?<=:)\s+',x) if g.strip()]
    out=[]; first=True
    pieces=[]
    for g in segs:
        m=PK.find(g)
        if not m: m=PK.loose(g)
        if m: pieces.append(m)
        else: pieces+=PK.split(g)
    for ref,g in pieces:
        if ref:
            t=g.replace('\u05BD\u05BD','\u05BD')
            out.append(f'<span class="ln pk" title="{ref}">{annot(html.escape(t))}</span>')
            first=False; continue
        g2=manual(g)
        if g2 is None:
            g2=re.sub(r'(מ[\u0591-\u05C7]*ל[\u0591-\u05C7]*ך[\u0591-\u05C7]*\s+ה[\u0591-\u05C7]*ע[\u0591-\u05C7]*ו[\u0591-\u05C7]*ל[\u0591-\u05C7]*ם[\u0591-\u05C7]*)\s+(?=(?:\S+\s+){6,}\S)',r'\1\n',g)
            g2=re.sub(r'(?<=[.;,])\s+','\n',g2)
            g2=re.sub(r'\s+(?=ב[\u0591-\u05C7]*ר[\u0591-\u05C7]*ו[\u0591-\u05C7]*ך[\u0591-\u05C7]*\s+א[\u0591-\u05C7]*ת[\u0591-\u05C7]*ה)','\n',g2)
        for k,ln in enumerate([y for y in g2.split('\n') if y.strip()]):
            e=html.escape(ln)
            if first and bold:
                p=e.split(' ',1); e=f'<b>{p[0]}</b> '+(p[1] if len(p)>1 else ''); first=False
            out.append(f'<span class="ln">{annot(e)}</span>')
    return ''.join(out)
body=[]; toc=[]; n=0
for t,x in S:
    if t=='title':
        n+=1; toc.append(f'<li><a href="#s{n}">{html.escape(x)}</a></li>'); body.append(f'<h1 id="s{n}">{x}</h1>')
    elif t=='rawsmall': body.append(f'<p class="small">{x}</p>')
    elif t=='raw': body.append(f'<p class="t" style="font-size:12pt;text-align:justify">{x}</p>')
    elif t=='note': body.append(f'<p class="note">{html.escape(x)}</p>')
    elif t=='small': body.append(f'<p class="small">{fw(x,False)}</p>')
    elif t=='big': body.append(f'<p class="big">{html.escape(x)}</p>')
    elif t=='h': body.append(f'<h2>{html.escape(x)}</h2>')
    elif t=='ana':
        import re as _r
        parts=[p.strip() for p in x.split(':') if p.strip()]
        rows=''
        for p in parts:
            ini=''.join(w[0] for w in _r.sub(r'[\u0591-\u05C7]','',p).split())
            rows+=f'<tr><td>{html.escape(p)}</td><td class="ini">{ini}</td></tr>'
        body.append(f'<table class="poem ana">{rows}</table>')
    elif t=='pasuk': body.append(f'<p class="t">{fw(x)}</p>')
    elif t=='poem':
        rows=''
        for l in x:
            a,_,b=l.partition(',')
            rows+=f'<tr><td class="r">{html.escape(a.strip())}</td><td class="l">{html.escape(b.strip())}</td></tr>'
        body.append(f'<table class="poem">{rows}</table>')
    else: body.append(f'<p class="t">{fw(x)}</p>')
css=f'''
b{{font-size:12pt}}
.cb{{font-family:'DejaVu Sans';font-size:15pt;margin-left:4pt}}
@font-face{{font-family:FR;src:url(file:///home/claude/siddur/fonts/KeterYG-Medium.ttf);font-weight:400}}
@font-face{{font-family:FR;src:url(file:///home/claude/siddur/fonts/KeterYG-Bold.ttf);font-weight:700}}
@font-face{{font-family:STAM;src:url(file:///home/claude/siddur/fonts/StamAshkenazCLM.ttf)}}
@font-face{{font-family:TA;src:url(file:///home/claude/siddur/fonts/StamTaamim4.ttf)}}
.ln{{display:block;text-align:right}} .rh{{position:running(hdr);text-align:center;line-height:1}} .rh .q{{font-family:FR;font-size:7pt;color:#333;display:block;margin-bottom:1mm;white-space:nowrap}} .rh .q b{{font-size:7.5pt;font-weight:700;color:#000}} .rh .qq{{position:relative;display:inline-block}} .rh .src{{font-size:5.5pt;color:#666;position:absolute;right:100%;top:1pt;padding-right:3pt;white-space:nowrap}} .rh img{{height:10mm}} .pk2{{padding-right:1.2em}} .sh{{display:inline-block;text-align:center;line-height:1.15;text-indent:0}} .sh .w{{display:block}} .ov{{display:block;margin:0 -9em;font-family:FR;font-size:5pt;font-weight:400;color:#666;white-space:nowrap;line-height:1}} .pk{{font-family:TA;font-size:1.1em;line-height:2}}
@page{{size:A5;margin:24mm 14mm 15mm 14mm;
 @top-center{{content:element(hdr);vertical-align:bottom;padding-bottom:1mm}}
 @top-right{{content:string(sec);font-family:FR;font-size:8.5pt;color:#555;vertical-align:bottom;padding-bottom:1.5mm}}
 @bottom-center{{content:counter(page, hebrew);font-family:FR;font-size:10pt}}}}
@page :first{{@top-center{{content:none}} @top-right{{content:none}} @bottom-center{{content:none}}}}
@page front{{@top-center{{content:none}} @top-right{{content:none}} @bottom-center{{content:none}}}}
.cover,.toc{{page:front}}
body{{direction:rtl;font-family:FR;font-size:14pt;line-height:1.75;text-align:justify}}
h1{{string-set:sec content();page-break-before:always;font-family:STAM;font-weight:400;text-align:center;font-size:26pt;line-height:1.3;margin:2mm 0 5mm;padding-bottom:2mm;border-bottom:0.8pt solid #000}}
p{{margin:0 0 2.5mm}}
b{{font-weight:700;font-size:16pt}}
h2{{font-family:FR;font-weight:700;text-align:center;font-size:14pt;margin:5mm 0 2mm}} .ini{{font-size:10pt;color:#444;padding-right:6mm}} .note{{font-size:9.5pt;line-height:1.45;color:#333;margin-top:2mm;text-align:justify}}
.small{{font-size:11.5pt;line-height:1.5}}
.big{{font-size:18pt;text-align:center;font-weight:700}}
.poem{{margin:3mm auto;border-collapse:collapse;line-height:1.7}} .poem td{{padding:0 3mm;white-space:nowrap}} .r{{text-align:right}} .l{{text-align:right}}

.cover{{page-break-after:always;text-align:center;padding-top:45mm}} .ct{{font-family:STAM;font-size:44pt}} .cs{{font-family:STAM;font-size:30pt;margin:6mm 0 20mm}} .cn{{font-size:12pt;margin-top:6mm}}
.toc{{page-break-after:always}} .toc ul{{list-style:none;padding:0;font-size:12pt;line-height:1.6;margin:0}} .toc a{{color:#000;text-decoration:none}} .toc a::after{{content:leader('.') target-counter(attr(href),page,hebrew);}} .toc h1{{page-break-before:avoid;string-set:none}}
'''
cover=''
if len(sys.argv)>3:
    cover='<div class="cover"><div class="ct">סדר התפלה</div><div class="cs">כנוסח הגר"א</div><div class="cn">על פי סידור אזור אליהו, ובהשוואה למקורות הגר"א (מעשה רב, ביאור הגר"א)</div><div class="cn">טיוטה</div></div><div class="toc"><h1>תוכן העניינים</h1><ul>'+''.join(toc)+'</ul></div>'
RH='<div class="rh"><span class="q"><span class="qq">שִׁוִּיתִי ה׳ לְנֶגְדִּי תָמִיד – זֶהוּ <b>כָּל</b> מַעֲלַת הַצַּדִּיקִים<span class="src">(ביאור הגר"א או"ח סי׳ א)</span></span></span><img src="file:///home/claude/siddur/fonts/shem.svg"></div>'
HTML(string=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{RH}{cover}{"".join(body)}</body></html>').write_pdf(sys.argv[-1])
