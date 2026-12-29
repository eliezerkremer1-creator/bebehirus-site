import re,json,html
SRC='/home/claude/sh/src.txt'
FD='/home/claude/vy/package/files/frank-ruhl-libre-%s-%s-normal.woff2'
L=open(SRC,encoding='utf8').read().split('\n')
units=[{'t':'h','html':'פרק א','haf':False}];cnt={};ch=1;cur=None
def flush():
    global cur
    if cur: units.append(cur)
    cur=None
def addnotes(v):
    def rep(m):
        cnt[ch]=cnt.get(ch,0)+1
        t=re.sub(r'\{\{(.*?)\}\}',r'<span class="hs">\1</span>',m.group(1))
        cur['notes'].append([cnt[ch],t]);return '<sup>%d</sup>'%cnt[ch]
    return re.sub(r'\[\[(.*?)\]\]',rep,v)
for l in L:
    if not l.strip(): continue
    if l.startswith('#C|'):
        flush();_,num,title=l.split('|');ch=int(num)
        units.append({'t':'h','html':title,'haf':ch==7});continue
    if l.startswith('H:'):
        flush();units.append({'t':'intro','html':l[2:]});continue
    if l.startswith('@'):
        flush();pid,let,ali=l[1:].split('|')
        cur={'t':'ps','bi':'<span class="pn">%s</span>'%let,'tg':'','al':ali,'notes':[],'n':0};continue
    k,v=l[:2],l[2:]
    if k=='B:': cur['bi']+=(' ' if cur['n'] else '')+'<b>'+v+'</b>';cur['n']+=1
    elif k=='E:':
        v=v.replace('‹','').replace('›','')
        bare=not re.sub(r'\[\[(.*?)\]\]','',v).strip()
        v=addnotes(v);cur['bi']+= v if bare else ' – '+v;cur['n']+=1
    elif k=='P:': cur['bi']+=v
    elif k=='T:': cur['tg']=v
flush()
for u in units: u.pop('n',None)
GRA='פשטא דקרא גם המזוזה כשרה, אבל הלכה עוקרת את המקרא, וכן ברובה של פרשה זו, וכן בכמה פרשיות שבתורה, והן מגדולת תורתינו שבעל פה שהיא הלכה למשה מסיני, והיא מתהפכת כחומר חותם… על כן צריך שידע פשוטו של תורה, שידע החותם.'
FA='/home/claude/tov/dl/x_fontsource-assistant-5.3.1.tgz/package/files/assistant-%s-%s-normal.woff2'
FS='/home/claude/tov/dl/x_fontsource-suez-one-5.3.1.tgz/package/files/suez-one-hebrew-400-normal.woff2'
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
js='''
const U=%s;const HDR="תורה בבהירות · פרשת שמות";
const root=document.getElementById('root');let page,body,notes,foot,pn=0,pend=[],CH='';
function newPage(){page=document.createElement('div');page.className='page';pn++;
 page.innerHTML='<div class="hdr"><span>'+HDR+'</span><span class="ch">'+CH+'</span></div><div class="body"></div><div class="sp"></div><div class="notes"></div><div class="foot"></div>';
 root.appendChild(page);body=page.querySelector('.body');notes=page.querySelector('.notes');foot=page.querySelector('.foot');foot.textContent='- '+pn+' -';pend=[];notes.style.display='none'}
function over(){const sp=page.querySelector('.sp');return sp.getBoundingClientRect().height<1.5|| page.scrollHeight>page.clientHeight+1}
function mk(u){const d=document.createElement('div');
 if(u.t=='h'){d.innerHTML=(u.first?'<div class="ttl"><div class="a">תורה בבהירות</div><div class="b">פרשת שמות</div><div class="c">ביאור משולב על דרך הפשט · תרגום אונקלוס</div></div>':'')+'<h2>'+u.html+'</h2>'}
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
 if(u.t=='h'){ if(first){u.first=true;first=false} const nm=u.html; if(u.haf&&body.children.length){CH=nm;newPage()} const d=mk(u);body.appendChild(d);pend.push(d);
   if(over()&&body.children.length>1){d.remove();CH=nm;newPage();body.appendChild(d);pend.push(d)} CH=nm; if(!body.querySelector('.ps')) page.querySelector('.ch').textContent=CH; continue}
 if(u.t=='intro'){const d=mk(u);body.appendChild(d);pend.push(d);continue}
 place(u);
}
// spread small leftover space between the pesukim so pages look full
for(const p of document.querySelectorAll('.page')){const sp=p.querySelector('.sp');const b=p.querySelector('.body');if(!sp||!b)continue;const g=sp.getBoundingClientRect().height;const kids=[...b.children];if(g>4&&g<=190&&kids.length>1){const add=g/(kids.length);kids.forEach((k,i)=>{k.style.marginBottom=(add)+'px'})}}
document.title='P'+pn;
''' % json.dumps(units,ensure_ascii=False)
front='''<div class="page cv"><div class="frame"></div><div class="bsd">בס״ד</div><div class="in"><div class="t1">תורה בבהירות</div><div class="orn">◆</div><div class="t2">פרשת שמות</div><div class="t3">עם ההפטרה</div><div class="orn">◆</div><div class="t4">ביאור משולב על דרך הפשט</div><div class="t5">עם תרגום, מקורות מן הראשונים והאחרונים, ופסוקים מן התנ״ך לביאור המילים</div><div class="t6">תרגום אונקלוס בנוסח מדויק, על פי ״מעט צרי״ · תרגום יונתן להפטרה</div></div></div>
<div class="page cv mid"><div class="frame"></div><div class="in"><div class="l"><b>הערות ותיקונים</b> – נשמח לשמוע.<br><b>לקבלת הגיליון מדי שבוע במייל</b> – כתבו לנו.<br><b>להשתתפות בהוצאות ההדפסה וההפצה</b> – צרו קשר.</div><div class="em">bebehirus@gmail.com</div></div></div>
<div class="page cv ded"><div class="frame"></div><div class="in"><div class="h">הגיליון מוקדש</div><div class="s">לעילוי נשמת / לרפואת / להצלחת</div><div class="ln"></div><div class="ln"></div><div class="orn">◆</div><div class="f">להקדשת גיליון – צרו קשר</div><div class="em" style="font-size:12pt;font-weight:700;color:var(--gold);direction:ltr;margin-top:2mm">bebehirus@gmail.com</div></div></div>'''
back='<div class="page cv back"><div class="frame"></div><div class="in"><div class="qm">”</div><div class="q">%s</div><div class="s">הגר״א, אדרת אליהו, שמות כא, ו</div></div></div>'%GRA
open('/home/claude/sh/print/body.html','w',encoding='utf8').write('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>'+css+'</style></head><body><div id="root"></div><script>'+js+'</script></body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sh/print/body.html');pg.wait_for_timeout(1500)
    n=int(pg.title()[1:]);print('content pages',n)
    inner=pg.inner_html('#root')
    total=3+n+1;pad=0
    # content page numbers start after front matter: keep as printed
    full='<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+front+inner+'<div class="page"></div>'*pad+back+'</body></html>'
    open('/home/claude/sh/print/full.html','w',encoding='utf8').write(full)
    pg.goto('file:///home/claude/sh/print/full.html');pg.wait_for_timeout(1200)
    pg.pdf(path='/mnt/user-data/outputs/תורה בבהירות - שמות.pdf',prefer_css_page_size=True,print_background=True)
    b.close();print('total',total+pad,'pad',pad)
