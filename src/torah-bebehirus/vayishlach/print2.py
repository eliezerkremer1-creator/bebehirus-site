import re,json,html
SRC='/home/claude/sp/vayishlach/src.txt'
FD='/home/claude/sp/fonts/package/files/frank-ruhl-libre-%s-%s-normal.woff2'
L=open(SRC,encoding='utf8').read().split('\n')
units=[];i=0;cnt={}
while i<len(L):
    l=L[i]
    if l.startswith('@'):
        hd=l[1:].split(' |');pid=hd[0];al=hd[1] if len(hd)>1 else ''
        bi=L[i+1][3:];tg=L[i+2][3:];i+=3;c=pid.split('-')[0];notes=[]
        def rep(m):
            cnt[c]=cnt.get(c,0)+1;notes.append([cnt[c],m.group(1)]);return f'<sup>{cnt[c]}</sup>'
        bi=re.sub(r'⟦(.*?)⟧',rep,bi)
        units.append({'t':'ps','bi':bi,'tg':tg,'al':al,'notes':notes})
    elif l.startswith('<h2'):
        cid=re.search(r'id="(\w+)"',l).group(1);units.append({'t':'h','html':re.sub('<[^>]+>','',l),'haf':cid=='haf'});i+=1
    elif l.startswith('<p class="intro"'):
        units.append({'t':'intro','html':re.sub(r'^<p[^>]*>|</p>$','',l)});i+=1
    else: i+=1
GRA='פשטא דקרא גם המזוזה כשרה, אבל הלכה עוקרת את המקרא, וכן ברובה של פרשה זו, וכן בכמה פרשיות שבתורה, והן מגדולת תורתינו שבעל פה שהיא הלכה למשה מסיני, והיא מתהפכת כחומר חותם… על כן צריך שידע פשוטו של תורה, שידע החותם.'
FA='/home/claude/sp/fonts/assistant/package/files/assistant-%s-%s-normal.woff2'
FS='/home/claude/sp/fonts/suez/package/files/suez-one-hebrew-400-normal.woff2'
css='''
@font-face{font-family:FR;font-weight:400;src:url(file://FRH4),url(file://FRL4)}
@font-face{font-family:FR;font-weight:700;src:url(file://FRH7),url(file://FRL7)}
@font-face{font-family:AS;font-weight:400;src:url(file://ASH4),url(file://ASL4)}
@font-face{font-family:AS;font-weight:700;src:url(file://ASH7),url(file://ASL7)}
@font-face{font-family:SZ;src:url(file://SUEZ)}
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box}
:root{--navy:#1f2a44;--gold:#9a7b2f;--gl:#c9a86a}
html{direction:rtl}body{margin:0;font-family:FR,serif;color:#000}
.page{width:210mm;height:297mm;padding:12mm 19mm 11mm 19mm;position:relative;break-after:page;overflow:hidden;display:flex;flex-direction:column}
.hdr{font-family:AS,sans-serif;font-size:9pt;color:#555;border-bottom:.5pt solid #999;padding-bottom:1.5mm;margin-bottom:5mm;flex:none;display:flex;justify-content:space-between}
.body{flex:none}
.sp{flex:1}
.notes{flex:none;border-top:.6pt solid #555;padding-top:2.2mm;margin-top:3mm;column-count:2;column-gap:7mm;font-family:AS,FR,sans-serif;font-size:8.6pt;line-height:1.5;text-align:justify}
.notes div{orphans:2;widows:2;margin-bottom:.9mm}
.notes b{font-weight:700}
.notes .hs{display:block;font-family:FR,serif;font-size:8.6pt;color:#222;padding-right:2.5mm;border-right:1pt solid var(--gl);margin-top:.8mm}
.foot{flex:none;text-align:center;font-family:AS,sans-serif;font-size:9pt;margin-top:2mm;color:#555}
.ttl{text-align:center;margin:1mm 0 5mm}
.ttl .a{font-family:AS,sans-serif;font-size:12pt;color:#555;letter-spacing:.5pt}
.ttl .b{font-family:SZ,FR,serif;font-size:24pt;color:var(--navy);line-height:1.25}
.ttl .c{font-family:AS,sans-serif;font-size:10pt;color:#555;margin-top:1mm}
h2{font-family:SZ,FR,serif;font-weight:400;font-size:16pt;text-align:center;margin:3mm 0 4mm;color:var(--gold)}
.intro{font-size:11.5pt;line-height:1.7;text-align:justify;margin:0 0 5mm;padding:3mm 4mm;border-right:2pt solid var(--gl);background:#f7f4ec}
.ps{display:flex;gap:6mm;margin-bottom:3.6mm;position:relative}
.bi{flex:1;font-size:13.4pt;line-height:1.82;text-align:justify;min-width:0}
.bi b{font-weight:700}.bi .pn{font-weight:700;font-size:11pt;margin-left:2mm;color:var(--gold)}
.bi sup{font-size:7.5pt;line-height:0;font-family:AS,sans-serif}
.tg{flex:none;width:43mm;font-size:9.6pt;line-height:1.6;color:#333;border-right:.6pt solid #999;padding-right:3.5mm;text-align:justify}
.tg.e{border:0}.bi .pn small{font-size:8pt;font-weight:400;color:#777}
.al{font-family:AS,sans-serif;font-size:9pt;font-weight:700;color:var(--gold);position:absolute;right:-16mm;top:1.6mm;width:14mm;text-align:center;line-height:1.1}
.frame{position:absolute;inset:9mm;border:1pt solid var(--gl);outline:.5pt solid var(--gl);outline-offset:-2.2mm}
.cv{justify-content:center;align-items:center;text-align:center}
.cv .in{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center}
.cv .bsd{position:absolute;top:17mm;right:19mm;font-family:AS,sans-serif;font-size:9pt;color:var(--gold)}
.cv .t1{font-family:SZ,FR,serif;font-size:50pt;color:var(--navy);letter-spacing:1pt}
.orn{display:flex;align-items:center;gap:3mm;margin:9mm 0;color:var(--gold);font-size:9pt}
.orn:before,.orn:after{content:"";display:block;width:26mm;border-top:.6pt solid var(--gl)}
.cv .t2{font-family:SZ,FR,serif;font-size:32pt;color:var(--navy)}
.cv .t3{font-size:17pt;color:var(--gold);margin-top:3mm}
.cv .t4{font-size:16pt;font-weight:700;color:var(--navy)}
.cv .t5{font-size:12pt;margin-top:5mm;color:#333}
.cv .t6{font-size:10.5pt;margin-top:4mm;color:#555}
.mid .l{font-size:14pt;line-height:2.1;color:var(--navy)}
.mid .l b{font-weight:700}
.mid .em{font-size:15pt;font-weight:700;color:var(--gold);margin-top:10mm;direction:ltr}
.ded .h{font-family:SZ,FR,serif;font-size:26pt;color:var(--gold)}
.ded .s{font-size:16pt;color:var(--navy);margin-top:6mm}
.ded .ln{width:120mm;border-top:.7pt solid var(--gl);margin-top:17mm}
.ded .f{font-size:11pt;color:#555;margin-top:22mm}
.back .qm{font-family:SZ,serif;font-size:40pt;color:var(--gl);line-height:.6}
.back .q{font-size:15pt;line-height:2;text-align:justify;max-width:140mm;color:var(--navy)}
.back .s{margin-top:6mm;font-size:11.5pt;color:var(--gold)}
'''
for k,v in {'FRH4':FD%('hebrew','400'),'FRL4':FD%('latin','400'),'FRH7':FD%('hebrew','700'),'FRL7':FD%('latin','700'),'ASH4':FA%('hebrew','400'),'ASL4':FA%('latin','400'),'ASH7':FA%('hebrew','700'),'ASL7':FA%('latin','700'),'SUEZ':FS}.items(): css=css.replace(k,v)
# ---- chart of perek 36 (two full pages before the haftara)
_c=open('/home/claude/sp/vayishlach/chart/c.html',encoding='utf8').read()
_ccss=re.search(r'<style>(.*?)</style>',_c,re.S).group(1)
_out=[]
for _m in re.finditer(r'(@font-face\{[^}]*\})|([^{}@]+)\{([^}]*)\}',_ccss):
    if _m.group(1): _out.append(_m.group(1)); continue
    _sel=_m.group(2).strip()
    if _sel in ('*','body','.pg','.top','.ft') or _sel.startswith('@'): continue
    _out.append(','.join('.cz '+x.strip() for x in _sel.split(','))+'{'+_m.group(3)+'}')
CZCSS='\n'.join(_out)+'\n.cz{zoom:.955;font-family:FR,serif;color:#111}\n.cz *{box-sizing:border-box}\n.cz h1{margin-top:1mm}\n'
_pg=re.findall(r'<div class="pg[^"]*">(.*?)(?=<div class="pg|</body>)',_c,re.S)
CHART=[]
for _p in _pg:
    _p=re.sub(r'^<div class="top">.*?</div>','',_p,flags=re.S)
    _p=re.sub(r'<div class="ft">.*?</div>\s*</div>\s*$','',_p,flags=re.S)
    CHART.append(_p)

js='''
const U=%s;const HDR="תורה בבהירות · פרשת וישלח";
const root=document.getElementById('root');let page,body,notes,foot,pn=0,pend=[],CH='';
function newPage(){page=document.createElement('div');page.className='page';pn++;
 page.innerHTML='<div class="hdr"><span>'+HDR+'</span><span class="ch">'+CH+'</span></div><div class="body"></div><div class="sp"></div><div class="notes"></div><div class="foot"></div>';
 root.appendChild(page);body=page.querySelector('.body');notes=page.querySelector('.notes');foot=page.querySelector('.foot');foot.textContent='- '+pn+' -';pend=[];notes.style.display='none'}
function over(){const sp=page.querySelector('.sp');return sp.getBoundingClientRect().height<1.5|| page.scrollHeight>page.clientHeight+1}
function mk(u){const d=document.createElement('div');
 if(u.t=='h'){d.innerHTML=(u.first?'<div class="ttl"><div class="a">תורה בבהירות</div><div class="b">פרשת וישלח</div><div class="c">ביאור משולב על דרך הפשט · תרגום אונקלוס</div></div>':'')+'<h2>'+u.html+'</h2>'}
 else if(u.t=='intro'){d.className='intro';d.innerHTML=u.html}
 else{d.innerHTML='<div class="ps">'+(u.al?'<div class="al">'+u.al+'</div>':'')+'<div class="bi">'+u.bi+'</div><div class="tg'+(u.tg?'':' e')+'">'+u.tg+'</div></div>'}
 return d}
function note(n){const d=document.createElement('div');d.innerHTML='<b>'+n[0]+'</b> '+n[1];return d}
function addNotes(arr){const els=arr.map(note);els.forEach(e=>notes.appendChild(e));if(notes.children.length)notes.style.display='';return els}
function sync(){notes.style.display=notes.children.length?'':'none'}
function segs(u){const m=u.bi.match(/^(<span class="pn">.*?<\/span>)([\s\S]*)$/);return m?{pn:m[1],parts:m[2].split(/(?=<b>)/)}:{pn:'',parts:u.bi.split(/(?=<b>)/)}}
function notesOf(u,h){const ns=[...h.matchAll(/<sup>(\d+)<\/sup>/g)].map(x=>+x[1]);return u.notes.filter(n=>ns.includes(n[0]))}
function tryAdd(u){const d=mk(u);body.appendChild(d);const els=addNotes(u.notes);sync();return {d,els}}
function undo(r){r.d.remove();r.els.forEach(e=>e.remove());sync()}
function place(u){
 let r=tryAdd(u);
 if(!over()){pend=[];return}
 const onlyHeads=[...body.children].every(x=>x===r.d||pend.includes(x));
 undo(r);
 // try to split the pasuk at a segment boundary so the page fills up
 const S=segs(u);let k=0;
 if(S.parts.length>1){
   for(let i=1;i<S.parts.length;i++){const h=S.parts.slice(0,i).join('');const pu={t:'ps',bi:S.pn+h,tg:u.tg,al:u.al,notes:notesOf(u,h)};const t=tryAdd(pu);const ok=!over();undo(t);if(ok)k=i;else break}
 }
 if(k>0){
   const h=S.parts.slice(0,k).join('');tryAdd({t:'ps',bi:S.pn+h,tg:u.tg,al:u.al,notes:notesOf(u,h)});pend=[];
   const rest=S.parts.slice(k).join('');const pn2='';
   newPage();place({t:'ps',bi:pn2+rest,tg:'',al:'',notes:notesOf(u,rest),cont:true});return}
 if(!onlyHeads){const mv=pend.slice();mv.forEach(e=>e.remove());newPage();mv.forEach(e=>body.appendChild(e));pend=mv.slice();
   r=tryAdd(u); if(!over()){pend=[];return}
   undo(r); // still too big even on a fresh page: split there
   const S2=segs(u);let k2=0;
   for(let i=1;i<S2.parts.length;i++){const h=S2.parts.slice(0,i).join('');const t=tryAdd({t:'ps',bi:S2.pn+h,tg:u.tg,al:u.al,notes:notesOf(u,h)});const ok=!over();undo(t);if(ok)k2=i;else break}
   if(k2>0){const h=S2.parts.slice(0,k2).join('');tryAdd({t:'ps',bi:S2.pn+h,tg:u.tg,al:u.al,notes:notesOf(u,h)});pend=[];
     const rest=S2.parts.slice(k2).join('');const pn2='';newPage();place({t:'ps',bi:pn2+rest,tg:'',al:'',notes:notesOf(u,rest),cont:true});return}
 }
 // last resort: keep body, spill notes
 r=tryAdd(u);const spill=[];while(over()&&r.els.length){const e=r.els.pop();e.remove();spill.unshift(e)} sync();pend=[];
 while(spill.length){newPage();while(spill.length){const e=spill.shift();notes.appendChild(e);sync();if(over()){e.remove();spill.unshift(e);if(notes.children.length==0){notes.appendChild(spill.shift())}sync();break}}}
}
newPage();let first=true;
for(const u of U){
 if(u.t=='h'){ if(first){u.first=true;first=false} const nm=u.haf?'עובדיה · פרק א':u.html; if(u.haf){for(const h of CHART){CH='פרק לו · תולדות עשו';newPage();page.querySelector('.ch').textContent=CH;const d=document.createElement('div');d.className='cz';d.innerHTML=h;body.appendChild(d);pend=[]}} if(u.haf&&body.children.length){CH=nm;newPage()} const d=mk(u);body.appendChild(d);pend.push(d);
   if(over()&&body.children.length>1){d.remove();CH=nm;newPage();body.appendChild(d);pend.push(d)} CH=nm; if(!body.querySelector('.ps')) page.querySelector('.ch').textContent=CH; continue}
 if(u.t=='intro'){const d=mk(u);body.appendChild(d);pend.push(d);continue}
 place(u);
}
// spread small leftover space between the pesukim so pages look full
for(const p of document.querySelectorAll('.page')){const sp=p.querySelector('.sp');const b=p.querySelector('.body');if(!sp||!b)continue;const g=sp.getBoundingClientRect().height;const kids=[...b.children];if(g>4&&g<=190&&kids.length>1){const add=g/(kids.length);kids.forEach((k,i)=>{k.style.marginBottom=(add)+'px'})}}
document.title='P'+pn;
''' % json.dumps(units,ensure_ascii=False)
js='const CHART='+json.dumps(CHART,ensure_ascii=False)+';\n'+js
css=css+CZCSS
front='''<div class="page cv"><div class="frame"></div><div class="bsd">בס״ד</div><div class="in"><div class="t1">תורה בבהירות</div><div class="orn">◆</div><div class="t2">פרשת וישלח</div><div class="t3">עם ההפטרה</div><div class="orn">◆</div><div class="t4">ביאור משולב על דרך הפשט</div><div class="t5">עם תרגום, מקורות מן הראשונים והאחרונים, ופסוקים מן התנ״ך לביאור המילים</div><div class="t6">תרגום אונקלוס בנוסח מדויק, על פי ״מעט צרי״</div></div></div>
<div class="page cv mid"><div class="frame"></div><div class="in"><div class="l"><b>הערות ותיקונים</b> – נשמח לשמוע.<br><b>לקבלת הגיליון מדי שבוע במייל</b> – כתבו לנו.<br><b>להשתתפות בהוצאות ההדפסה וההפצה</b> – צרו קשר.</div><div class="em">eliezerkremer1@gmail.com</div></div></div>
<div class="page cv ded"><div class="frame"></div><div class="in"><div class="h">הגיליון מוקדש</div><div class="s">לעילוי נשמת / לרפואת / להצלחת</div><div class="ln"></div><div class="ln"></div><div class="orn">◆</div><div class="f">להקדשת גיליון – צרו קשר</div><div class="em" style="font-size:12pt;font-weight:700;color:var(--gold);direction:ltr;margin-top:2mm">eliezerkremer1@gmail.com</div></div></div>'''
back='<div class="page cv back"><div class="frame"></div><div class="in"><div class="qm">”</div><div class="q">%s</div><div class="s">הגר״א, אדרת אליהו, שמות כא, ו</div></div></div>'%GRA
open('body.html','w',encoding='utf8').write('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>'+css+'</style></head><body><div id="root"></div><script>'+js+'</script></body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sp/vayishlach/print/body.html');pg.wait_for_timeout(1500)
    n=int(pg.title()[1:]);print('content pages',n)
    inner=pg.inner_html('#root')
    total=3+n+1;pad=(-total)%4
    # content page numbers start after front matter: keep as printed
    full='<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+front+inner+'<div class="page"></div>'*pad+back+'</body></html>'
    open('full.html','w',encoding='utf8').write(full)
    pg.goto('file:///home/claude/sp/vayishlach/print/full.html');pg.wait_for_timeout(1200)
    pg.pdf(path='תורה בבהירות - וישלח.pdf',prefer_css_page_size=True,print_background=True)
    b.close();print('total',total+pad,'pad',pad)
