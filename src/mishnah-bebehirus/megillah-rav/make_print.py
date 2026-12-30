# -*- coding: utf-8 -*-
# משנה בבהירות – עימוד ההדפסה: בכל עמוד המשניות עם הביאור למעלה, והרע"ב שלהן למטה בשני טורים
# (כמו הערות בספר). העמודים מתמלאים: רע"ב שלא נכנס ממשיך בתחתית העמוד הבא.
# Usage: python3 make_print.py   (reads index.html, writes print.html; then Chrome prints it to PDF)
import io, re, sys
P = int(sys.argv[1]) if len(sys.argv) > 1 else 1      # which perek to lay out
ZOOM = sys.argv[2] if len(sys.argv) > 2 else '1'   # optional: a slightly smaller size (e.g. 0.98) when the last page would hold only a few lines
PN = ['א', 'ב', 'ג', 'ד'][P - 1]
LAST = 4                                               # the chazara chart comes after the last perek of the masechta (for now: the last perek that is ready)
s = io.open('index.html', encoding='utf8').read()
HEB = ['א','ב','ג','ד','ה','ו','ז','ח','ט','י','יא']
items = []
pk = re.findall(r'<p class="pk" data-m="[^"]*">(.*?)</p>', re.search(r'<section class="x" id="p%d-psk">(.*?)</section>' % P, s, re.S).group(1), re.S)
for i, x in enumerate(pk):   # פסוקי הפרק: one small block per mishnah, so they can flow from page to page
    items.append('<div class="it"><div class="mm">%s<p class="pk">%s</p></div><div class="rr"></div></div>' % ('<h2 class="ph">פסוקי הפרק</h2>' if i == 0 else '', x))
items.append('<div class="it"><div class="mm"><div class="sep"></div></div><div class="rr"></div></div>')
NM = len(re.findall(r'<section class="m" id="p%d-m\d+">' % P, s))
for k in range(1, NM + 1):
    sec = re.search(r'<section class="m" id="p%d-m%d">(.*?)</section>' % (P, k), s, re.S).group(1)
    guf = re.search(r'<p class="guf">(.*?)</p>', sec, re.S).group(1)
    rav = re.findall(r'<p class="rv">(.*?)</p>', sec, re.S)
    rtx = re.search(r'<p class="rt">(.*?)</p>', sec, re.S).group(1)
    g = '<div class="mm"><p class="guf"><span class="num">משנה %s.</span> %s</p><p class="rt">%s</p></div>' % (HEB[k-1], guf, rtx)
    r = ''.join('<p class="rv" data-m="'+HEB[k-1]+'">%s%s</p>' % ('<span class="mk">%s</span> ' % HEB[k-1] if i == 0 else '', p) for i, p in enumerate(rav))
    items.append('<div class="it">%s<div class="rr">%s</div></div>' % (g, r))
tails = []
for xid in ['p%d-rtp' % P] + (['rtm', 'chz'] if P == LAST else []):
    x = re.search(r'<section class="x" id="%s">(.*?)</section>' % xid, s, re.S).group(1)
    tails.append('<div class="tail xx">%s</div>' % x)
fonts = re.search(r'(@font-face.*?)\n:root', s, re.S).group(1)
html = u'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>משנה בבהירות – מגילה פרק PEREKNAME</title><style>
%s
@page{size:A4;margin:14mm 15mm}
*{box-sizing:border-box}
body{margin:0;font-family:"David Libre",serif;color:#000;direction:rtl}
#src{position:absolute;visibility:hidden;width:180mm}
.page{width:180mm;height:268mm;display:flex;flex-direction:column;break-after:page;overflow:visible}
.page.last{height:auto;break-after:auto}
.hd{text-align:center;border-bottom:1pt solid #000;padding-bottom:2mm;margin-bottom:2mm}
.hd .bsd{font-size:8pt;text-align:left;color:#444}
.hd h1{font-family:"Frank Ruhl Libre",serif;font-size:24pt;margin:0;font-weight:700}
.hd .sub{font-family:"Frank Ruhl Libre",serif;font-size:13pt}
.hd .lg{font-size:8.6pt;color:#444;margin-top:1.5mm}
.rh{font-family:"Frank Ruhl Libre",serif;font-size:9pt;color:#444;display:flex;justify-content:space-between;border-bottom:.6pt solid #777;padding-bottom:1mm;margin-bottom:2mm}
.top{flex:0 0 auto;padding-right:.5mm}
.sp{flex:1 1 auto}
.bot{flex:0 0 auto;border-top:1pt solid #000;padding-top:1.8mm;column-count:2;column-gap:7mm;column-rule:.5pt solid #999}
.guf{margin:0 0 2.2mm;text-align:justify;line-height:1.58}
.guf b{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:700;font-size:15pt}
.guf .g{font-size:11.5pt}
.guf{margin-bottom:.6mm}
.rt{margin:0 0 2.6mm;font-family:"Frank Ruhl Libre",serif;font-size:10pt;letter-spacing:.05em;line-height:1.5;text-align:justify}
.rtl{font-size:7.2pt;letter-spacing:0;color:#444;border:.5pt solid #777;padding:0 1.2mm;margin-left:1mm}
.rtn{font-weight:700;border:.5pt solid #000;padding:0 1mm;letter-spacing:0;font-size:8.2pt}
.xx{border-top:1.2pt double #777;padding-top:1.5mm;margin-top:2mm;flex:0 0 auto}
.xx .rt{font-size:9.2pt;line-height:1.42;letter-spacing:.03em;margin-bottom:0}
.xx h2{font-family:"Frank Ruhl Libre",serif;font-size:12pt;margin:0 0 1mm}
.mam{text-align:center;font-family:"Frank Ruhl Libre",serif;font-size:14pt;font-weight:700;margin:1mm 0 3mm}
.mam .src{font-weight:400;font-size:9pt;color:#444}
.grid{display:grid;grid-template-columns:repeat(17,1fr);gap:1mm}
.grid .c{border:.6pt solid #000;height:9.4mm;font-size:6pt;color:#555;padding:.3mm .6mm}
.ph{font-family:"Frank Ruhl Libre",serif;font-size:12pt;margin:0 0 1mm}
.pk{margin:0 0 1.6mm;text-align:justify;line-height:1.72;font-size:10.5pt}
.ps{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:500;font-size:11.5pt}
.pl{font-weight:700;font-size:9.5pt}
.pn{font-size:7pt;color:#555}
.pk .src{font-size:8pt;color:#444}
.sep{border-top:1.2pt double #777;margin:1.5mm 0 2.5mm}
.num{font-family:"Frank Ruhl Libre",serif;font-weight:700;font-size:10.5pt;color:#444}
.rv{margin:0 0 .8mm;text-align:justify;font-size:9.8pt;line-height:1.4}
.rv.cut{text-align-last:justify;margin-bottom:0}
.mk{font-family:"Frank Ruhl Libre",serif;font-weight:700;font-size:9pt;border:.5pt solid #000;padding:0 1.2mm;margin-left:.8mm}
.mk.ct{font-weight:400;font-size:8.2pt}
.dh{font-family:"Frank Ruhl Libre",serif;font-weight:700}
.dk{font-weight:700}
.lt{color:#4a4a4a}

.top,.bot,.tail{zoom:ZOOMVAL}
</style></head><body>
<div id="src">%s</div>
<div id="out"></div>
<script>
(async function(){
 await document.fonts.ready;
 for (const f of ['500 11pt "Keter YG"','700 15pt "Keter YG"','400 11pt "David Libre"','700 11pt "David Libre"','700 11pt "Frank Ruhl Libre"']) { try{ await document.fonts.load(f,'אבג'); }catch(e){} }
 const out=document.getElementById('out'), its=[...document.querySelectorAll('#src .it')];
 const HEAD='<div class="hd"><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">מסכת מגילה · פרק PEREKNAME</div><div class="lg">למעלה המשנה עם ביאור משולב מדברי רבי עובדיה מברטנורא; למטה פירושו במלואו: <b>באות כהה</b> – פירוש דברי המשנה עצמה, באות בהירה – הטעמים, המקורות והדינים שנוספו מן הגמרא.</div></div>';
 let carry=[], i=0, n=0, pages=[];
 function newPage(){ n++; const p=document.createElement('div'); p.className='page';
  p.innerHTML=(n==1?HEAD:'<div class="rh"><span>משנה בבהירות</span><span>מגילה · פרק PEREKNAME</span></div>')+'<div class="top"></div><div class="sp"></div><div class="bot"></div>';
  out.appendChild(p); pages.push(p); return p; }
 function over(p){ const H=p.clientHeight; let h=0; for(const c of p.children){ if(!c.classList.contains('sp')) h+=c.getBoundingClientRect().height + (parseFloat(getComputedStyle(c).marginBottom)||0); } return h>H-1; }
 function points(par){ const w=document.createTreeWalker(par,NodeFilter.SHOW_TEXT), pts=[]; let t; while(t=w.nextNode()){ for(let j=0;j<t.data.length;j++) if(t.data[j]==' ') pts.push([t,j]); } return pts; }
 function splitAt(par,k){ const pts=points(par); const r=document.createRange(); r.setStart(par,0); r.setEnd(pts[k][0],pts[k][1]); const a=par.cloneNode(false); a.appendChild(r.extractContents()); a.classList.add('cut'); return a; }
 function tryPara(p,bot,par){ // returns true if whole paragraph placed; else places the largest prefix (if any) and leaves the rest in par
  bot.appendChild(par); if(!over(p)) return true; bot.removeChild(par);
  const N=points(par).length; let lo=0, hi=N-1, best=-1;
  while(lo<=hi){ const mid=(lo+hi)>>1; const c=par.cloneNode(true); const a=splitAt(c,mid); bot.appendChild(a); const ok=!over(p); bot.removeChild(a); if(ok){best=mid;lo=mid+1}else hi=mid-1; }
  if(best>=12){ const a=splitAt(par,best); bot.appendChild(a); const mk=par.querySelector('.mk'); }
  return false; }
 // The pages are filled like a sefer with notes: the Mishnah text flows on top from page to page (a mishnah may continue on the next page),
 // and the Rav of the mishnayos on the page fills the bottom; what does not fit continues at the bottom of the next page.
 const q=[];
 for(const it of its){ const kids=[...it.querySelector('.mm').children], rr=[...it.querySelectorAll('.rr > .rv')];
  kids.forEach((el,j)=>q.push({el, split: el.tagName=='P' && !el.classList.contains('rt'), rav: (j==kids.length-1 && rr.length)? rr : null})); }
 let guard=0;
 while((q.length || carry.length) && guard++<200){
  const p=newPage(), top=p.querySelector('.top'), bot=p.querySelector('.bot'); let full=false;
  function placeTop(u){
   top.appendChild(u.el); if(!over(p)) return 'all'; top.removeChild(u.el);
   if(!top.children.length && !bot.children.length && !u.split){ top.appendChild(u.el); return 'all'; }
   if(!u.split) return 'none';
   const N=points(u.el).length; let lo=0, hi=N-1, best=-1;
   while(lo<=hi){ const mid=(lo+hi)>>1; const c=u.el.cloneNode(true); const a=splitAt(c,mid); top.appendChild(a); const ok=!over(p); top.removeChild(a); if(ok){best=mid;lo=mid+1}else hi=mid-1; }
   if(best>=10 && N-best>=5){ top.appendChild(splitAt(u.el,best)); u.cont=true; return 'part'; }
   return 'none'; }
  function flush(){ while(carry.length){ if(tryPara(p,bot,carry[0])) carry.shift(); else return false; } return true; }
  if(q.length && q[0].cont){ const u=q[0], r=placeTop(u); if(r=='all'){ q.shift(); if(u.rav) carry.push(...u.rav); } else full=true; }
  if(carry.length && !carry[0].querySelector('.mk')){ const m=document.createElement('span'); m.className='mk ct'; m.textContent='המשך משנה '+carry[0].dataset.m; carry[0].insertBefore(document.createTextNode(' '),carry[0].firstChild); carry[0].insertBefore(m,carry[0].firstChild); }
  if(!full && !flush()) full=true;
  while(!full && q.length){
   const u=q[0], r=placeTop(u);
   if(r=='all'){ q.shift(); if(u.rav){ carry.push(...u.rav); if(!flush()) full=true; } }
   else full=true;
  }
  if(!bot.children.length) bot.style.display='none';
 }
 // after the last Rav: the rashei teivos of the whole perek, then the chazara chart; each goes under the Rav if it fits, else on a new page
 pages[pages.length-1].querySelector('.sp').style.display='none';   // the last page of the perek is not stretched: the Rav comes right under the Mishnah
 for(const t of [...document.querySelectorAll('#tails .tail')]){
  let pg=pages[pages.length-1]; pg.appendChild(t);
  if(over(pg)){ pg.removeChild(t); pg=newPage(); pg.querySelector('.bot').style.display='none'; pg.querySelector('.sp').style.display='none'; pg.appendChild(t); }
 }
 const last=pages[pages.length-1]; last.classList.add('last');
 document.getElementById('src').remove(); document.title='ready';
})();
</script></body></html>''' % (fonts, '\n'.join(items) + '<div id="tails">' + ''.join(tails) + '</div>')
io.open('print-p%d.html' % P, 'w', encoding='utf8').write(html.replace('PEREKNAME', PN).replace('ZOOMVAL', ZOOM))
print('ok')
