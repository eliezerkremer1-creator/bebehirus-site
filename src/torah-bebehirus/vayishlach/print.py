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
css='''
@font-face{font-family:FR;font-weight:400;src:url(file://%s),url(file://%s)}
@font-face{font-family:FR;font-weight:700;src:url(file://%s),url(file://%s)}
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box}
html{direction:rtl}body{margin:0;font-family:FR,serif;color:#000}
.page{width:148mm;height:210mm;padding:11mm 12mm 10mm 12mm;position:relative;break-after:page;overflow:hidden;display:flex;flex-direction:column}
.hdr{font-size:8pt;text-align:center;color:#333;border-bottom:.4pt solid #888;padding-bottom:1.2mm;margin-bottom:2.5mm;flex:none}
.body{flex:none}
.sp{flex:1}
.notes{flex:none;border-top:.5pt solid #000;padding-top:1.6mm;margin-top:2mm;column-count:2;column-gap:5mm;font-size:7.7pt;line-height:1.42;text-align:justify}
.notes div{orphans:2;widows:2;margin-bottom:.6mm}
.notes b{font-weight:700}
.notes .hs{display:block;font-size:7.3pt;color:#222;padding-right:2mm;border-right:.8pt solid #999;margin-top:.5mm}
.foot{flex:none;text-align:center;font-size:8pt;margin-top:1.5mm;color:#333}
h2{font-size:13pt;text-align:center;margin:2mm 0 2mm;font-weight:700}
h1{font-size:19pt;text-align:center;margin:1mm 0 1mm}
.intro{font-size:9.6pt;line-height:1.55;text-align:justify;margin:0 0 3mm;padding:2mm 3mm;border-right:1.4pt solid #666;background:#f4f4f4}
.ps{display:flex;gap:4mm;margin-bottom:2.2mm;position:relative}
.bi{flex:1;font-size:10.6pt;line-height:1.62;text-align:justify;min-width:0}
.bi b{font-weight:700}.bi .pn{font-weight:700;font-size:9pt;margin-left:1.5mm}
.bi sup{font-size:6.5pt;line-height:0;font-family:serif}
.tg{flex:none;width:31mm;font-size:8pt;line-height:1.5;color:#222;border-right:.4pt solid #999;padding-right:2.2mm}
.al{font-size:7.5pt;font-weight:700;text-align:right;margin:1mm 0 .6mm;letter-spacing:.3pt}
.cover{justify-content:center;align-items:center;text-align:center}
.cover .fr{border:1.2pt solid #000;outline:.4pt solid #000;outline-offset:1.6mm;width:100%%;height:100%%;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:10mm}
.cover .t1{font-size:34pt;font-weight:700;letter-spacing:1pt}
.cover .t2{font-size:22pt;font-weight:700;margin-top:9mm}
.cover .t3{font-size:14pt;margin-top:3mm}
.cover .t4{font-size:12pt;margin-top:14mm}
.cover .t5{font-size:9.5pt;margin-top:3mm;line-height:1.6;max-width:95mm}
.cover .orn{margin-top:8mm;letter-spacing:6pt;font-size:11pt}
.mid{justify-content:center;align-items:center;text-align:center;font-size:11pt;line-height:2}
.ded .box{border:.8pt solid #000;width:100%%;height:70mm;display:flex;align-items:flex-start;justify-content:center;padding-top:8mm;font-size:13pt}
.back .q{font-size:11.5pt;line-height:1.9;text-align:justify;max-width:100mm}
.back .s{margin-top:5mm;font-size:10pt}
''' % (FD%('hebrew','400'),FD%('latin','400'),FD%('hebrew','700'),FD%('latin','700'))
js='''
const U=%s;const HDR="תורה בבהירות · פרשת וישלח";
const root=document.getElementById('root');let page,body,notes,foot,pn=0,pend=[];
function newPage(){page=document.createElement('div');page.className='page';pn++;
 page.innerHTML='<div class="hdr">'+HDR+'</div><div class="body"></div><div class="sp"></div><div class="notes"></div><div class="foot"></div>';
 root.appendChild(page);body=page.querySelector('.body');notes=page.querySelector('.notes');foot=page.querySelector('.foot');foot.textContent=pn;pend=[];notes.style.display='none'}
function over(){const sp=page.querySelector('.sp');return sp.getBoundingClientRect().height<1.5|| page.scrollHeight>page.clientHeight+1}
function mk(u){const d=document.createElement('div');
 if(u.t=='h'){d.innerHTML=(u.first?'<h1>פרשת וישלח</h1>':'')+'<h2>'+u.html+'</h2>'}
 else if(u.t=='intro'){d.className='intro';d.innerHTML=u.html}
 else{d.innerHTML=(u.al?'<div class="al">'+u.al+'</div>':'')+'<div class="ps"><div class="bi">'+u.bi+'</div><div class="tg">'+u.tg+'</div></div>'}
 return d}
function note(n){const d=document.createElement('div');d.innerHTML='<b>'+n[0]+'</b> '+n[1];return d}
function addNotes(arr){const els=arr.map(note);els.forEach(e=>notes.appendChild(e));if(notes.children.length)notes.style.display='';return els}
newPage();let first=true;
for(const u of U){
 if(u.t=='h'){ if(first){u.first=true;first=false} if(u.haf&&body.children.length){newPage()} const d=mk(u);body.appendChild(d);pend.push(d);
   if(over()&&body.children.length>1){d.remove();newPage();body.appendChild(d);pend.push(d)} continue}
 if(u.t=='intro'){const d=mk(u);body.appendChild(d);pend.push(d);continue}
 let d=mk(u);body.appendChild(d);let els=addNotes(u.notes);
 if(over()){
   const onlyHeads=[...body.children].every(x=>x===d||pend.includes(x));
   if(!onlyHeads){ d.remove();els.forEach(e=>e.remove());if(!notes.children.length)notes.style.display='none';
     const mv=pend.slice();mv.forEach(e=>e.remove());newPage();mv.forEach(e=>{body.appendChild(e)});pend=mv.slice();
     body.appendChild(d);els=addNotes(u.notes)}
   if(over()){ // too big alone: spill notes to next page
     const spill=[];while(over()&&els.length){const e=els.pop();e.remove();spill.unshift(e)}
     if(!notes.children.length)notes.style.display='none';
     while(spill.length){newPage();while(spill.length){const e=spill.shift();notes.appendChild(e);notes.style.display='';if(over()){e.remove();spill.unshift(e);if(notes.children.length==0){notes.appendChild(spill.shift())}break}}}
   }
 }
 pend=[];
}
document.title='P'+pn;
''' % json.dumps(units,ensure_ascii=False)
front='''<div class="page cover"><div class="fr"><div class="t1">תורה בבהירות</div><div class="orn">◆ ◆ ◆</div><div class="t2">פרשת וישלח</div><div class="t3">עם ההפטרה</div><div class="t4">ביאור משולב על דרך הפשט</div><div class="t5">עם תרגום, מקורות מן הראשונים והאחרונים, ופסוקים מן התנ״ך לביאור המילים</div></div></div>
<div class="page mid"><div>תורה בבהירות<br>ביאור משולב על דרך הפשט<br><br>להערות ולהארות:<br><span dir="ltr">eliezerkremer1@gmail.com</span></div></div>
<div class="page mid ded"><div class="box">לעילוי נשמת</div></div>
<div class="page"></div>'''
back='<div class="page mid back"><div><div class="q">%s</div><div class="s">הגר״א, אדרת אליהו, שמות כא, ו</div></div></div>'%GRA
open('body.html','w',encoding='utf8').write('<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>'+css+'</style></head><body><div id="root"></div><script>'+js+'</script></body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('file:///home/claude/sp/vayishlach/print/body.html');pg.wait_for_timeout(1500)
    n=int(pg.title()[1:]);print('content pages',n)
    inner=pg.inner_html('#root')
    total=4+n+1;pad=(-total)%4
    # content page numbers start after front matter: keep as printed
    full='<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+front+inner+'<div class="page"></div>'*pad+back+'</body></html>'
    open('full.html','w',encoding='utf8').write(full)
    pg.goto('file:///home/claude/sp/vayishlach/print/full.html');pg.wait_for_timeout(1200)
    pg.pdf(path='תורה בבהירות - וישלח.pdf',prefer_css_page_size=True,print_background=True)
    b.close();print('total',total+pad,'pad',pad)
