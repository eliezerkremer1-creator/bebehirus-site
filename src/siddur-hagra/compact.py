import json,html,re,sys
sys.path.insert(0,'/home/claude/siddur')
import pesukim as PK
SECS=list(map(int,sys.argv[1].split(',')));OUT=sys.argv[2];TTL=sys.argv[3]
from weasyprint import HTML
F='file:///home/claude/siddur/fonts/'
HB={'Genesis':'בראשית','Exodus':'שמות','Leviticus':'ויקרא','Numbers':'במדבר','Deuteronomy':'דברים','Joshua':'יהושע','Judges':'שופטים','I_Samuel':'שמואל א','II_Samuel':'שמואל ב','I_Kings':'מלכים א','II_Kings':'מלכים ב','Isaiah':'ישעיה','Jeremiah':'ירמיה','Ezekiel':'יחזקאל','Hosea':'הושע','Joel':'יואל','Amos':'עמוס','Obadiah':'עובדיה','Jonah':'יונה','Micah':'מיכה','Nahum':'נחום','Habakkuk':'חבקוק','Zephaniah':'צפניה','Haggai':'חגי','Zechariah':'זכריה','Malachi':'מלאכי','Psalms':'תהלים','Proverbs':'משלי','Job':'איוב','Song_of_Songs':'שיר השירים','Ruth':'רות','Lamentations':'איכה','Ecclesiastes':'קהלת','Esther':'אסתר','Daniel':'דניאל','Ezra':'עזרא','Nehemiah':'נחמיה','I_Chronicles':'דברי הימים א','II_Chronicles':'דברי הימים ב'}
def hn(n):
    o='';
    for v,l in [(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק'),(90,'צ'),(80,'פ'),(70,'ע'),(60,'ס'),(50,'נ'),(40,'מ'),(30,'ל'),(20,'כ'),(10,'י'),(9,'ט'),(8,'ח'),(7,'ז'),(6,'ו'),(5,'ה'),(4,'ד'),(3,'ג'),(2,'ב'),(1,'א')]:
        while n>=v: o+=l;n-=v
    return o.replace('יה','טו').replace('יו','טז')
# whole blocks of fixed learning texts (no nusach question): (section, heading text)
SKIP={(2,'פרק איזהו מקומן'),(2,'ברייתא דרבי ישמעאל'),(8,'במה מדליקין')}
def refs(rs):
    out=[];last=None
    for r in rs:
        b,cv=r.rsplit(' ',1); c,v=map(int,cv.split(':'))
        if last and last[0]==b and last[1]==c and last[3]==v-1: last[3]=v
        else: last=[b,c,v,v]; out.append(last)
    return '; '.join(f'{HB.get(b,b)} {hn(c)}'+(f', {hn(v1)}' if v1==v2 else f', {hn(v1)}–{hn(v2)}') for b,c,v1,v2 in out)
NOTE='<p class="x">[כאן בסידור: {}. לא הובא כאן, כי אין בו שאלה של נוסח]</p>'
# 1. flatten into pieces
items=[]
for i in SECS:
    D=json.load(open(f'sec{i}.json')); skip=False; tskip=False
    for t,x in D:
        if t=='title': tskip=(x=='פרקי אבות')
        if t=='h' and x=='פרקי אבות': tskip=True; items.append(('skipblock',x)); continue
        if t=='title' and tskip: items.append(('skipblock',x)); continue
        if tskip: continue
        if t in('title','h'):
            skip=(i,x) in SKIP
            if skip: items.append(('skipblock',x)); continue
        if skip: continue
        if t=='rawsmall': continue
        if t=='poem': x=' / '.join(x); t='t'
        if t in('t','pasuk','big'):
            ps=[]
            for g in [g for g in re.split(r'(?<=:)\s+',x) if g.strip()]:
                m=PK.find(g)
                ps+= [m] if m else PK.split(g)
            items.append(('txt',ps))
        else: items.append((t,x))
# 2. mark runs of >=3 whole pesukim (across paragraphs) for removal
flat=[(k,j) for k,(t,x) in enumerate(items) if t=='txt' for j in range(len(x))]
run=[];DEL={}
def close():
    if len(run)>=3:
        DEL[run[0]]=('start',[items[k][1][j][0] for k,j in run])
        for kj in run[1:]: DEL[kj]=('del',None)
    run.clear()
prev=None
for k,j in flat:
    if prev and k-prev[0]>1: close()   # something else (note/heading) in between
    if items[k][1][j][0]: run.append((k,j))
    else: close()
    prev=(k,j)
close()
# 3. output elements
E=[]
def addp(cls,text):
    E.append(('p',f'<p{cls}>'+html.escape(text)+'</p>',re.sub(r'\s+',' ',text).strip()))
for k,(t,x) in enumerate(items):
    if t=='skipblock': E.append(('h',f'<h2>{html.escape(x)}</h2>',None,x)); E.append(('x',NOTE.format(html.escape(x)),None)); continue
    if t=='txt':
        cur=[]
        for j,(r,tx) in enumerate(x):
            d=DEL.get((k,j))
            if d and d[0]=='start':
                if cur: addp('',' '.join(cur)); cur=[]
                E.append(('x',NOTE.format(refs(d[1])),'X'+refs(d[1])))
            elif d: continue
            else: cur.append(tx)
        if cur: addp('',' '.join(cur))
        continue
    if t=='raw': E.append(('raw',f'<div class="r">{x}</div>',x)); continue
    if t=='title': E.append(('title',f'<h1>{html.escape(x)}</h1>',None,x)); continue
    if t=='h': E.append(('h',f'<h2>{html.escape(x)}</h2>',None,x)); continue
    addp(' class="n"' if t=='note' else ' class="s"' if t=='small' else '',x)
# 4. anything already printed word for word (with nikud) is not printed again
seen={}; title=''; head=''; P=[]; run=None; pend=[]
def flush_run():
    global run
    if run:
        hs=run['heads']; where=run['where']
        rng=hs[0] if len(hs)==1 or hs[0]==hs[-1] else f'{hs[0]} … {hs[-1]}'
        P.append(f'<p class="x">[כאן בסידור: {html.escape(rng)} – בנוסח שווה בדיוק למה שכבר הובא ב{html.escape(where)}. לא הובא שוב]</p>')
    run=None
for el in E:
    kind=el[0]
    if kind=='title':
        flush_run(); P.extend(h for _,h in pend); pend=[]
        title=el[3]; head=''; P.append(el[1]); continue
    if kind=='h':
        head=el[3]; pend.append((head,el[1])); continue
    key=el[2]
    if key and key in seen and len(key)>15:
        if run is None:
            run={'heads':[],'where':seen[key]}
            P.extend(h for _,h in pend[:-1] if False)  # headings before a duplicate run are folded into it
        run['heads']+= [h for h,_ in pend] or ([head] if not run['heads'] else [])
        pend=[]; continue
    flush_run(); P.extend(h for _,h in pend); pend=[]
    if key and key not in seen: seen[key]=title+(' – '+head if head else '')
    P.append(el[1])
flush_run(); P.extend(h for _,h in pend)
for i,p in enumerate(P):
    pass
css=f'''@font-face{{font-family:K;src:url({F}KeterYG-Medium.ttf)}}
@font-face{{font-family:K;font-weight:700;src:url({F}KeterYG-Bold.ttf)}}
@font-face{{font-family:D;src:url(file:///home/claude/fonts/x/usr/share/fonts/truetype/culmus/DavidCLM-MediumItalic.otf)}}
@page{{size:A4;margin:7mm 7mm 9mm 7mm;@bottom-center{{content:counter(page);font:8pt K}}}}
body{{direction:rtl;font-family:K;font-size:10pt;line-height:1.25;column-count:3;column-gap:4mm;text-align:justify;margin:0}}
p{{margin:0 0 .7mm 0}} .n,.s{{font-size:8pt;color:#444}}
.x{{font-family:D,K;font-size:8.5pt;color:#333;text-align:center;margin:.5mm 0 1mm}}
h1{{font-size:12pt;margin:2mm 0 .5mm;break-after:avoid;border-top:.4pt solid #999;padding-top:.5mm}}
h2{{font-size:10.5pt;margin:1.2mm 0 .3mm;break-after:avoid}}
.r table{{font-size:8pt!important}}'''
HTML(string=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body><p class="n">סידור נוסח הגר"א – {TTL} – הנוסח בלבד, לעיון (טיוטה). מקומות שבהם בסידור באים פסוקים שלמים או משניות ואין בהם שאלה של נוסח – לא הובאו, ובמקומם כתוב בסוגריים מה בא שם.</p>{"".join(P)}</body></html>').write_pdf(OUT)
print(len(DEL))
