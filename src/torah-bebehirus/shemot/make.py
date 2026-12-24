import re,sys,base64,html
from playwright.sync_api import sync_playwright
D='/home/claude/tov/dl/'
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
F={('FR',400):'/home/claude/vy/package/files/frank-ruhl-libre-hebrew-400-normal.woff2',
   ('FR',700):'/home/claude/vy/package/files/frank-ruhl-libre-hebrew-700-normal.woff2',
   ('AS',400):D+'x_fontsource-assistant-5.3.1.tgz/package/files/assistant-hebrew-400-normal.woff2',
   ('AS',700):D+'x_fontsource-assistant-5.3.1.tgz/package/files/assistant-hebrew-700-normal.woff2',
   ('SZ',400):D+'x_fontsource-suez-one-5.3.1.tgz/package/files/suez-one-hebrew-400-normal.woff2'}
ff=''.join("@font-face{font-family:%s;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(k[0],k[1],b64(v)) for k,v in F.items())
# --- our biur, from the sefer's source file
src=open('/home/claude/sh/src.txt',encoding='utf8').read()
blk=src[src.index('#C|2|'):]
blk=blk[blk.index('@2|ב|'):blk.index('@3|ג|')]
def clean_b(s):
    s=re.sub(r'[\u0591-\u05AF\u05BD]','',s).replace('־',' ').replace('׃','')
    return s
notes=[];parts=[]
for ln in blk.split('\n')[1:]:
    if ln.startswith('B:'): parts.append('<b>%s</b>'%clean_b(ln[2:]))
    elif ln.startswith('E:'):
        t=ln[2:].replace('‹','').replace('›','')
        def nn(m):
            notes.append(m.group(1)); return '<sup>%d</sup>'%len(notes)
        t=re.sub(r'\[\[(.*?)\]\]',nn,t)
        parts.append('<span class="g">– %s'%t+('</span>'))
    elif ln.startswith('P:'): parts.append(ln[2:])
guf=''
for i,p in enumerate(parts):
    if p.startswith('<b>') and i>0 and parts[i-1].startswith('<span'):
        # gloss followed by pasuk words: add dash unless gloss ends a clause
        prev=re.sub(r'<[^>]+>','',parts[i-1]).rstrip()
        guf+=' ' if prev[-1] in ';.,:' else ' – '
    else: guf+=' '
    guf+=p
def fmt(n):
    n=html.escape(n,quote=False)
    return re.sub(r'\{\{(.*?)\}\}',r'<span class="hos">\1</span>',n)
notes_html=''.join('<p class="note"><span class="nn">%d</span> %s</p>'%(i+1,fmt(n)) for i,n in enumerate(notes))
def q(name,ref,text): 
    return '<p class="src"><b>%s</b>%s: "%s"</p>'%(name,(' ('+ref+')') if ref else '',text)
body=f'''
<div class="page p1"><div class="frame">
<div class="top"><span>תורה בבהירות · פרשת שמות</span><span>שמות ב, ב</span></div>
<h1>"כִּי טוֹב הוּא"</h1>
<div class="sub">הפשטים שנאמרו בו, והפשט שעלה בידינו</div>
<div class="pasuk">וַתַּהַר הָאִשָּׁה וַתֵּלֶד בֵּן, וַתֵּרֶא אֹתוֹ כִּי טוֹב הוּא, וַתִּצְפְּנֵהוּ שְׁלֹשָׁה יְרָחִים</div>

<h2>השאלה</h2>
<p>הכתוב תולה את ההצפנה בכך ש"טוב הוא". וקשה, וכי אם אחרת אינה מסתירה את בנה?</p>
{q('רמב״ן','','ידוע כי כל הנשים אוהבות את בניהם, יפים ושאינם יפים, וכלנה תצפנינה אותן בכל יכלתן, ואין צורך לטענה כי טוב הוא')}
{q('רשב״ם','','שכל הוולדות אמותן מרחמות עליהן')}

<h2>הפשטים</h2>
<h3><span class="ot">א</span>דברי חז״ל</h3>
{q('סוטה','יב, א','רבי מאיר אומר טוב שמו, רבי יהודה אומר טוביה שמו, רבי נחמיה אומר הגון לנביאות, אחרים אומרים נולד כשהוא מהול, וחכמים אומרים בשעה שנולד משה נתמלא הבית כולו אור, כתיב הכא ותרא אותו כי טוב הוא וכתיב התם וירא אלהים את האור כי טוב')}
{q('רש״י','','כשנולד נתמלא הבית כלו אורה')}

<h3><span class="ot">ב</span>שלם ובר קיימא</h3>
<p>הסתכלה בו בשעת לידתו לראות אם הוא ולד של קיימא, שכדאי לטרוח להסתירו.</p>
{q('רשב״ם','','צריך לפרש ותרא כמו וירא אלהים את כל אשר עשה והנה טוב מאד')}
<p class="src cont">ועוד שם: "נסתכלה בו בשעת לידה אם הוא נפל ולא תטרח בהטמנתו, וראתהו כי טוב ויפה הוא, כי גמרו סימניו שערו וציפורניו, כמו ששנינו ביבמות, וידעה שהוא בר קיימא". ודבריו בנויים על כך שנולד לסוף ששה חדשים.</p>
{q('חזקוני','','הציצה בו אם גמרו בו סימני שעריו וצפרניו וידעה בו שהוא בר קימא')}
{q('בכור שור','','בעל צורה וראוי לחיות')}

<h3><span class="ot">ג</span>יפה</h3>
{q('אבן עזרא','','ובעבור שמצאנו בילד כי טוב הוא אין לפרשו כי אם בצורתו טוב מכל הילודים')}
{q('חזקוני','','דבר אחר: כי טוב הוא, כי יפה הוא, כמו כי טובות הנה')}
{q('ספורנו','','יפה, כמו כי טובות הנה, ראתהו יפה יותר ממה שהיה מורגל וחשבה שזה היה לתכלית מכוון מאת יוצרו')}

<h3><span class="ot">ד</span>ראתה בו דבר מחודש, ובטחה שיינצל</h3>
{q('רמב״ן','','אבל פירוש הטובה הזאת, שראתה בו טוב מחודש וחשבה כי יארע בו נס וינצל')}
{q('העמק דבר','','לא כדרך הולדת הזקנות שהולד חלש מאד, אבל ראתה בזה כי טוב הוא, והיתה בטוחה על השגחה פרטית')}
</div></div>

<div class="page"><div class="frame">
<div class="top"><span>תורה בבהירות · פרשת שמות</span><span>שמות ב, ב</span></div>
<h2 class="big">הפשט שעלה בידינו בסייעתא דשמיא</h2>
<p>"טוב" – נוח, שאינו מרבה לבכות. הכתוב אינו בא לומר למה רצתה להסתירו, שזה דרך כל אם, אלא איך עלה בידה להסתירו.</p>
<div class="biur">{guf.strip()}</div>
<div class="rule"></div>
{notes_html}
</div></div>
'''
css='''
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;direction:rtl;font-family:FR;color:#1b1b1b;font-size:12.6pt;line-height:1.5}
.page{width:210mm;height:297mm;padding:11mm;page-break-after:always;position:relative}
.frame{height:100%;border:.5pt solid #9a7b2f;padding:8mm 11mm 7mm;overflow:hidden}
.top{display:flex;justify-content:space-between;font-family:AS;font-size:9.5pt;color:#9a7b2f;border-bottom:.5pt solid #d9cba3;padding-bottom:1.5mm;margin-bottom:4mm}
h1{font-family:FR;font-weight:700;font-size:30pt;color:#1f2a44;text-align:center;margin:1mm 0 0}
.sub{text-align:center;font-family:AS;color:#9a7b2f;font-size:11.5pt;margin-bottom:4mm}
.pasuk{text-align:center;font-weight:700;font-size:15.5pt;color:#1f2a44;border-top:.6pt solid #9a7b2f;border-bottom:.6pt solid #9a7b2f;padding:2mm 3mm;margin-bottom:3mm}
h2{font-family:FR;font-weight:700;font-size:15pt;color:#1f2a44;margin:3.5mm 0 1mm;border-bottom:.8pt solid #9a7b2f;padding-bottom:.5mm}
h2.big{font-size:22pt;text-align:center;border:0;margin:2mm 0 3mm}
h3{font-family:AS;font-weight:700;font-size:12.2pt;color:#1f2a44;margin:2.6mm 0 .6mm}
.ot{display:inline-block;font-family:SZ;font-weight:400;color:#9a7b2f;margin-left:2.2mm;font-size:13pt}
p{margin:0 0 1mm;text-align:justify}
.src{padding-right:4mm;border-right:1.4pt solid #d9cba3;margin:0 0 1.3mm}
.src b{color:#1f2a44}
.biur{font-size:15.5pt;line-height:1.75;border-top:.6pt solid #9a7b2f;border-bottom:.6pt solid #9a7b2f;padding:3mm 2mm;margin:3mm 0;text-align:justify}
.biur b{color:#1f2a44}.biur .g{font-weight:400}
.biur sup{font-family:AS;font-size:8.5pt;color:#9a7b2f;margin-right:.5mm}
.rule{border-top:.8pt solid #9a7b2f;width:35%;margin:5mm 0 3mm}
.note{font-size:12.6pt;line-height:1.55;margin-bottom:2.6mm}
.nn{font-family:SZ;color:#9a7b2f;margin-left:1.5mm}
.p1{font-size:11.7pt;line-height:1.44}.p1 h1{font-size:27pt}.p1 .pasuk{font-size:14.5pt}
.hos{font-family:AS;font-size:11.6pt;color:#2b3a5c}
'''
h='<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>%s%s</style></head><body>%s</body></html>'%(ff,css,body)
open('tov.html','w',encoding='utf8').write(h)
out=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':794,'height':1123});pg.goto('file:///home/claude/tov/tov.html');pg.wait_for_timeout(600)
    print(pg.evaluate("[...document.querySelectorAll('.frame')].map(f=>[f.scrollHeight,f.clientHeight])"))
    pg.pdf(path=out,format='A4',print_background=True)
    for i in range(2):
        pg.screenshot(path='p%d.png'%i,full_page=True,clip={'x':0,'y':i*1123,'width':794,'height':1123})
    b.close()
