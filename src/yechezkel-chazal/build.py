import pickle,re,collections,html,os
hits,P=pickle.load(open('hits.pk','rb'))
exec(open('collect.py').read().split('# ---------- Tanach index')[0])
BAD={(42,7,'כלאים'),(42,20,'שבועות'),(44,23,'חולין'),(44,11,'ספרא'),(44,12,'שבועות'),(44,22,'תמורה'),(46,12,'נזיר')}
BOOKS='בראשית|שמות|ויקרא|במדבר|דברים|יהושע|שופטים|שמואל|מלכים|ישעיה|ישעיהו|ירמיה|ירמיהו|הושע|יואל|עמוס|עובדיה|יונה|מיכה|נחום|חבקוק|צפניה|חגי|זכריה|מלאכי|תהלים|תהילים|משלי|איוב|שיר|רות|איכה|קהלת|אסתר|דניאל|עזרא|נחמיה|דברי|דה"י|ד"ה'
caches={}
def load(p):
    if p not in caches: caches[p]=pickle.load(open(p,'rb'))
    return caches[p]
def fixname(s):
    s=re.sub(r'יְ?הֹ?וָ?ה(?![\u05D0-\u05EA])',"ה׳",s) if False else s
    s=re.sub(r'(?<![\u05D0-\u05EA\u0591-\u05C7])י[\u0591-\u05C7]*ה[\u0591-\u05C7]*ו[\u0591-\u05C7]*ה[\u0591-\u05C7]*(?![\u05D0-\u05EA])','ה׳',s)
    s=re.sub(r'(?<![\u05D0-\u05EA\u0591-\u05C7])י[\u0591-\u05C7]*י[\u0591-\u05C7]*[\'׳]?(?![\u05D0-\u05EA\u0591-\u05C7])','ה׳',s)
    s=s.replace('ידו"ד','ה׳').replace('ידו״ד','ה׳').replace('יקוק','ה׳')
    return s
def words(s): return len(s.split())
def excerpt(cl,hd,i,a,b):
    line=cl[i]
    pre='';post=''
    if words(line)>170:
        # window
        s=line[:a]; e=line[b:]
        # back ~60 words to sentence boundary
        sw=s.split(' ')
        if len(sw)>70:
            cut=' '.join(sw[-70:]); m=re.search(r'[.:] ',cut)
            cut=cut[m.end():] if m and len(cut)-m.end()>60 else cut
            s='… '+cut
        ew=e.split(' ')
        if len(ew)>100:
            cut=' '.join(ew[:100]); k=max(cut.rfind('. '),cut.rfind(': '))
            cut=cut[:k+1] if k>200 else cut
            e=cut+' …'
        return s,line[a:b],e
    s=line[:a];e=line[b:]
    if words(line)<60:
        j=i-1; n=0
        while j>=0 and n<4 and words(s)<75:
            if cl[j] is None: break
            if hd[j]!=hd[i] and n>=1: break
            s=cl[j]+' '+s; n+=1; j-=1
        j=i+1; n=0
        while j<len(cl) and n<3 and words(e)<45:
            if cl[j] is None: break
            e=e+' '+cl[j]; n+=1; j+=1
    return s,line[a:b],e
PT={p:[x[0] for x in toks(P[p])] for p in P}
def lrun(a,b):
    # longest common contiguous run; returns (len, start in a)
    best=(0,0); prev=[0]*(len(b)+1)
    for i in range(1,len(a)+1):
        cur=[0]*(len(b)+1)
        for j in range(1,len(b)+1):
            if a[i-1]==b[j-1]:
                cur[j]=prev[j-1]+1
                if cur[j]>best[0]: best=(cur[j],i-cur[j])
        prev=cur
    return best
moved=[]
for h in hits:
    cl,hd=load(h['cache']); c=cl[h['i']]
    cb=re.sub(r'\([^()]{0,40}\)',lambda m:' '*len(m.group(0)),c)
    tk=toks(cb)
    if not tk: continue
    ia=next((k for k,x in enumerate(tk) if x[2]>h['a']),0); ib=next((k for k,x in enumerate(tk) if x[2]>=h['b']),len(tk)-1)
    lo=max(0,ia-25); hi=min(len(tk),ib+25)
    w=[x[0] for x in tk[lo:hi]]
    sc={}
    for p,pt in PT.items():
        n,st=lrun(w,pt)
        if n>=2: sc[p]=(n,st)
    if not sc: h['run']=0; continue
    cur=sc.get(h['pid'],(0,0))
    bestp=max(sc,key=lambda p:(sc[p][0],p==h['pid']))
    if sc[bestp][0]>cur[0] and (cur[0]<3 or h['how']=='c'):
        moved.append((h['pid'],bestp,h['cat'][2],sc[bestp][0],cur[0]))
        h['pid']=bestp; cur=sc[bestp]
    n,st=cur
    if n>=2:
        h['a']=tk[lo+st][1]; h['b']=tk[lo+st+n-1][2]
    h['run']=n
print('moved',len(moved))
for m in moved: print(m)
bypid=collections.defaultdict(list)
seen=set();seenl=set();stats=collections.Counter()
for h in sorted(hits,key=lambda h:(h['pid'],h['cat'][0],h['file'],h['i'])):
    pid=h['pid']; cl,hd=load(h['cache']); i=h['i']
    if (pid[1],pid[2],h['cat'][2]) in BAD: continue
    line=cl[i]
    if h['how']=='g':
        prev=line[max(0,h['a']-45):h['a']]
        m=list(re.finditer(r'\(([^()]{2,40})\)',prev))
        if m and re.match(r'\s*('+BOOKS+')',m[-1].group(1)) and 'יחזקאל' not in m[-1].group(1): stats['rej-cite']+=1; continue
    k=(pid,h['file'])
    if any(abs(i-x)<=1 for x in [y for (p,f,y) in seenl if (p,f)==k]): continue
    s,mid,e=excerpt(cl,hd,i,h['a'],h['b'])
    if h['file'].endswith('/חולין.txt') and 'אמור לצפור' in cl[i]:
        s=' '.join(cl[i-4:i])+' '+cl[i][:h['a']]; e=cl[i][h['b']:]
    key=(pid,' '.join(x[0] for x in toks(s)[-8:]+toks(mid)+toks(e)[:8]))
    if key in seen: stats['dup']+=1; continue
    seen.add(key); seenl.add((pid,h['file'],i))
    ref=h['cat'][2]+(' – '+hd[i] if hd[i] else '')
    bypid[pid].append((h['cat'],ref,fixname(s),fixname(mid),fixname(e)))
    stats[h['cat'][1]]+=1
print(stats,sum(len(v) for v in bypid.values()))
DROP={7,49,50,51,74,80,81,82,83,84,136,137,184,258,282,287,311,391}
MOVE={73:(40,15),78:(40,25),183:(43,2),308:(46,3),369:(48,1),373:(48,1),376:(48,1)}
nb=collections.defaultdict(list); n=0
for pid in sorted(bypid):
    for it in bypid[pid]:
        n+=1
        if n in DROP: continue
        p=('יחזקאל',)+MOVE[n] if n in MOVE else pid
        nb[p].append(it)
assert n==402,n
for p in nb: nb[p].sort(key=lambda it:it[0][0])
bypid=nb
print('final',sum(len(v) for v in bypid.values()),'pesukim',len(bypid))
pickle.dump(dict(bypid),open('bypid.pk','wb'))
E_=html.escape
out=['''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:FR;src:url(file:///home/claude/w/fonts/package/files/frank-ruhl-libre-hebrew-400-normal.woff2)}
@font-face{font-family:FR;font-weight:700;src:url(file:///home/claude/w/fonts/package/files/frank-ruhl-libre-hebrew-700-normal.woff2)}
@page{size:A4;margin:18mm 17mm 18mm 17mm;@bottom-center{content:counter(page);font-family:FR;font-size:9pt}}
body{font-family:FR;font-size:11pt;line-height:1.5;text-align:justify}
h1{text-align:center;font-size:26pt;margin:60mm 0 4mm}
.sub{text-align:center;font-size:13pt;margin-bottom:6mm}
.note{font-size:10pt;margin:10mm 12mm;line-height:1.6}
h2{text-align:center;font-size:18pt;border-bottom:1.5pt solid #000;padding-bottom:2mm;margin:0 0 5mm;page-break-before:always}
.pasuk{font-size:13.5pt;font-weight:700;background:#eee;padding:1.5mm 3mm;margin:5mm 0 2mm;border-right:3pt solid #000;page-break-after:avoid;line-height:1.6}
.pn{font-size:10pt;font-weight:700}
.src{font-weight:700;font-size:10pt;margin-top:2.5mm;page-break-after:avoid}
.q{margin:0 3mm 1mm 0;font-size:10.5pt}
.grp{font-size:9.5pt;font-weight:700;letter-spacing:.5pt;border-bottom:.5pt solid #777;margin-top:3mm;color:#333;page-break-after:avoid}
.none{font-size:9pt;color:#555;margin:0 3mm}
</style></head><body>
<h1>יחזקאל פרקים ל״ט–מ״ח</h1><div class="sub">כל פסוק ותחתיו דברי חז״ל עליו</div>
<div class="note"><b>מה יש כאן:</b> תחת כל פסוק הובאו המקומות שבהם הפסוק מובא בדברי חז״ל: משנה, תוספתא, מדרשי הלכה, תלמוד בבלי, תלמוד ירושלמי, מסכתות קטנות, מדרש רבה, שאר מדרשי אגדה, מדרשים קטנים (מתוך "אוצר מדרשים"), וזוהר. הלשון הועתקה כמות שהיא ממאגר "אוצריא", והמילים מן הפסוק מודגשות. במאמר ארוך הובא החלק הסמוך לפסוק, ו"…" מסמן שהמאמר ממשיך.<br><b>איך נאסף:</b> החיפוש נעשה במחשב, לפי לשון הפסוק ולפי ציוני המקום שבספרים. המובאות נבדקו אחת אחת מול לשון הפסוק, ומה שנמצא שייך לפסוק אחר הועבר למקומו או הוצא. ייתכן שנשמט מקום שבו הפסוק מובא ברמז או בשתי מילים בלבד, וכן מאמרים שבספרים שאינם במאגר. פסוק שלא נמצא עליו דבר מסומן "לא נמצא".</div>''']
for per in range(39,49):
    out.append(f'<h2>פרק {heb(per).replace("טו","ט״ו") if False else heb(per)}</h2>')
    n=max(p[2] for p in P if p[1]==per)
    for ps in range(1,n+1):
        pid=('יחזקאל',per,ps)
        out.append(f'<div class="pasuk"><span class="pn">({heb(ps)})</span> {E_(P[pid])}</div>')
        items=bypid.get(pid)
        if not items: out.append('<div class="none">לא נמצא.</div>'); continue
        g=None
        for cat,ref,s,mid,e in items:
            if cat[1]!=g: g=cat[1]; out.append(f'<div class="grp">{g}</div>')
            out.append(f'<div class="src">{E_(ref)}</div><div class="q">{E_(s)}<b>{E_(mid)}</b>{E_(e)}</div>')
out.append('</body></html>')
open('yz.html','w',encoding='utf8').write('\n'.join(out))
from weasyprint import HTML
HTML('yz.html').write_pdf('yz.pdf')
