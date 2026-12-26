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
.c0{font-size:10pt;text-align:right} .c1{font-size:46pt;font-weight:bold;margin-top:6mm;line-height:1.2} .c1b{font-size:25pt;line-height:1.2;margin-top:1mm} .c2{font-size:13pt;margin-top:4mm;line-height:1.5} .crule{text-align:center;margin:8mm 0;line-height:1}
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
.hkd .li{display:block;padding-right:6.5mm;position:relative} .hkd .ln{position:absolute;right:0;top:0} .hkd .lt{display:inline}
.od,.hkd.od .li,.hkd.od .ln,.hkd.od .lt,.hkd.od .lh{line-height:15.6pt} .hkd.od .lh{padding:7.8pt 0}
'''
def front(shaarim,kind,FRONT,mafteach):
    bottom=RULE+'<div class="c4">מחולק לפי הענין</div>' if kind=='inyan' else ''
    bb='<div class="c1b">בבהירות</div>' if kind=='inyan' else ''   # "בבהירות" רק במחולק לפי הענין
    return f'''<div class="cover"><div class="cv"><div class="cv2"><div class="c0">בס"ד</div>
<div class="c1">אוצרות חיים</div>{bb}<div class="c2">לרבינו חיים ויטאל<br>מפי רבו רבינו יצחק לוריא<br>זכרונם לחיי העולם הבא</div>{RULE}
<div class="ch">הקדמת רבינו חיים ויטאל<br><span class="chs">לשמונה שערים</span></div><div class="c3">{"<br>".join(shaarim)}</div>{bottom}</div></div></div>
<div class="back"><div class="bk"><h3>הערות ותיקונים</h3><p>כל הערה ותיקון יתקבלו בברכה</p><p class="ml">bebehirus@gmail.com</p></div></div>
{FRONT}<div class="blank">&nbsp;</div>{mafteach.html()}'''

def even(h):
    # השוואת שני הטורים ב"עוד הקדמה": רווח לפני תחילת ענין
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
    return ''.join(o)+'</table><div class="mnote">התוכן, הכותרות ומראי המקומות שבסוגריים קטנים נוספו לתועלת הלומד, ואינם מלשון המחבר.</div></div>'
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

# ---- ציטוטים כהים: הסימון נשמר לפי מספר המילה (q.txt / q-1..3.txt), והוא זהה בשני הכרכים ----
_sig=lambda t: re.sub(r'@@T@@\d+@@[^\n]*','',t)
def _refs():
    R={}; f=None
    L=open('refs.txt',encoding='utf8').read().split('\n')
    for l in L:
        if not l or l[0]=='#': continue
        if l[0]=='=': f=l[1:]; continue
        p,r=l.split('\t'); n,_,j=p.partition('.'); R[(f,int(n),int(j or 0))]=r
    return R
class Quotes:
    def __init__(s,k):
        fs=[f'hakdama/q-{i}.txt' for i in (1,2,3)] if k=='hakdama' else [k+'/q.txt']
        s.w=[]; s.i=0; R=_refs(); used=set()
        for f in fs:
            for n,l in enumerate(open(f,encoding='utf8').read().split('\n'),1):
                on=False; tot=l.count('⟫'); j=0
                for x in l.split():
                    if '⟪' in x: on=True
                    ref=''
                    if '⟫' in x:
                        j+=1; key=(f,n,j) if (f,n,j) in R else (f,n,0) if j==tot else None
                        if key in R: ref=R[key]; used.add(key)
                    s.w.append((x.replace('⟪','').replace('⟫',''),on,ref))
                    if '⟫' in x: on=False
        left=[x for x in R if x[0] in fs and x not in used]; assert not left,left
    def mark(s,t):
        """\x01..\x02 סביב ציטוט, \x03..\x04 סביב מקור; הטקסט בא לפי הסדר"""
        o=[]; on=False
        for x in t.split():
            w,q,ref=s.w[s.i]; assert w==x,(s.i,w,x); s.i+=1
            if on and not q: o[-1]+='\x02'; on=False
            if ref and ref in s.seen: ref=''      # אותו מקור פעם אחת בכל סימן
            pre=''
            if q and not on: pre='\x01'
            c=x.rfind('@@')+2 if '@@' in x else 0
            if ref:
                s.seen.add(ref); m=re.search(r'[.,:;]$',x); core,tail=(x[:-1],x[-1]) if m else (x,'')
                x=core[:c]+pre+core[c:]+'\x02 \x03('+ref.replace(', ',',\u00a0').replace(' ע"','\u00a0ע"')+')\x04'+tail; on=False
            else: x=x[:c]+pre+x[c:]; on=q
            o.append(x)
        if on: o[-1]+='\x02'
        return ' '.join(o)
    seen=set()
    def paras(s,ps):
        o=[]; s.seen=set()
        for p in ps:
            if p.startswith('@@T@@'): s.seen=set(); o.append(p); continue
            if p.startswith('@@H@@'): s.seen=set()
            o.append('\n'.join(s.mark(l) for l in p.split('\n')))
        assert s.i==len(s.w),(s.i,len(s.w)); return o
def quo(h):
    h=h.replace('\x01','<b class="q">').replace('\x02','</b>').replace('\x03','<span class="mm">').replace('\x04','</span>')
    h=re.sub(r'</span>([.,:;])',r'\1</span>',h)
    # הרווח נכנס לתוך הסימון: אחרת השורה בולטת מן הטור (WeasyPrint)
    return re.sub(r' (<b class="q">|<span class="mm">)',r'\1 ',h)
_Q="""@font-face{font-family:KQ;src:url(fonts/KeterYG-Quote.ttf)}
.q{font-family:KQ;font-weight:normal} .mm{font-size:73%} .q,.mm{line-height:0}
"""
CSS+=_Q

def put_mark(h,k,sup):
    """מציב אות הערה אחרי מילות הסימון גם כשיש ביניהן סימני ציטוט או מראה מקום; מחזיר None אם לא נמצא"""
    parts=[p.split() for p in k.split('|')] if '|' in k else [[],k.split()]
    ws=parts[0]+parts[1]; gap=r'(?:\x02)?(?: \x03[^\x04]*\x04[.,:;]?)?\s+(?:\x01)?'
    rx=''; n=len(parts[0])
    for i,w in enumerate(ws):
        core=w.rstrip('.,:;'); t=re.escape(core)+(r'[.,:;]?' if core!=w else '')
        if '|' in k and i==n==0: rx+=r'(?P<at>)'
        rx+=t+(r'(?P<at>)' if '|' in k and i==n-1 else '')+(gap if i<len(ws)-1 else '')
    m=re.search(rx+('' if '?P<at>' in rx else r'(?P<at>)'),h)
    if not m: return None
    p=m.start('at')
    if '|' in k and n==0:   # האות נדפסת אחרי המילה שלפני הדיבור המתחיל
        q=len(h[:p].rstrip(' \x01'))
        if q==0 or h[:q].endswith('</sup>\u00a0'): return h[:p]+sup+'\u00a0'+h[p:]   # בראש שורה: רווח אחרי האות, שלא תידבק למילה
        if h[:q].endswith('</sup>'): return h[:q]+sup.replace('>','>,',1)+h[q:]
        p=q
    return h[:p]+sup+h[p:]
_vc=lambda x,y,t,r: f'<text transform="translate({x} {y}) rotate({r})" text-anchor="middle" font-family="K" font-size="7.4">{t[::-1]}</text>'
_hc=lambda x,y,t: f'<text x="{x}" y="{y}" text-anchor="middle" font-family="K" font-size="7.4">{t[::-1]}</text>'
# ציור הלמ"ד בשער מוחין דצלם פרק ג, כבדפוס
LAMED='<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 172" width="66mm" height="75.7mm"><g stroke="#000" fill="none"><g stroke-width="2.4"><path d="M12 6H24"/><path d="M23 5V69"/><path d="M22 69H106"/><path d="M106 72V134"/></g><path d="M102 135L79 171" stroke-width="1.1"/><path d="M66 119V145" stroke-width="0.9"/></g><circle cx="62.5" cy="118" r="2.6"/>'+_vc(34,36,'חצי עליון',-90)+_vc(47,36,'דתפארת זקוף',-90)+_hc(64,80,'חצי תחתון תפארת')+_hc(64,91,'דתבונה כפוף על')+_hc(64,102,'ראש זעיר אנפין')+_vc(117,118,'נצח הוד יסוד חדשים דתבונה',-90)+_vc(130,118,'הם יורדים מאחורי זעיר אנפין',-90)+_vc(53,134,'ראש',90)+_vc(43,134,'זעיר אנפין',90)+'</svg></div>'

# הציור שבשער יעקב ולאה פ"ב, כצורתו בדפוס
YAAKOV='<div class="fig" style="margin:2mm 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 66" width="15mm" height="16.5mm"><path d="M4 6 H54" stroke="#000" stroke-width="8" fill="none"/><path d="M50 14 V62" stroke="#000" stroke-width="8" fill="none"/><path d="M16 22 H38" stroke="#000" stroke-width="4.5" fill="none"/><path d="M36 28 V44" stroke="#000" stroke-width="4.5" fill="none"/></svg></div>'

def siyum():
    # דברי הסיום של מחבר איפה שלימה, בסוף חלק ח
    import html
    o='<div class="siy"><div class="eiflab"><img src="eifa-label.png"></div><div class="siyt">סיום מחבר ספר איפה שלימה</div>'
    for p in open('onaah/siyum-eifa-open.txt',encoding='utf8').read().strip().split('\n\n'):
        if p.startswith('@@C@@'): o+='<div class="siyc">'+'<br>'.join(html.escape(l.replace('@@C@@',''),quote=False) for l in p.split('\n'))+'</div>'
        else: o+='<p class="siyp">'+html.escape(p,quote=False)+'</p>'
    return o+'</div>'
SIYCSS='.siy{break-before:page}.siy .eiflab{line-height:0;margin:0 0 2mm}.siy .eiflab img{width:100%}.siyt{text-align:center;font-weight:bold;font-size:13pt;margin:0 0 3mm}p.siyp{font-size:11pt;line-height:1.4;text-indent:0;margin:0 0 2.2mm;text-align:justify}.siyc{text-align:center;font-size:11pt;margin-top:2.5mm;break-inside:avoid}'
