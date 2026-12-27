import re,html,io,contextlib,sys
ns={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('mk.py',encoding='utf8').read(),ns)
body,INTRO=ns['body'],ns['INTRO']
_b=[];_last=0;FM='<i class="fnm"></i>'
def _fn(ps): return '<span class="fn">'+''.join(f'<span class="fp">{q}</span>' for q in ps)+'</span>'
for x in body:
    if x.startswith('<aside class="hea">'):
        ps=re.findall(r'<p>(.*?)</p>',x,flags=re.S)
        # מספר ההערה עומד ליד המילה שעליה היא נאמרה (הסימן ‡ בקובץ הטקסט)
        k=sum(y.count(FM) for y in _b[_last:])
        if k==0:
            assert _b and _b[-1].endswith('</div>'); _b[-1]=_b[-1][:-6]+_fn(ps)+'</div>'
        else:
            assert k==1 or k==len(ps),(k,len(ps),ps[0][:40])
            parts=[ps] if k==1 else [[p] for p in ps]
            for i in range(_last,len(_b)):
                while FM in _b[i]: _b[i]=_b[i].replace(FM,_fn(parts.pop(0)),1)
        _last=len(_b)
    else: _b.append(x)
assert not any(FM in y for y in _b)
body=_b

t=open('h3.txt',encoding='utf8').read().split('\n')
i=next(k for k,x in enumerate(t) if x.startswith('והלכתי בו בדרך של מי'))
cov=[]
for x in t[i:i+12]:
    if x.strip() and not x.startswith('@'): cov.append(x.strip())
    if 'בספר כזה' in x: break
assert len(cov)==6 and cov[-1].endswith('בספר כזה.'),cov
F='file:///home/claude/hl/fonts/'
def ff(fam,file,w): return f'@font-face{{font-family:"{fam}";src:url("{F}{file}-hebrew-{w}-normal.woff2");font-weight:{w}}}'
PDT=[
'הקונטרס שלפניך הוא ההקדמה שכתב רבנו בחיי ב״ר יוסף הדיין זצ״ל לספרו חובות הלבבות.',
'רבנו בחיי כתב את ספרו בלשון ערבית. כאן הדברים מתורגמים מחדש ללשון הקודש מן המקור הערבי עצמו (כתאב אלהדאיה אלי פראיץ׳ אלקלוב), על פי מהדורת א״ש יהודה, ליידן תרע״ב.',
'בתרגום הזה השתדלנו מאוד לשמור על שני דברים יחד: על הבהירות, ועל הנאמנות למקור. הבהירות – שכל שורה תהיה מובנת לקורא של היום, בלשון שמדברים בה, בלי מילים שאינן מוכרות. והנאמנות למקור – שלא ייכתב כאן אלא מה שכתב רבנו בחיי, בלי להוסיף עליו עניין שאינו בדבריו.',
'הדברים מסודרים לפי העניין, שורה אחר שורה.',
'בתחתית העמוד הוספתי הערות. עיקר כוונתי בהן להדגיש את החידושים הגדולים שבדברי רבנו בחיי.',
'באמת החלק הזה נקרא בספר רק "הקדמה", ולא "שער חיוב חובות הלבבות". נתתי לו את השם הזה מפני חשיבותו. כי אין זו עוד הקדמה ככל ההקדמות: היא מבררת שחובות הלבבות הן חובה גמורה על כל אדם, והיא מלהיבה את הלב לרצות לעבוד את ה׳ בלב שלם.',
'ויהי רצון שנזכה שיתקיים בנו מה שנאמר: "ומל ה׳ אלהיך את לבבך ואת לבב זרעך לאהבה את ה׳ אלהיך בכל לבבך ובכל נפשך למען חייך" (דברים ל, ו).',
]
PD='<section class="pd"><div class="pdh">פתח דבר</div>'+''.join('<p>'+html.escape(ns['_quotes'](q)).replace('&quot;','"')+'</p>' for q in PDT)+'<div class="pde">להערות ולתיקונים, ולקבלת הקונטרסים: <span>bebehirus@gmail.com</span></div></section>'
assert '\u05b0' in PD or '\u05b7' in PD, 'pasuk not pointed'
FCF='@font-face{font-family:"FC";src:url("file:///home/claude/hl/fonts2/FrankRuehlCLM-Bold.otf");font-weight:700}'
fonts=''.join([ff('FR','frank-ruhl-libre',w) for w in (400,500,700,900)]+[ff('DL','david-libre',w) for w in (400,500,700)]+[ff('NS','noto-serif-hebrew',w) for w in (400,700)])
G='#2a7fb8'
def corner(pos,tf): return f'<svg class="cn" style="{pos}" viewBox="0 0 100 100"><g transform="{tf}" fill="none" stroke="{G}" stroke-width="1.6" stroke-linecap="round"><path d="M4 96V30C4 14 14 4 30 4H96"/><path d="M12 96V34C12 20 20 12 34 12H96" stroke-width=".8"/><path d="M4 30c16 0 26-10 26-26"/><path d="M22 58c0-20 16-36 36-36"/><path d="M22 58c8 0 14-6 14-14s-6-12-12-10"/><path d="M58 22c0 8-6 14-14 14s-12-6-10-12"/><circle cx="30" cy="30" r="3.2" fill="{G}" stroke="none"/><circle cx="70" cy="8" r="1.6" fill="{G}" stroke="none"/><circle cx="8" cy="70" r="1.6" fill="{G}" stroke="none"/></g></svg>'
CORN=corner('top:4mm;left:4mm','')+corner('top:4mm;right:4mm','translate(100,0) scale(-1,1)')+corner('bottom:4mm;left:4mm','translate(0,100) scale(1,-1)')+corner('bottom:4mm;right:4mm','translate(100,100) scale(-1,-1)')
FL=f'<svg class="fl" viewBox="0 0 200 30"><g fill="none" stroke="{G}" stroke-width="1.1" stroke-linecap="round"><path d="M100 6c-10 0-14 8-24 8s-16-8-28-8-18 6-18 10 4 7 8 7 6-3 5-6"/><path d="M100 6c10 0 14 8 24 8s16-8 28-8 18 6 18 10-4 7-8 7-6-3-5-6"/><path d="M100 24c-8 0-12-6-22-6M100 24c8 0 12-6 22-6"/><path d="M100 2l5 6-5 6-5-6z" fill="{G}"/><circle cx="100" cy="24" r="1.8" fill="{G}"/><circle cx="14" cy="15" r="1.4" fill="{G}"/><circle cx="186" cy="15" r="1.4" fill="{G}"/><path d="M2 15h8M190 15h8"/></g></svg>'
GRA='והיה מחבב הגר״א ז״ל… ספר חובת הלבבות'
MAG='וגם כן תקרא קריאה אחת מספר חובת הלבבות,<br>להכניע היצר הרע ולהשפילו מתוקפו.'
div=f'<svg class="dv" viewBox="0 0 240 20"><g fill="none" stroke="{G}" stroke-width="1.2"><path d="M4 10H96M144 10H236"/><path d="M120 2l8 8-8 8-8-8z" fill="{G}"/><path d="M104 10l5-5 5 5-5 5zM126 10l5-5 5 5-5 5z"/><circle cx="4" cy="10" r="1.8" fill="{G}"/><circle cx="236" cy="10" r="1.8" fill="{G}"/></g></svg>'
cover=f'''<section class="cover"><div class="fr1"><div class="fr2">
{CORN}
<div class="bsd">בס״ד</div>
<div class="sefer">ספר</div>
<div class="t2">חובות הלבבות</div>
<div class="t1">בבהירות</div>
{div}
<div class="part">שער חיוב חובות הלבבות</div>
<div class="by">והוא הקדמת רבנו בחיי ב״ר יוסף הדיין זצ״ל לספרו</div>
<div class="desc">בתרגום חדש מן המקור הערבי<br>בלשון ברורה וקלה · מסודר לפי העניין</div>
<div class="gra"><div class="hk">הסכמת הקדוש ברוך הוא לספר הקדוש חובות הלבבות</div>״{MAG}״<div class="qs">(דברי המלאך המגיד למרן הבית יוסף, ספר מגיד מישרים)</div></div>
<div class="quote">{'<br>'.join(html.escape(x) for x in cov)}<div class="qs">(רבנו בחיי, בהקדמתו)</div></div>
{FL}
</div></div></section>'''
css=FCF+fonts+f'''
@page{{size:148mm 210mm;margin:17mm 15mm 18mm 15mm;@footnote{{border-top:.6pt solid #16357f;padding-top:1.5mm;margin-top:3mm}}@bottom-center{{content:counter(page);font:10pt "FR"}}@top-center{{content:"חובות הלבבות בבהירות · שער חיוב חובות הלבבות";font:9pt "FR";color:#777;border-bottom:.4pt solid #bbb;padding-bottom:1.5mm;margin-bottom:3mm}}}}
@page cover{{margin:0;@bottom-center{{content:none}}@top-center{{content:none;border:0}}}}
@page plain{{@top-center{{content:none;border:0}}}}
html{{direction:rtl}}body{{margin:0;font-family:"FR",serif;font-size:12.2pt;line-height:1.5;color:#111}}
.cover{{page:cover;width:148mm;height:210mm;background:#fff;color:#16357f;position:relative;page-break-after:always;text-align:center;overflow:hidden}}
.fr1{{position:absolute;top:7mm;bottom:7mm;left:7mm;right:7mm;border:1.4pt solid {G}}}
.fr2{{position:absolute;top:1.6mm;bottom:1.6mm;left:1.6mm;right:1.6mm;border:.5pt solid {G};outline:.9pt dotted {G};outline-offset:-2.6mm}}
.fl{{position:absolute;bottom:9mm;left:39mm;width:52mm;height:8mm}}
.cn{{position:absolute;width:24mm;height:24mm}}
.bsd{{position:absolute;top:7mm;right:0;left:0;font-size:9pt;color:{G}}}
.sefer{{margin-top:15mm;font-size:15pt;letter-spacing:2pt;color:{G}}}
.t1{{font-weight:900;font-size:30pt;line-height:1.15;color:{G}}}
.part{{font-weight:900;font-size:19pt;color:{G};margin-bottom:1.5mm}}
.t2{{font-weight:900;font-size:38pt;line-height:1.15;color:#16357f;margin-top:1mm}}
.dv{{width:70mm;height:6mm;margin:4mm auto 3mm;display:block}}
.by{{font-size:11.5pt;font-weight:500;line-height:1.45}}
.desc{{font-size:10.5pt;margin-top:2.5mm;color:#444;line-height:1.5}}
.quote{{margin:4mm 5mm 0;border-top:.6pt solid {G};border-bottom:.6pt solid {G};padding:4mm 2mm 3mm;font-size:9.5pt;line-height:1.5;color:#16357f}}
.qs{{font-size:9pt;color:{G};margin-top:1.5mm}}
.gra{{margin:4mm 8mm 0;font-size:11.5pt;font-weight:700;color:#16357f;line-height:1.5}}.hk{{font-size:10.5pt;color:{G};letter-spacing:.3pt;margin-bottom:1mm}}.gra .qs{{font-weight:400;color:{G}}}
.back{{page:cover;width:148mm;height:210mm;background:#fff;color:#16357f;position:relative;page-break-before:always;text-align:center;overflow:hidden}}
.bq{{margin:70mm 10mm 0;font-size:18pt;font-weight:700;line-height:1.7;color:#16357f}}.bh{{font-size:11.5pt;color:{G};margin:0 14mm 5mm;line-height:1.6}}.bs{{font-size:10.5pt;color:{G};margin-top:5mm}}
.yr{{position:absolute;bottom:9mm;left:0;right:0;font-size:11pt;color:{G};letter-spacing:1pt}}
.pd{{page:plain;page-break-after:always;padding-top:0;font-size:11.2pt;line-height:1.55}}.pdh{{text-align:center;font-weight:900;font-size:20pt;margin-bottom:4mm}}.pd p{{margin:0 0 3.5mm;text-align:justify}}.pd p:last-of-type{{margin-top:7mm;text-align:center;font-weight:500}}
.ttl{{page:plain;page-break-after:always;text-align:center;padding-top:45mm}}
.ttl .a{{font-size:30pt;font-weight:900}}.ttl .b{{font-size:14pt;margin-top:8mm;line-height:1.6}}.ttl .c{{font-size:10.5pt;color:#555;margin-top:60mm;line-height:1.6}}
h2{{font-size:19pt;text-align:center;margin:0 0 6mm;font-weight:900;border-bottom:1pt solid #999;padding-bottom:2mm;page-break-before:always}}
.ln{{position:relative;margin:0;page-break-inside:avoid}}.ln.gap{{margin-top:3.05mm}}
.pg{{display:none;position:absolute;right:-10.5mm;top:1mm;font:6.5pt "DL";color:#888;border:.3pt solid #bbb;border-radius:1mm;padding:0 1mm}}
.ps{{font-family:"FC","NS","FR",serif;font-weight:700;font-size:.93em;word-spacing:.22em}}
small{{color:#666;font-size:.72em;white-space:nowrap}}
.hea{{margin:3.5mm 0 2mm;padding:2.5mm 4mm 1mm;border:.7pt solid #16357f;border-radius:2mm;background:#eef2fa;font-family:"DL",serif;font-size:10.6pt;line-height:1.5}}
.hea .nt{{font-weight:700;color:#16357f;margin-bottom:1mm}}.hea p{{margin:0 0 2mm;text-align:justify}}
.hea .big{{font-size:14pt;text-align:center;margin-bottom:2mm}}
.intro{{page:plain;background:none}}
.pde{{margin-top:5mm;border-top:.6pt solid #16357f;padding-top:2.5mm;text-align:center;font-size:10.5pt}}.pde span{{font-family:"DejaVu Sans",sans-serif;font-size:9.5pt;color:#16357f;direction:ltr;unicode-bidi:embed}}
.em{{page:plain;page-break-before:always;text-align:center;padding-top:62mm}}.emb{{display:inline-block;border:1pt solid #16357f;outline:.5pt solid #16357f;outline-offset:1.2mm;padding:8mm 12mm}}.e1{{font-size:15pt;font-weight:700;line-height:1.6}}.e2{{font-size:15pt;margin-top:4mm;direction:ltr;font-family:"DejaVu Sans",sans-serif;color:#16357f}}
.fn{{float:footnote;font-family:"DL",serif;font-size:9.6pt;line-height:1.42;font-weight:400;text-align:justify;margin-bottom:1.2mm}}
.fn .fp{{display:block;margin:.8mm 0 0}}
.fn .fp:first-child{{display:inline}}
.fn .ps{{font-size:.95em}}
.fn::footnote-call{{content:counter(footnote,hebrew);font-family:"FR";font-size:.62em;vertical-align:super;line-height:0;color:#16357f;font-weight:700;margin-right:.6mm}}
.fn::footnote-marker{{content:counter(footnote,hebrew) ". ";font-weight:700;color:#16357f}}

.note{{border-top:.6pt solid #999;margin-top:8mm;padding-top:2mm;font-size:9pt;color:#555}}
'''
doc=f'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>חובות הלבבות בבהירות – שער חיוב חובות הלבבות</title><style>{css}</style></head><body>
{cover}
{PD}
{INTRO}
<h2>הקדמה</h2>
{chr(10).join(body)}
<div class="note">מתורגם ממהדורת א״ש יהודה של המקור הערבי (ליידן תרע״ב), עמ׳ 3–34. חלוקת השורות לפי העניין אינה במקור.</div>
<section class="em"><div class="emb"><div class="e1">להערות ולתיקונים<br>ולקבלת הקונטרסים</div><div class="e2">bebehirus@gmail.com</div></div></section>
<section class="back"><div class="fr1"><div class="fr2">{CORN}
<div class="bq">״{GRA}״<div class="bs">(תוספת מעשה רב)</div></div>
{div}
{FL}</div></div></section>
</body></html>'''
def _wrap_ps(doc):
    M=re.compile(r'[\u0591-\u05c7]')
    def fix_text(t):
        toks=re.split(r'( +)',t); out=[]; run=[]
        def flush():
            if run:
                s=''.join(run); tail=''
                while s.endswith(' '): s=s[:-1]; tail+=' '
                out.append('<span class="ps">'+s+'</span>'+tail); run.clear()
        for k,tk in enumerate(toks):
            core=tk.strip('"().,:;')
            if M.search(tk) and tk==core: run.append(tk)
            elif M.search(tk):
                # punctuation stuck to a pointed word: keep it outside the span
                m=re.match(r'^(["(]*)(.*?)([").,:;]*)$',tk); flush(); out.append(m.group(1)+'<span class="ps">'+m.group(2)+'</span>'+m.group(3))
            elif run and (tk.strip()=='' or core in ('ה׳','׀','…','...')): run.append(tk)
            else: flush(); out.append(tk)
        flush(); return ''.join(out)
    parts=re.split(r'(<(?:b|span) class="ps">.*?</(?:b|span)>|<style>.*?</style>|<[^>]+>)',doc,flags=re.S)
    return ''.join(x if (x.startswith('<') or not M.search(x)) else fix_text(x) for x in parts)
doc=_wrap_ps(doc)
open('print.html','w',encoding='utf8').write(doc)
from weasyprint import HTML
d=HTML(string=doc,base_url='.').render()
d.write_pdf('חובות הלבבות בבהירות - שער חיוב חובות הלבבות.pdf'); print('pages',len(d.pages))
co=d.copy([d.pages[0],d.pages[-1]]); co.write_pdf('חובות הלבבות בבהירות - כריכה.pdf')
