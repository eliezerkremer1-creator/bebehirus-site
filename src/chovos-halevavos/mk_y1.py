import re as _re, html as _h
import ps as _ps
_BK='|'.join(sorted(list(_ps.ALIAS)+_ps.BOOKS,key=len,reverse=True))
_MISS=[]
def _quotes(x):
    # "pasuk" (ספר פרק, פסוק) inside he'aros and the intro
    def r(m):
        p=_ps.point(m.group(1),_ps.book_of(m.group(2)))
        if p is None: _MISS.append(m.group(0)[:60]); return m.group(0)
        return '"'+p+'" ('+m.group(2)+')'
    return _re.sub(r'"([^"]{3,300})" \(((?:'+_BK+r') [^)]*)\)',r,x)
def _intro():
    ps=[]
    for x in open('intro.txt',encoding='utf8').read().split('\n'):
        x=x.strip()
        if not x: continue
        x=_h.escape(_quotes(x)).replace('&quot;','"'); x=_re.sub(r'##(.+?)##',r'<b>\1</b>',x); ps.append('<p>'+x+'</p>')
    return '<section class="hea intro"><div class="nt big">מה פירוש "לב"</div>'+''.join(ps)+'</section>'
INTRO=_intro()
import re,html
t=open('y1.txt',encoding='utf8').read()
_last=[None]
def _pt(m):
    x,ref=m.group(1),m.group(2)
    if ref.strip() and not ref.strip().startswith('שם'): _last[0]=_ps.book_of(ref)
    if not x.strip() or not _last[0]: return m.group(0)
    r=_ps.point(x,_last[0])
    if r is None: _MISS.append(ref+' | '+x[:40]); return m.group(0)
    return '[['+r+'|'+ref+']]'
t=re.sub(r'\[\[([^\]|]*)\|([^\]]*)\]\]',_pt,t)
t=re.sub(r'\[\[([^\]|]*)\n@(\d+)\n([^\]]*)\]\]',lambda m:f'[[{m.group(1)}|]]\n@{m.group(2)}\n[[{m.group(3)}]]',t)
def inline(s):
    def r(m):
        x,ref=m.group(1),m.group(2)
        o=f'<b class="ps">{html.escape(x)}</b>' if x else ''
        if ref: o+=f' <small>({html.escape(ref)})</small>'
        return o
    parts=re.split(r'(\[\[[^\]]*\]\])',s); out=''
    for p in parts:
        m=re.fullmatch(r'\[\[([^|\]]*)\|?([^\]]*)\]\]',p)
        out+= r(m) if m else html.escape(p)
    return out
PK=[];body=[];pend=None;gap=False;n=0;note=[]
for ln in t.split('\n'):
    ln=ln.strip()
    if ln.startswith('%%'):
        note.append(html.escape(_quotes(ln[2:].strip()))); continue
    if note:
        body.append('<aside class="hea"><div class="nt">הערה</div>'+''.join(f'<p>{x}</p>' for x in note)+'</aside>'); note=[]
    if not ln: gap=True; continue
    if ln.startswith('##'):
        PK.append(ln[2:].strip()); body.append(f'<h3 class="fs" id="p{len(PK)}">{html.escape(ln[2:].strip())}</h3>'); gap=False; continue
    m=re.fullmatch(r'@(\d+)',ln)
    if m: pend=m.group(1); continue
    cls='ln'+(' gap' if gap else ''); gap=False
    mk=f'<span class="pg">{pend}</span>' if pend else ''; pend=None
    body.append(f'<div class="{cls}" data-i="{n}">{mk}{inline(ln)}</div>'); n+=1
print('MISS',_MISS)
assert '[[' not in ''.join(re.sub(r'<[^>]+>','',b) for b in body), 'unparsed'
T='חובות הלבבות בבהירות – שער ייחוד ה׳ (השער הראשון)'
page=f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8">
<title>{T}</title>
<meta name="claude:search" content="תרגום עברי חדש של הקדמת ספר חובות הלבבות לרבנו בחיי מן המקור הערבי (כתאב אלהדאיה), מסודר לפי העניין שורה אחר שורה, בלשון ברורה, עם הפסוקים ומאמרי חז״ל מודגשים ומראי מקומות.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{{--ink:#1c1a17;--bg:#faf7f0;--line:#d9d0bd;--acc:#7a3b12;--soft:#7b7466}}
@media (prefers-color-scheme:dark){{:root{{--ink:#ece6da;--bg:#1b1916;--line:#443e33;--acc:#e0a36b;--soft:#a79f90}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Frank Ruehl CLM","FrankRuehl","David","Times New Roman",serif;font-size:21px;line-height:1.6}}
main{{max-width:720px;margin:0 auto;padding:28px 64px 70px 20px}}
h1{{font-size:34px;margin:0;color:var(--acc);text-align:center}}
.sub{{color:var(--soft);font-size:16px;text-align:center;margin:2px 0 6px}}
h2{{font-size:26px;text-align:center;margin:22px 0 14px;border-bottom:2px solid var(--line);padding-bottom:6px}}
.fs{{font-size:22px;text-align:center;color:var(--acc);margin:26px 0 10px}}
.ln{{scroll-margin-top:12px;position:relative;margin:0}}
.ln.gap{{margin-top:15px}}
.pg{{position:absolute;right:-52px;top:5px;font-size:12px;color:var(--soft);border:1px solid var(--line);border-radius:4px;padding:0 5px;line-height:1.5;font-family:Arial,sans-serif}}
.ps{{font-weight:700;font-family:"Taamey Frank CLM","Ezra SIL","SBL Hebrew","Times New Roman","Arial Hebrew","David",serif}}
.ln{{cursor:pointer}}
.hea{{margin:14px 0 6px;padding:10px 16px 6px;border:1px solid var(--acc);border-radius:8px;background:rgba(127,127,127,.07);font-family:Arial,'Segoe UI',sans-serif;font-size:.86em;line-height:1.7}}
.hea .nt{{font-weight:700;color:var(--acc);margin-bottom:2px}}
.hea p{{margin:0 0 8px}}
.hea .big{{font-size:1.25em;text-align:center;margin-bottom:8px}}
.intro{{margin-bottom:26px}}
.ln.here{{background:rgba(224,163,60,.28);box-shadow:-6px 0 0 #d08a1e;border-radius:3px}}
#bmk{{position:fixed;left:14px;bottom:14px;z-index:9;font:700 17px Arial,sans-serif;background:var(--acc);color:#fff;border:0;border-radius:24px;padding:11px 18px;box-shadow:0 2px 8px rgba(0,0,0,.3);cursor:pointer}}
#bmk[disabled]{{opacity:.45;cursor:default}}
#tip{{position:fixed;left:14px;bottom:64px;z-index:9;font:15px Arial,sans-serif;background:#222;color:#fff;border-radius:8px;padding:7px 12px;opacity:0;transition:opacity .3s;pointer-events:none}}
#tip.on{{opacity:.92}}
.how{{font-size:15px;color:var(--soft);text-align:center;margin:0 0 4px;font-family:Arial,sans-serif}}
small{{color:var(--soft);font-size:.7em;white-space:nowrap}}
.note{{border-top:2px solid var(--line);margin-top:34px;padding-top:10px;font-size:16px;color:var(--soft)}}
@media (max-width:560px){{main{{padding-right:50px}}.pg{{right:-44px}}}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body><main>
<h1>חובות הלבבות בבהירות</h1>
<div class="sub">לרבנו בחיי ב״ר יוסף הדיין · תרגום חדש מן המקור הערבי · מסודר לפי העניין</div>
<p class="how">לסימון המקום שבו אתה אוחז: לחץ על השורה. לחזרה אליו: הכפתור "למקום שאחזתי" למטה.</p>
<h2>שער ייחוד ה׳</h2>
<div class="sub">השער הראשון – בביאור דרכי ייחוד הבורא יתעלה בלב שלם</div>
{chr(10).join(body)}
<div class="note">מתורגם ממהדורת א״ש יהודה של המקור הערבי (ליידן תרע״ב), עמ׳ 35–55 (פתיחת השער, פרקים א–ו, ותחילת פרק ז עד סוף האופן הרביעי; ההמשך עד עמ׳ 92 עוד לא תורגם). המספרים שבשוליים הם עמודי אותה מהדורה. חלוקת השורות לפי העניין אינה במקור.</div>
</main>
<button id="bmk" type="button" disabled>למקום שאחזתי</button><div id="tip"></div>
<script>
(function(){{
var K='chl-y1-mark',L=[].slice.call(document.querySelectorAll('.ln')),b=document.getElementById('bmk'),tip=document.getElementById('tip'),cur=null,tm;
function txt(e){{return e.textContent.replace(/^\\d+/,'').trim().slice(0,40)}}
function say(m){{tip.textContent=m;tip.className='on';clearTimeout(tm);tm=setTimeout(function(){{tip.className=''}},2200)}}
function load(){{try{{return JSON.parse(localStorage.getItem(K)||'null')}}catch(e){{return null}}}}
function save(o){{try{{localStorage.setItem(K,JSON.stringify(o));return true}}catch(e){{return false}}}}
function find(o){{if(!o)return null;for(var i=0;i<L.length;i++)if(txt(L[i])===o.t)return L[i];return L[o.i]||null}}
function show(e){{if(cur)cur.classList.remove('here');cur=e;if(e){{e.classList.add('here');b.disabled=false}}else b.disabled=true}}
show(find(load()));
L.forEach(function(e,i){{e.addEventListener('click',function(){{
  if(String(window.getSelection&&window.getSelection())!=='')return;
  if(cur===e){{show(null);try{{localStorage.removeItem(K)}}catch(x){{}};push();say('הסימון הוסר');return}}
  show(e);push();say(save({{i:i,t:txt(e)}})?'המקום נשמר':'המקום סומן (לא נשמר בדפדפן הזה)')}})}});
b.addEventListener('click',function(){{if(cur)cur.scrollIntoView({{block:'center',behavior:'smooth'}})}});
var P='chl-y1-pos',ready=false,started=false,st,dt,pos=null,touched=false,db=null,dbRead=false,vis={{}};
function lget(k){{try{{return JSON.parse(localStorage.getItem(k)||'null')}}catch(x){{return null}}}}
function lset(k,o){{try{{localStorage.setItem(k,JSON.stringify(o))}}catch(x){{}}}}
function go(o){{var e=find(o);if(!e)return false;e.scrollIntoView({{block:'start'}});return true}}
function topIdx(){{var m=-1,k;for(k in vis){{k=+k;if(m<0||k<m)m=k}}return m}}
function markObj(){{return cur?{{i:+cur.getAttribute('data-i'),t:txt(cur)}}:null}}
function push(){{if(!db||!dbRead)return;clearTimeout(dt);dt=setTimeout(function(){{try{{var p=db.doc('state/reader').set({{pos:pos,mark:markObj(),at:Date.now()}});if(p&&p.catch)p.catch(function(){{}})}}catch(x){{}}}},2500)}}
function keep(){{if(!ready)return;var i=topIdx();if(i<0)return;if(pos&&pos.i===i)return;pos={{i:i,t:txt(L[i]),at:Date.now()}};lset(P,pos);push()}}
function hold(){{ready=false;setTimeout(function(){{ready=true}},800)}}
function start(d){{if(started)return;started=true;var o=(d&&d.pos)||lget(P);
  if(o&&o.i>2&&go(o))pos=o;else if(cur&&!(o&&o.i>2))cur.scrollIntoView({{block:'center'}});
  hold()}}
['pointerdown','keydown','wheel','touchstart'].forEach(function(n){{window.addEventListener(n,function(){{touched=true}},{{passive:true,capture:true}})}});
if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(x){{var i=+x.target.getAttribute('data-i');if(x.isIntersecting)vis[i]=1;else delete vis[i]}});clearTimeout(st);st=setTimeout(keep,400)}},{{threshold:0}});L.forEach(function(e){{io.observe(e)}})}}
window.addEventListener('pagehide',keep);document.addEventListener('visibilitychange',function(){{if(document.hidden)keep()}});
var hot=null;try{{hot=window.claude&&window.claude.hot}}catch(x){{}}
try{{if(hot&&hot.snapshot)hot.snapshot(function(){{return {{pos:pos}}}})}}catch(x){{}}
function boot(){{try{{if(hot&&hot.ready){{hot.ready(function(d){{start(d||{{}})}});setTimeout(function(){{start({{}})}},1500);return}}}}catch(x){{}}start({{}})}}
if(document.readyState==='complete')boot();else window.addEventListener('load',boot);
try{{if(window.claude&&window.claude.use)window.claude.use('db').then(function(d){{if(!d)return;db=d;return d.doc('state/reader').get().then(function(s){{
  dbRead=true;var v=s&&s.exists?s.data():null;if(!v)return;
  if(v.mark&&!cur)show(find(v.mark));
  if(v.pos&&v.pos.i>2&&!touched&&(!pos||pos.i<=2||(v.pos.at||0)>(pos.at||0)+1000)){{hold();if(go(v.pos)){{pos=v.pos;lset(P,pos)}}}}
}})}}).catch(function(){{}})}}catch(x){{}}
}})();
</script>
</body></html>'''
import nav
_O={'הראשון':'א','השני':'ב','השלישי':'ג','הרביעי':'ד','החמישי':'ה','השישי':'ו','השביעי':'ז','השמיני':'ח','התשיעי':'ט','העשירי':'י'}
page=nav.apply(page,'yichud',[('פתיחה','top')]+[('פרק '+_O.get(h.split()[-1],h)+'׳','p'+str(i+1)) for i,h in enumerate(PK)])
page=page.replace('‡','')
open('y1/index.html','w',encoding='utf8').write(page); print(n,len(page))
