# פתיחת הכרך: כריכה, גב הכריכה (הערות ותיקונים), דף "שויתי", עמוד ריק, מפתח
RULE='<div class="crule"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 8" width="60mm" height="4mm"><g stroke="#000" stroke-width="0.7" fill="none"><line x1="0" y1="4" x2="50" y2="4"/><line x1="70" y1="4" x2="120" y2="4"/><path d="M60 0.8 L64 4 L60 7.2 L56 4 Z"/></g><path d="M60 2.6 L61.8 4 L60 5.4 L58.2 4 Z"/></svg></div>'
CSS='''
@page hkd{@top-right{content:"הקדמת רבינו חיים ויטאל";font-family:K;font-size:10pt;vertical-align:bottom;padding-bottom:2.5mm;white-space:nowrap}}
.hkd{page:hkd} .chs{font-size:13pt}
.ozr>.crule{margin:0 0 5mm}

@page plain{margin:9mm 12mm 9mm 12mm;@top-center{content:none}@top-right{content:none}@bottom-center{content:none}}
@page mafp{margin:11mm 13mm 11mm 13mm;@top-center{content:none}@top-right{content:none}@bottom-center{content:none}}
.front{page:plain;break-after:page} .cover,.back,.blank{page:plain;break-after:page} .maf,.maf2{page:mafp}
.cv{border:1.6pt solid #000;padding:1.2mm;height:188mm;box-sizing:border-box} .cv2{border:0.5pt solid #000;height:100%;box-sizing:border-box;text-align:center;padding:6mm 8mm}
.c0{font-size:10pt;text-align:right} .c1{font-size:46pt;font-weight:bold;margin-top:11mm;line-height:1.2} .c2{font-size:13pt;margin-top:4mm;line-height:1.5} .crule{text-align:center;margin:8mm 0;line-height:1}
.ch{font-size:16pt;line-height:1.4;margin-bottom:3mm} .c3{font-size:24pt;line-height:1.42} .c4{font-size:14pt;line-height:1.6}
.bk{padding-top:62mm;text-align:center} .bk h3{font-size:19pt;font-weight:bold;margin:0 0 4mm} .bk p{text-indent:0;text-align:center;font-size:13pt;line-height:1.7;margin:0} .ml{direction:ltr;font-size:14pt;margin-top:3mm}
.maf{break-after:page} .mh{text-align:center;font-size:20pt;margin:0;line-height:1.2} .ms{text-align:center;font-size:10pt;margin:0 0 1.5mm}
.mg{font-weight:bold;font-size:12.5pt;border-bottom:0.5pt solid #000;margin:1.5mm 0 0.4mm;padding-bottom:0.2mm;line-height:1.2}
.mt{width:100%;border-collapse:collapse;font-size:11.5pt;line-height:1.22} .mt td{padding:0.15mm 0;vertical-align:baseline}
.mn{width:9mm} .mp{text-align:left;width:24mm;font-size:10.5pt} .msub{font-size:10.5pt} tr.here td{font-weight:bold} .mnote{font-size:8.5pt;text-align:center;margin-top:1mm}
.maf2{break-after:page;text-align:right} .marr{text-align:center;font-size:8pt;line-height:1;margin:0.6mm 0}
.mgb{border:0.6pt solid #000;padding:1.2mm 2.2mm 0.6mm;break-inside:avoid} .mg2{font-weight:bold;font-size:12.5pt;text-align:center;margin:0 0 0.8mm;line-height:1.2}
.mr{display:flex;font-size:10.6pt;line-height:1.3;margin:0 0 1mm;text-align:justify} .mrn{flex:0 0 6.5mm;font-weight:bold} .mrt{flex:1}
.sec{margin-top:7mm} .shn{break-after:page}
'''
# במהדורה הפשוטה ההקדמות נדפסות בשני טורים
CSS2='''
/* רשת שורות קבועה: כל רווח הוא כפולה של שורה, כדי ששני הטורים ייגמרו באותו קו */
.hkd{columns:2;column-gap:7mm;column-fill:balance;font-size:11.8pt;line-height:16.8pt;orphans:1;widows:1}
.hkd .hd{column-span:all} .hkd .open{font-size:15pt;line-height:0}
.hkd p{text-indent:1em;margin:0;orphans:1;widows:1} .hkd p.first{text-indent:0}
.hkd .lh{margin:0;padding:8.4pt 0;line-height:16.8pt;font-size:13.5pt;break-after:avoid}
.hkd .li,.hkd .ln,.hkd .lt{margin-top:0;margin-bottom:0;line-height:16.8pt;orphans:1;widows:1}
@page hkd{margin:19mm 12mm 17mm 12mm}
.hkd:not(.od) p:last-of-type{word-spacing:-0.7pt;letter-spacing:-0.2pt}
.hkd.od .up{margin-top:15.6pt} .hkd.od p.up{margin-top:23.4pt}
.od,.hkd.od .li,.hkd.od .ln,.hkd.od .lt,.hkd.od .lh{line-height:15.6pt} .hkd.od .lh{padding:7.8pt 0}
'''
def front(shaarim,kind,FRONT,mafteach):
    bottom=RULE+'<div class="c4">מחולק לפי הענין</div>' if kind=='inyan' else ''
    return f'''<div class="cover"><div class="cv"><div class="cv2"><div class="c0">בס"ד</div>
<div class="c1">אוצרות חיים</div><div class="c2">לרבינו חיים ויטאל<br>מפי רבו רבינו יצחק לוריא<br>זכרונם לחיי העולם הבא</div>{RULE}
<div class="ch">הקדמת רבינו חיים ויטאל<br><span class="chs">לשמונה שערים</span></div><div class="c3">{"<br>".join(shaarim)}</div>{bottom}</div></div></div>
<div class="back"><div class="bk"><h3>הערות ותיקונים</h3><p>כל הערה ותיקון יתקבלו בברכה</p><p class="ml">bebehirus@gmail.com</p></div></div>
{FRONT}<div class="blank">&nbsp;</div>{mafteach.html()}'''

def even(h):
    # השוואת שני הטורים ב"עוד הקדמה": רווח לפני תחילת ענין
    for a,c in [('<div class="lh">סור מרע','up'),('<p class="">וצריך ליזהר','up'),('<p class="">השגת החכמה','up')]:
        assert h.count(a)==1,a; h=h.replace(a,a.replace('class="lh"','class="lh up"').replace('class=""','class="up"'))
    return h

# ---- כותרות ותוכן להקדמה (מהדורה פשוטה) ----
import os,json,re
def _gem(n):
    s='';
    if n in(15,16): return {15:'טו',16:'טז'}[n]
    for v,c in [(30,'ל'),(20,'כ'),(10,'י')]:
        while n>=v: s+=c; n-=v
    return s+('אבגדהוזחט'[n-1] if n else '')
def headings(paras):
    txt='\n\n'.join(paras); toc=[]; n=0; pos=0
    for l in open('hakdama/headings.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='=': toc.append(('part',l[1:])); continue
        a,_,h=l.partition('\t'); assert txt.count(a)==1,(a,txt.count(a))
        i=txt.index(a); assert i>=pos,('order',a); pos=i
        if h: n+=1; toc.append((n,h)); ins=f'\n\n@@T@@{n}@@{_gem(n)}. {h}\n\n'
        else: ins='\n\n'
        txt=txt[:i].rstrip()+ins+txt[i:]
    return [p.strip() for p in txt.split('\n\n') if p.strip()],toc
SP=json.load(open('hakdama/space.json')) if os.path.exists('hakdama/space.json') else {}
def sp(i): return f' id="hk{i}"'+(f' style="margin-top:{SP[str(i)]*16.8:.1f}pt"' if SP.get(str(i)) else '')
def tocpage(toc):
    o=['<div class="maf tk"><div class="mh">תוכן ההקדמה</div><table class="mt">']
    for a,h in toc:
        o.append(f'<tr><td colspan="3" class="tkp">{h}</td></tr>' if a=='part' else f'<tr><td class="mn">{_gem(a)}</td><td>{h}</td><td class="mp"><a href="#t{a}"></a></td></tr>')
    return ''.join(o)+'</table><div class="mnote">התוכן והכותרות נוספו לתועלת הלומד, ואינם מלשון המחבר.</div></div>'
CSS2+="""
.tk .mh{font-size:18pt} .tk .mt{font-size:11.3pt;line-height:1.12} .tk .mt td{padding:0.1mm 0} .tk .mt .tkp{font-weight:bold;font-size:11.8pt;border-bottom:0.5pt solid #000;padding-top:1.1mm} .tk .mp a{color:#000;text-decoration:none} .tk .mp a::after{content:target-counter(attr(href),page)}
.hkd .tt{padding:8.4pt 0;line-height:16.8pt;font-size:12.6pt;font-weight:bold;text-align:center;break-after:avoid;break-inside:avoid} .hkd .tt.t1{padding-top:0;padding-bottom:16.8pt}
"""

def headings_inyan(t):
    """אותן כותרות במהדורה המחולקת לפי הענין; כל כותרת חייבת ליפול בתחילת שורה"""
    toc=[]; n=0
    for l in open('hakdama/headings.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='=': toc.append(('part',l[1:])); continue
        a,_,h=l.partition('\t')
        if not h: continue
        m=re.findall(r'(?:^|(?<=\n))'+r'\s+'.join(map(re.escape,a.split())),t); assert len(m)==1,(a,len(m))
        i=t.index(m[0]); n+=1; toc.append((n,h))
        t=t[:i].rstrip('\n')+f'\n\n@@T@@{n}@@{_gem(n)}. {h}\n\n'+t[i:]
    return t,toc
CSSI="""
.tk .mh{font-size:18pt} .tk .mt{font-size:11.3pt;line-height:1.12} .tk .mt td{padding:0.1mm 0} .tk .mt .tkp{font-weight:bold;font-size:11.8pt;border-bottom:0.5pt solid #000;padding-top:1.1mm} .tk .mp a{color:#000;text-decoration:none} .tk .mp a::after{content:target-counter(attr(href),page)}
.tt{font-size:14.5pt;font-weight:bold;text-align:center;margin:3.4mm 0 1.2mm;break-after:avoid;break-inside:avoid}
"""
