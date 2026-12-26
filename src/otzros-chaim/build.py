# Builds the plain Otzros Chaim booklets (A5 pages; print as a booklet, 2 pages per side of A4).
# usage: python3 expand.py <shaar> for each shaar, then python3 build.py
import html, sys
from weasyprint import HTML
SH=[dict(k='hakdama',title='הקדמת רבינו חיים ויטאל',sub='לספר עץ חיים (הקדמתו על שער ההקדמות)',open='אמר'),
    dict(k='od-hakdama',title='עוד הקדמה לרבינו חיים ויטאל',sub='תנאי הלימוד בחכמה זו: סור מרע ועשה טוב',open='אני'),
    dict(k='haigulim',title='שער העיגולים',sub='דרוש אדם קדמון',open='הקדמה'),
    dict(k='tanta',title='שער טנת"א',sub='פרק א',open='ונבאר'),
    dict(k='akudim',title='שער העקודים',sub='פרק א',open='ואחר')]
OUT='otzros-chaim.pdf'
MARKS={'haigulim':[('באמצע האור שלו','א'),('החלל הוא עגול','ב'),('עשר ספירות דאריך','ג')],
 'akudim':[('באו הטעמים התחתונים','א'),('רק בחינת כלי אחד בלבד','ב'),('אשר הוא נקרא בשם יעקב','ג'),('כי פה בגימטריא ס"ג ועשרים ושתים אותיות','ד'),('יצאו עשרה אורות פנימים ועשרה מקיפים','ה'),
 ('ויצא דרך הפה בסוד אור מקיף','ו'),('ונעשה בחינת חיצוניות הכלי','ז'),('והוא כי הנה אור המקיף','ח'),('להדבק עם האור הפנימי','ט'),('והנה כבר ביארנו שלשה בחינות הטעמים','י'),('ומזה תעמיק ותראה','יא'),
 ('לקשר דרוש זה','יב'),('מחסד ועד הוד','יג'),('אך מן הפה של אדם קדמון ולמטה','יד'),('ושני מקיפים העליונים','טו'),('ולאימא חמשה אורות פנימיים לבד','טז'),('לצורך הזווג','יז'),
 ('ואמנם נשאר בה רשימו בלבד','ד-א'),('היו מניחים רשימו למטה','ה-א'),('ואז אותו האור דיסוד','ה-ב'),('אבל לא עשה בחינת כלי','ה-ג'),('אל עשר ספירות דנקודים','ה-ד')],
 'tanta':[('כלול מכולם','ב'),('מכנגד התפשטות דרך שער הזקן','ג'),("נקראים אות ה' לבד",'ד'),('יכולים לקבלו כלל','ה')]}
import os as _os
PART=_os.environ.get('PART','1')
if PART=='2':
    SH=[dict(k='nekudim',title='שער הנקודים',sub='',open='ונבאר'),
        dict(k='brudim',title='שער הברודים',sub='',open='והנה'),
        dict(k='atik',title='שער עתיק',sub='',open='')]; SH=[c for c in SH if _os.path.exists(c['k']+'/inyan.txt') and c['k'] in _os.environ.get('ONLY',c['k'])]
    OUT=OUT.replace('.pdf','-2.pdf')
if PART=='K':  # הכרך הראשון: ההקדמות ושלושת השערים הראשונים
    _sh=[c for c in SH if c['k'] not in('hakdama','od-hakdama')]
    SH=[dict(k='hakdama',title='הקדמת רבינו חיים ויטאל',sub='לשמונה שערים',open='אמר'),
        dict(k='od-hakdama',title='עוד הקדמה לרבינו חיים ויטאל',sub='תנאי הלימוד בחכמה זו: סור מרע ועשה טוב',open='אני')]+_sh
    OUT='kerech-plain.pdf'
if PART=='4':
    SH=[dict(k='rapach',title='שער רפ"ח ניצוצין',sub='',open=''),
        dict(k='anach',title='שער אורות ניצוצות וכלים',sub='',open=''),
        dict(k='leida',title='שער לידת המוחין',sub='',open='')]
    OUT=OUT.replace('.pdf','-4.pdf')
if PART=='5':
    SH=[dict(k='muchin',title='שער המוחין',sub='',open=''),
        dict(k='tzelem',title='שער מוחין דצלם',sub='',open=''),
        dict(k='iburim',title='שער העיבורים',sub='',open='')]
    OUT=OUT.replace('.pdf','-5.pdf')
if PART=='6':
    SH=[dict(k='melachim',title='שער המלכים',sub='',open=''),
        dict(k='partzufim',title='שער פרצופי זו"ן',sub='זעיר אנפין ונוקביה',open=''),
        dict(k='nukva',title='שער תיקון הנוקבא',sub='',open='')]
    OUT=OUT.replace('.pdf','-6.pdf')
if PART=='7':
    SH=[dict(k='yaakov',title='שער יעקב ולאה',sub='',open=''),
        dict(k='rachel',title='שער רחל ולאה',sub='',open='')]
    OUT=OUT.replace('.pdf','-7.pdf')
if PART=='8':
    SH=[dict(k='hearot',title='שער הארות זו"ן',sub='זעיר אנפין ונוקביה',open=''),
        dict(k='onaah',title='שער האונאה',sub='',open='')]
    OUT=OUT.replace('.pdf','-8.pdf')
if PART=='3':
    SH=[dict(k='arich',title='שער אריך אנפין',sub='',open=''),
        dict(k='aba',title='שער אבא ואמא',sub='',open=''),
        dict(k='zeir',title='שער זעיר אנפין',sub='',open='')]
    SH=[c for c in SH if _os.path.exists(c['k']+'/inyan.txt')]
    OUT=OUT.replace('.pdf','-3.pdf')
for _c in SH:
    _f=f"{_c['k']}/marks.txt"
    if _os.path.exists(_f):
        MARKS[_c['k']]=[tuple(reversed(l.rstrip('\n').split('\t'))) for l in open(_f,encoding='utf8') if '\t' in l]
FIG2='<div class="fig"><div style="display:inline-block;font-size:10.5pt;line-height:1.35"><div style="border:0.8pt solid #000;border-radius:3mm;padding:1mm 4mm">כתר<br>חכמה &nbsp;&nbsp; בינה</div><div>חסד<br>גבורה<br>תפארת<br>נצח<br>הוד<br>יסוד<br>מלכות</div></div></div>'
NPL=int(_os.environ.get('NPL','7' if PART=='4' else '9'))
NPL0=NPL
circles=''.join(f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#000" stroke-width="0.6"/>' for r in range(14,96,9))
import math as _m
def _ring(r,w=14):
    y=_m.sqrt(r*r-w*w); return f'<path d="M{100+w} {100-y:.2f} A{r} {r} 0 1 1 {100-w} {100-y:.2f}" fill="none" stroke="#000" stroke-width="0.7"/>'
_cap=lambda x,y,t: f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle" font-family="K" font-size="8.6">{t[::-1]}</text>'
# הציור כמו בדפוס: העיגולים פתוחים למעלה, והיושר נמשך בתוכם עם כיתוביו
fig='<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="68mm" height="68mm">'+''.join(_ring(r) for r in range(24,97,8))+_cap(97,30,"ג' ראשונות")+_cap(107,30,'יושר אדם קדמון')+_cap(97,91,"ז' תחתוניות")+_cap(107,91,'אורך אדם קדמון')+'</svg></div>'
def esc(s):
    h=html.escape(s,quote=False)
    h=h.replace('@@S@@','<span class="sm">').replace('@@/S@@','</span>')
    for x in ['(ספר אחר: נאצל)','(פירוש: ולא עד בכלל)']: h=h.replace(x,f'<span class="sm">{x}</span>')
    return h
import mafteach,kerech
import os,re
def _chunks(txt,maxw=38):
    ss=[s for s in re.split(r'(?<=[.:])\s+',txt.strip()) if s]; ss2=[]
    for s in ss:
        if len(s.split())>maxw+8:
            for t in re.split(r'(?<=,)\s+',s):
                w=t.split()
                while len(w)>maxw+8: ss2.append(' '.join(w[:maxw])); w=w[maxw:]
                ss2.append(' '.join(w))
        else: ss2.append(s)
    out=[]; cur=''
    for s in ss2:
        if cur and len((cur+' '+s).split())>maxw: out.append(cur); cur=s
        else: cur=(cur+' '+s).strip()
    if cur: out.append(cur)
    return out
def eifa_notes(k):
    d={}; cur=None
    f=f'eifa/{k}.txt'
    if not os.path.exists(f): return d
    for p in [x.strip() for x in open(f,encoding='utf8').read().split('\n\n') if x.strip()]:
        if p.startswith('@@L@@'):
            cur,x=p[5:].split('@@',1); lem,rest=(x.split('.',1)+[''])[:2]
            if len(lem.split())>16 or not rest.strip(): lem,rest='',x
            ch=_chunks(rest); d[cur]=[f'<span class="fn"><b>{cur.split("-")[-1]}) {esc(lem)+"." if lem else ""}</b> {esc(ch[0])}</span>']+[f'<span class="fn">{esc(c)}</span>' for c in ch[1:]]
        else:
            ch=_chunks(p); d[cur]+= [f'<span class="fn fc">{esc(ch[0])}</span>']+[f'<span class="fn">{esc(c)}</span>' for c in ch[1:]]
    return d
def eifa_block(notes,letters):
    if not letters: return ''
    return ''
FRONT=open('front.html',encoding='utf8').read()
import re
SHEM2='<div class="shem2">'+re.search(r'<div class="shem">(.*?)</div>\n',FRONT,re.S).group(1)+'</div>'
HEADK='''<h1>אוצרות חיים</h1><div class="sub">לרבינו חיים ויטאל, מפי רבו רבינו יצחק לוריא, זכרונם לחיי העולם הבא</div>'''+kerech.RULE
out=[]
for n,c in enumerate(SH):
    t=open(f"{c['k']}/open.txt",encoding='utf8').read()
    paras=[p.strip() for p in t.split('\n\n') if p.strip()]
    if PART=='K' and n==0: paras,TOC=kerech.headings(paras); out.insert(0,kerech.tocpage(TOC))
    NPL=int(_os.environ.get('NPL_'+c['k'],NPL0))
    EN={} if PART=='K' else eifa_notes(c['k']); DONE=set(); Q=[]  # כרך א נדפס בלי איפה שלימה
    if PART=='K' and n in(0,2): out.append('<div class="hkd">' if n==0 else '</div><div class="ozr">'+HEADK)
    if PART=='K' and n==1: out.append('</div><div class="hkd od">')
    if PART in('K','5','6','7','8'): paras=kerech.Quotes(c['k']).paras(paras)
    out.append(f'<div class="hd"><h2>{c["title"]}</h2>{'<div class="sub2">'+c["sub"]+'</div>' if c["sub"] else ''}</div>')
    for i,p in enumerate(paras):
        if p=='@@FIG@@': out.append(FIG2 if c['k']=='nekudim' else kerech.YAAKOV if c['k']=='yaakov' else kerech.LAMED if c['k']=='tzelem' else fig); continue
        if p.startswith('@@C@@'):
            out.append('<div class="cen">'+'<br>'.join(esc(l.replace('@@C@@','')) for l in p.split('\n')).replace('בחינת טעמים','בחינת טעמים<sup class="en">א</sup>'+''.join(EN.get('א',[])) if c['k']=='tanta' and EN else 'בחינת טעמים')+'</div>'); out.append(eifa_block(EN,['א'] if c['k']=='tanta' and 'בחינת טעמים' in p else [])); continue
        if p.startswith('@@T@@'):
            a,x=p[5:].split('@@',1); out.append(f'<div class="tt"{kerech.sp(i)}><span id="t{a}">{esc(x)}</span></div>'); continue
        if p.startswith('@@H@@'): out.append('<div class="lh">'+esc(p[5:])+'</div>'); continue
        if p.startswith('@@L@@'):
            a,x=p[5:].split('@@',1); out.append(f'<div class="li"><span class="ln">{a}</span><span class="lt">{esc(x)}</span></div>'); continue
        h=esc(p)
        hit=[]
        for k,v in (MARKS.get(c['k'],[]) if EN else []):
            if v in DONE: continue
            h1=kerech.put_mark(h,k,f'<sup class="en">{v.split("-")[-1]}</sup>')
            if h1: DONE.add(v); h=h1; Q.extend(EN.get(v,[]))
        if i<=(1 if PART=='K' and n==0 else 0) and c['open'] and h.startswith(c['open']): h=f'<span class="open">{c["open"]}</span>'+h[len(c['open']):]
        h+=''.join(Q[:NPL]); del Q[:NPL]
        out.append(f'<p class="{"first" if i==0 or paras[i-1].startswith("@@T@@") else ""}"{kerech.sp(i) if PART=='K' and n==0 else ''}>{h}</p>')
        out.append(eifa_block(EN,hit))
    _miss=[k for k in EN if k not in DONE and any(v==k for _,v in (MARKS.get(c['k'],[]) if EN else []))]+[k for k in EN if MARKS.get(c['k']) and not any(v==k for _,v in MARKS[c['k']])]
    _miss=[x for x in _miss if (c['k'],x)!=('tanta','א')]
    if _miss: print('!!! notes not placed:',c['k'],_miss)
    if Q:  # what is left of the notes when the text of the shaar ends: ordinary full pages, under the same title
        out.append('<div class="eifrest"><div class="eiflab"><img src="eifa-label.png"></div>'+''.join(x.replace('class="fn fc"','class="fb fc"').replace('class="fn"','class="fb"') for x in Q)+'</div>')
    if n<len(SH)-1: out.append('<div class="shn"></div>' if PART=='K' else '<div class="gap"></div>')
head='<h1>אוצרות חיים</h1><div class="sub">לרבינו חיים ויטאל, מפי רבו רבינו יצחק לוריא, זכרונם לחיי העולם הבא</div><div class="rule"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 2" width="30mm" height="0.6mm"><line x1="0" y1="1" x2="100" y2="1" stroke="#000" stroke-width="1"/></svg></div>'
ENDRULE='''<div class="rule" style="margin-top:7mm"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 2" width="30mm" height="0.6mm"><line x1="0" y1="1" x2="100" y2="1" stroke="#000" stroke-width="1"/></svg></div>'''
if PART=='K': head=''; out.append('</div>'); out=[kerech.even(''.join(out))]
KF=kerech.front([c['title'] for c in SH if 'hakdama' not in c['k']],'plain',FRONT,mafteach) if PART=='K' else ''
out=[kerech.quo(x) for x in out]
NOTE5='<div style="font-size:9pt;text-align:center;margin-top:5mm">מראי המקומות שבסוגריים קטנים נוספו לתועלת הלומד, ואינם מלשון המחבר.</div>'
doc=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:ST;src:url(fonts/Stam.ttf)}}
@font-face{{font-family:K;src:url(fonts/KeterYG-Medium.ttf)}}
@font-face{{font-family:K;font-weight:bold;src:url(fonts/KeterYG-Heavy.ttf)}}
@page{{size:A5;margin:19mm 15mm 17mm 15mm;@footnote{{background:url(eifa-label.png) no-repeat top center;background-size:100% auto;padding-top:7mm;margin-top:3mm;max-height:150mm}}@bottom-center{{content:counter(page);font-family:K;font-size:10pt}}
 @top-center{{content:element(shem);vertical-align:middle}}
 @top-right{{content:"אוצרות חיים";font-family:K;font-size:10pt;vertical-align:bottom;padding-bottom:2.5mm}}}}
@page:first{{margin:9mm 12mm 9mm 12mm;@top-center{{content:none}}@top-right{{content:none}}@bottom-center{{content:none}}}}
body{{font-family:K;font-size:13pt;line-height:1.47;text-align:justify;direction:rtl}}
h1{{font-size:30pt;text-align:center;margin:2mm 0 1mm;font-weight:normal}}
.sub{{text-align:center;font-size:10.5pt;margin:0 0 5mm}}
.rule{{text-align:center;margin:0 0 5mm;line-height:1}}
h2{{font-size:21pt;text-align:center;margin:0;font-weight:normal}}
.sub2{{text-align:center;font-size:14pt;margin:1mm 0 7mm}}
p{{margin:0 0 2.2mm;text-indent:1.2em;orphans:2;widows:2}}
p.first{{text-indent:0}}
.open{{font-size:17pt}}
.sm{{font-size:10.5pt}}
.cen{{break-inside:avoid;text-align:center;margin:1.5mm 0 3mm;line-height:1.45}}
.front{{break-after:page;text-align:justify}}
@page plain{{margin:11mm 13mm 11mm 13mm;@top-center{{content:none}}@top-right{{content:none}}@bottom-center{{content:none}}}} .maf,.maf2{{page:plain}}
.shem{{text-align:center;direction:rtl;margin:0 0 2.5mm}}
.shem2{{position:running(shem);text-align:center;direction:rtl}}
.ot{{display:inline-block;text-align:center;margin:0 -0.45mm}}
.ot .l{{display:block;font-family:ST;font-size:40pt;line-height:1.05}}
.nk{{display:block;width:5.5mm;height:4mm;margin:0 auto}}
.st{{text-align:center;margin:0 0 1mm;font-weight:bold}}
.s1{{font-size:12pt}} .s2{{font-size:13.5pt}} .s3{{font-size:15pt}}
.fr{{border:0.5pt solid #000;padding:1.6mm 2.6mm 1.2mm;margin-top:1.6mm}}
.f2{{border-width:1.1pt}} .f3{{border-width:1.8pt}}
.fr .src:last-child{{margin-bottom:0}}
b{{font-weight:bold}}
.lh{{text-align:center;font-weight:bold;font-size:15pt;margin:4mm 0 2mm;break-after:avoid}}
.li{{display:flex;margin:0 0 1.8mm}} .ln{{flex:0 0 7mm;font-weight:bold}} .lt{{flex:1}}
p.q{{font-size:10.3pt;line-height:1.33;text-indent:0;margin:0 0 0.4mm}}
.src{{font-size:8.8pt;text-align:left;margin:0 0 1.8mm}}
.shem2 .ot .l{{font-size:18pt;line-height:1.05}} .shem2 .nk{{width:2.5mm;height:1.8mm}} .shem2 .ot{{margin:0 -0.25mm}}
.maf{{break-after:page}} .mh{{text-align:center;font-size:20pt;margin:0;line-height:1.2}} .ms{{text-align:center;font-size:10pt;margin:0 0 1.5mm}}
.mg{{font-weight:bold;font-size:12.5pt;border-bottom:0.5pt solid #000;margin:1.5mm 0 0.4mm;padding-bottom:0.2mm;line-height:1.2}}
.mt{{width:100%;border-collapse:collapse;font-size:11.5pt;line-height:1.22}} .mt td{{padding:0.15mm 0;vertical-align:baseline}}
.mn{{width:9mm}} .mp{{text-align:left;width:24mm;font-size:10.5pt}} .msub{{font-size:10.5pt}} tr.here td{{font-weight:bold}} .mnote{{font-size:8.5pt;text-align:center;margin-top:1mm}}
.eifa{{font-size:10.5pt;line-height:1.38;margin:1mm 5mm 4mm 0;padding:1.2mm 3mm 0.5mm 0;border-right:1.2pt solid #000;border-top:0.5pt solid #000}}
.eh{{font-size:9.5pt;font-weight:bold;margin:0 0 0.8mm;break-after:avoid}} p.ep{{text-indent:0;margin:0 0 2mm}} p.ec{{text-indent:1.2em}}
sup.en{{font-size:7.5pt;vertical-align:super;line-height:0;margin-right:0.3mm}}
.fn{{float:footnote;display:block;font-size:10pt;line-height:1.36;text-align:justify;text-indent:0;margin:0 0 0.5mm;font-weight:normal}} .fn.fc{{text-indent:1em}}
.fb{{display:block;font-size:10pt;line-height:1.36;text-align:justify;text-indent:0;margin:0 0 0.5mm}} .fb.fc{{text-indent:1em}} .eifrest{{break-before:page}} .eiflab{{line-height:0;margin:0 0 2mm}} .eiflab img{{width:100%}}
.fn::footnote-call{{content:none}} .fn::footnote-marker{{content:none}}
.hd{{break-after:avoid;break-inside:avoid}}
.gap{{height:7mm}}
.maf2{{break-after:page;text-align:right}} .marr{{text-align:center;font-size:8pt;line-height:1;margin:0.6mm 0}}
.mgb{{border:0.6pt solid #000;padding:1.2mm 2.2mm 0.6mm;break-inside:avoid}} .mg2{{font-weight:bold;font-size:12.5pt;text-align:center;margin:0 0 0.8mm;line-height:1.2}}
.mr{{display:flex;font-size:10.6pt;line-height:1.3;margin:0 0 1mm;text-align:justify}} .mrn{{flex:0 0 6.5mm;font-weight:bold}} .mrt{{flex:1}}
.fig{{text-align:center;margin:3mm 0}}
{kerech.CSS+kerech.CSS2 if PART=='K' else kerech._Q if PART in('5','6','7','8') else ''}{kerech.SIYCSS if PART=='8' else ''}</style></head><body>
{SHEM2}{(FRONT+mafteach.html()+mafteach.html2()) if PART=='1' else KF if PART=='K' else ''}{head}
{''.join(out)}
{NOTE5 if PART in('5','6','7','8') else ''}{kerech.siyum() if PART=='8' else ''}
{ENDRULE if PART in('1','K') else ''}
</body></html>'''
d=HTML(string=doc,base_url='.').render(); d.write_pdf(OUT)
if PART=='K':
    import json; json.dump([[k,pn,v[0],v[1]] for pn,p in enumerate(d.pages) for k,v in p.anchors.items() if k.startswith('hk')],open('/tmp/anch.json','w'))
#; print(OUT,'pages',len(d.pages))
