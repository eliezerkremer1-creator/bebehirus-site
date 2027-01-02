# -*- coding: utf-8 -*-
# משנה בבהירות – עימוד ההדפסה: בכל עמוד המשניות עם הביאור למעלה, והרע"ב שלהן למטה בשני טורים
# (כמו הערות בספר). העמודים מתמלאים: רע"ב שלא נכנס ממשיך בתחתית העמוד הבא.
# Usage: python3 make_print.py   (reads index.html, writes print.html; then Chrome prints it to PDF)
import io, re, sys
SLUG, P = sys.argv[1], int(sys.argv[2])      # which perek to lay out
ZOOM = sys.argv[3] if len(sys.argv) > 3 else '0.95'   # optional: a slightly smaller size (e.g. 0.98) when the last page would hold only a few lines
import os
TOS = SLUG.startswith('tosefta-')      # תוספתא: 'הלכה' במקום 'משנה', מקורות במקום הרע"ב, בלי ראשי תיבות
UNIT = u'הלכה' if TOS else u'משנה'
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), SLUG, '')
def gem(n):
    if n in (15, 16): return u'ט' + (u'ו' if n == 15 else u'ז')
    return ([''] + list(u'יכלמ'))[n // 10] + ([''] + list(u'אבגדהוזחט'))[n % 10]
PN = gem(P)
s = io.open(OUT + 'index.html', encoding='utf8').read()
TITLE = re.search(u'<title>.*?מסכת (.*?)</title>', s).group(1)
LAST = max(int(x) for x in re.findall(r'id="p(\d+)"', s))    # the chazara chart comes after the last perek
HEB = [gem(n) for n in range(1, 50)]
items = []
_ps = re.search(r'<section class="x" id="p%d-psk">(.*?)</section>' % P, s, re.S)
pk = re.findall(r'<p class="pk" data-m="[^"]*">(.*?)</p>', _ps.group(1), re.S) if _ps else []
for i, x in enumerate(pk):   # פסוקי הפרק: one small block per mishnah, so they can flow from page to page
    items.append('<div class="it"><div class="mm">%s<p class="pk">%s</p></div><div class="rr"></div></div>' % ('<h2 class="ph">פסוקי הפרק</h2>' if i == 0 else '', x))
if pk: items.append(u'<div class="it"><div class="mm"><div class="sep"></div><h2 class="pt">%s</h2></div><div class="rr"></div></div>' % ((u'תוספתא · פרק %s' if TOS else u'פרק %s') % PN))   # כותרת הפרק אחרי הפסוקים, רק בתחילת הפרק
NM = len(re.findall(r'<section class="m" id="p%d-m\d+">' % P, s))
for k in range(1, NM + 1):
    sec = re.search(r'<section class="m" id="p%d-m%d">(.*?)</section>' % (P, k), s, re.S).group(1)
    guf = re.search(r'<p class="guf">(.*?)</p>', sec, re.S).group(1)
    rav = [(u'<span class="hg"><span class="mk">%s</span> ' % HEB[k-1] + re.sub(r'^<b class="dh">.*?</b>\s*', '', x) + u'</span>') if c.strip() == 'nus' else x for c, x in re.findall(r'<p class="rv([^"]*)">(.*?)</p>', sec, re.S)]
    _rt = re.search(r'<p class="rt">(.*?)</p>', sec, re.S); rtx = _rt.group(1) if _rt else ''
    _v = re.search(r'<h2>[^<]*(<span class="mq">.*?</span>)', sec); _v = ' ' + _v.group(1).replace(u'בדפוס וילנא: ', u'וילנא ') if _v else ''
    g = '<div class="mm"><p class="guf"><span class="num">%s %s.</span>%s %s</p>%s</div>' % (UNIT, HEB[k-1], _v, guf, '<p class="rt">%s</p>' % rtx if rtx else '')
    r = ''.join('<p class="rv" data-m="'+HEB[k-1]+'">%s%s</p>' % ('<span class="mk">%s</span> ' % HEB[k-1] if i == 0 and 'class="hg"' not in p else '', p) for i, p in enumerate(rav))
    items.append('<div class="it">%s<div class="rr">%s</div></div>' % (g, r))
tails = []
for xid in ['p%d-rtp' % P] + (['rtm', 'chz'] if P == LAST else []):
    x = re.search(r'<section class="x" id="%s">(.*?)</section>' % xid, s, re.S)
    if not x: continue
    x = x.group(1)
    tails.append('<div class="tail xx">%s</div>' % x)
fonts = re.search(r'(@font-face.*?)\n:root', s, re.S).group(1)
html = u'''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>משנה בבהירות – MASECHTA פרק PEREKNAME</title><style>
%s
@page{size:A4;margin:14mm 11mm}
*{box-sizing:border-box}
body{margin:0;font-family:"David Libre",serif;color:#000;direction:rtl}
#src{position:absolute;visibility:hidden;width:180mm}
.page{--s:1;width:188mm;padding:0 4mm;height:268mm;display:flex;flex-direction:column;break-after:page;overflow:visible}
.page.last{height:auto;break-after:auto}
.hd{text-align:center;border-bottom:1pt solid #000;padding-bottom:2mm;margin-bottom:2mm}
.hd .bsd{font-size:8pt;text-align:left;color:#444}
.hd h1{font-family:"Frank Ruhl Libre",serif;font-size:24pt;margin:0;font-weight:700}
.hd .sub{font-family:"Frank Ruhl Libre",serif;font-size:13pt}
.hd .lg{display:none}
.rh{font-family:"Frank Ruhl Libre",serif;font-size:9pt;color:#444;display:flex;justify-content:space-between;border-bottom:.6pt solid #777;padding-bottom:1mm;margin-bottom:2mm}
.top{flex:0 0 auto;padding:0 .5mm}
.sp{flex:1 1 auto}
.bot{flex:0 0 auto;border-top:1pt solid #000;padding:1.8mm .5mm 0;column-count:2;column-gap:7mm;column-rule:.5pt solid #999}
.guf{margin:0 0 2.2mm;text-align:justify;line-height:calc(1.58*var(--s))}
.guf b{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:700;font-size:15pt}
.guf .g{font-size:11.5pt}
.guf{margin-bottom:.6mm}
.rt{margin:0 0 2.6mm;font-family:"Frank Ruhl Libre",serif;font-size:10pt;letter-spacing:.05em;line-height:1.5;text-align:justify}
.rtl{font-size:7.2pt;letter-spacing:0;color:#444;border:.6pt solid #777;padding:0 1.2mm;margin:0 .4mm 0 1mm}
.rtn{font-weight:700;border:.6pt solid #000;padding:0 1mm;margin-right:.4mm;letter-spacing:0;font-size:8.2pt}
.xx{border-top:1.2pt double #777;padding-top:1.5mm;margin-top:2mm;flex:0 0 auto}
.xx .rt{font-size:9.2pt;line-height:1.42;letter-spacing:.03em;margin-bottom:0}
.xx h2{font-family:"Frank Ruhl Libre",serif;font-size:12pt;margin:0 0 1mm}
.mam{text-align:center;font-family:"Frank Ruhl Libre",serif;font-size:14pt;font-weight:700;margin:1mm 0 3mm}
.mam .src{font-weight:400;font-size:9pt;color:#444}
.grid{display:grid;grid-template-columns:repeat(17,1fr);gap:1mm}
.grid .c{border:.6pt solid #000;height:9.4mm;font-size:6pt;color:#555;padding:.3mm .6mm}
.ph{font-family:"Frank Ruhl Libre",serif;font-size:12pt;margin:0 0 1mm}
.pk{margin:0 0 1.6mm;text-align:justify;line-height:calc(1.72*var(--s));font-size:10.5pt}
.pks{column-count:2;column-gap:7mm;column-rule:.5pt solid #999;margin-bottom:1mm}
.pks .pk{orphans:2;widows:2}
.ps{font-family:"Keter YG","Frank Ruhl Libre",serif;font-weight:500;font-size:11.5pt}
.pl{font-weight:700;font-size:9.5pt}
.pn{font-size:7pt;color:#555}
.pk .src{font-size:8pt;color:#444}
.sep{border-top:1.2pt double #777;margin:1.5mm 0 2.5mm}
.sfk{background:#ffe96b;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sq{font-family:"Frank Ruhl Libre",serif;font-size:8pt;font-weight:700;border:.8pt solid #000;border-radius:3mm;padding:0 1.4mm;margin:0 .8mm;background:#ffe96b;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pt{font-family:"Frank Ruhl Libre",serif;font-size:14pt;font-weight:700;text-align:center;margin:0 0 2.5mm}
.num{font-family:"Frank Ruhl Libre",serif;font-weight:700;font-size:10.5pt;color:#444}
.rv{margin:0 0 .8mm;text-align:justify;font-size:9.8pt;line-height:calc(1.4*var(--s))}
.rv.cut{text-align-last:justify;margin-bottom:0}
.mk{font-family:"Frank Ruhl Libre",serif;font-weight:700;font-size:9pt;border:.6pt solid #000;padding:0 1.2mm;margin:0 .4mm 0 .8mm}
.mk.ct{font-weight:400;font-size:8.2pt}
.dh{font-family:"Frank Ruhl Libre",serif;font-weight:700}
.dk{font-weight:700}
.lt{color:#4a4a4a}

.bot2{flex:0 0 auto;border-top:1pt solid #000;margin-top:1.5mm;padding:1.2mm .5mm 0;column-count:2;column-gap:7mm;column-rule:.5pt solid #999}
.bot2:not(:has(.rv)){display:none}
.b2h{column-span:all;font-family:"Frank Ruhl Libre",serif;font-weight:700;font-size:9pt;margin-bottom:.8mm}
.top,.bot,.bot2,.tail{zoom:ZOOMVAL}
</style></head><body>
<div id="src">%s</div>
<div id="out"></div>
<script>
(async function(){
 await document.fonts.ready;
 for (const f of ['500 11pt "Keter YG"','700 15pt "Keter YG"','400 11pt "David Libre"','700 11pt "David Libre"','700 11pt "Frank Ruhl Libre"']) { try{ await document.fonts.load(f,'אבג'); }catch(e){} }
 const out=document.getElementById('out'), its=[...document.querySelectorAll('#src .it')];
 const HEAD='<div class="hd"><div class="bsd">בס״ד</div><h1>משנה בבהירות</h1><div class="sub">מסכת MASECHTA · פרק PEREKNAME</div><div class="lg">למעלה המשנה עם ביאור משולב מדברי רבי עובדיה מברטנורא; למטה פירושו במלואו: <b>באות כהה</b> – פירוש דברי המשנה עצמה, באות בהירה – הטעמים, המקורות והדינים שנוספו מן הגמרא.</div></div>';
 let carry=[], i=0, n=0, pages=[];
 function newPage(){ n++; const p=document.createElement('div'); p.className='page';
  p.innerHTML=(n==1?HEAD:'<div class="rh"><span>משנה בבהירות</span><span>MASECHTA · פרק PEREKNAME</span></div>')+'<div class="top"></div><div class="sp"></div><div class="bot"></div><div class="bot2"><div class="b2h">שינויים מנוסח וילנא</div></div>';
  out.appendChild(p); pages.push(p); return p; }
 function over(p,safe){ const H=p.clientHeight; let h=0; for(const c of p.children){ if(!c.classList.contains('sp')) h+=c.getBoundingClientRect().height + (parseFloat(getComputedStyle(c).marginBottom)||0); } return h>H-1-(safe||0); }
 function points(par){ const w=document.createTreeWalker(par,NodeFilter.SHOW_TEXT), pts=[]; let t; while(t=w.nextNode()){ for(let j=0;j<t.data.length;j++) if(t.data[j]==' ') pts.push([t,j]); } return pts; }
 function splitAt(par,k){ const pts=points(par); const r=document.createRange(); r.setStart(par,0); r.setEnd(pts[k][0],pts[k][1]); const a=par.cloneNode(false); a.appendChild(r.extractContents()); a.classList.add('cut'); return a; }
 function tryPara(p,bot,par){ // returns true if whole paragraph placed; else places the largest prefix (if any) and leaves the rest in par
  bot.appendChild(par); if(!over(p)) return true; bot.removeChild(par);
  const N=points(par).length; let lo=0, hi=N-1, best=-1;
  while(lo<=hi){ const mid=(lo+hi)>>1; const c=par.cloneNode(true); const a=splitAt(c,mid); bot.appendChild(a); const ok=!over(p); bot.removeChild(a); if(ok){best=mid;lo=mid+1}else hi=mid-1; }
  if(best>=12){ const a=splitAt(par,best); bot.appendChild(a); const mk=par.querySelector('.mk'); }
  return false; }
 // The Rav of a mishnah always stands on the same page as the mishnah (Eliezer: "it bothers me that the Bartenura is not in its place").
 // A mishnah is put on a page (1) whole with its whole Rav; (2) whole, with at least 40 percent of its Rav, which then goes on at the bottom of the next page;
 // (3) mishnah and Rav both divided, in the same proportion; otherwise it starts on the next page, and the lines of this page are spread to fill it.
 const q=its.map(it=>({els:[...it.querySelector('.mm').children], rr:[...it.querySelectorAll('.rr > .rv')], k:null})).map(o=>{ if(o.rr.length) o.k=o.rr[0].dataset.m; return o; });
 const cnt=a=>a.reduce((s,x)=>s+points(x).length+1,0), cl=a=>a.map(x=>x.cloneNode(true));
 function cutAt(list,w){ // the first w words of a list of paragraphs, and the rest
  const h=[], r=cl(list); while(r.length){ const n=points(r[0]).length+1; if(n<=w){ h.push(r.shift()); w-=n; } else { if(w>=8 && n-w>=5) h.push(splitAt(r[0],w-1)); break; } } return [h,r]; }
 let CUR=null;
 function put(p,t,b,dry){ if(!dry && CUR && (t.length||b.length)){ p._ks=p._ks||[]; if(!p._ks.includes(CUR)) p._ks.push(CUR); } const T=p.querySelector('.top'), B=p.querySelector('.bot'); t.forEach(x=>{ if(!x.classList.contains('pk')){ T.appendChild(x); return; } let c=T.lastElementChild; if(!c||!c.classList.contains('pks')){ c=document.createElement('div'); c.className='pks'; T.appendChild(c); } c.appendChild(x); }); const B2=p.querySelector('.bot2'); b.forEach(x=>(x.querySelector('.hg')?B2:B).appendChild(x)); }
 function fits(p,t,b){ const T=cl(t), B=cl(b); put(p,T,B,true); const ok=!over(p); [...T,...B].forEach(x=>x.remove()); p.querySelectorAll('.pks:empty').forEach(x=>x.remove()); return ok; }
 function best(n,f){ let lo=1, hi=n, r=0; while(lo<=hi){ const m=(lo+hi)>>1; if(f(m)){r=m;lo=m+1}else hi=m-1; } return r; }
 let guard=0; const log=[];
 // פסקה שנחלקה בסוף עמוד: השורה האחרונה שלה חייבת להיות שורה מלאה (אחרת היישור מותח כמה מילים לרוחב הטור).
 // מעבירים את מילות השורה החסרה אל ההמשך שבעמוד הבא.
 function lines(a){ a.style.textAlignLast='start'; const r=document.createRange(); r.selectNodeContents(a);
  const rc=[...r.getClientRects()].filter(x=>x.width>1); a.style.textAlignLast=''; const cl=[];
  for(const x of rc){ const c=cl.find(c=>Math.min(c.b,x.bottom)-Math.max(c.t,x.top)>.5*Math.min(c.b-c.t,x.height) && x.left<c.r+14 && x.right>c.l-14); if(c){ c.l=Math.min(c.l,x.left); c.r=Math.max(c.r,x.right); c.t=Math.min(c.t,x.top); c.b=Math.max(c.b,x.bottom); } else cl.push({t:x.top,b:x.bottom,l:x.left,r:x.right}); }
  return cl; }
 function lastFill(a){ const W=Math.max(1,...[...a.parentNode.children].flatMap(x=>lines(x).map(c=>c.r-c.l))); const cl=lines(a); if(!cl.length) return 1; const last=cl[cl.length-1]; return (last.r-last.l)/W; }
 function tidy(a,rest){ if(!a||!a.classList.contains('cut')||!rest) return; let g=0;
  while(g++<20 && a.parentNode && lastFill(a)<.9){ const pts=points(a); const r=document.createRange();
   if(pts.length<6){ r.selectNodeContents(a); rest.insertBefore(r.extractContents(),rest.firstChild); a.remove(); break; }
   const [t,j]=pts[pts.length-1]; r.setStart(t,j); r.setEnd(a,a.childNodes.length); rest.insertBefore(r.extractContents(),rest.firstChild); }
  if(a.parentNode && lastFill(a)<.9) log.push('SHORT'); }
 while(q.length && guard++<200){
  const p=newPage(), top=p.querySelector('.top'), bot=p.querySelector('.bot');
  while(q.length){
   const o=q[0]; CUR=o.k;
   if(o.cont && o.rr.length && !o.rr[0].querySelector('.mk')){ const m=document.createElement('span'); m.className='mk ct'; m.textContent='המשך UNITNAME '+o.k; o.rr[0].insertBefore(document.createTextNode(' '),o.rr[0].firstChild); o.rr[0].insertBefore(m,o.rr[0].firstChild); }
   if(fits(p,o.els,o.rr)){ put(p,o.els,o.rr); q.shift(); continue; }
   const empty=!top.children.length && !bot.children.length;
   if(!o.rr.length){                                   // pesukim: they flow freely from page to page
    const w=best(cnt(o.els),m=>fits(p,cutAt(o.els,m)[0],[])); const [h,r]=cutAt(o.els,w); if(h.length){ put(p,h,[]); o.els=r; } break; }
   const W=cnt(o.rr), free=empty || o.cont;
   if(fits(p,o.els,[])){ const w=best(W,m=>fits(p,o.els,cutAt(o.rr,m)[0])), [h,r]=cutAt(o.rr,w);
    if(h.length && (free || w>=.4*W)){ put(p,o.els,h); log.push(o.k+':rav '+Math.round(100*w/W)); o.els=[]; o.rr=r; o.cont=1; break; } }
   if(o.els.length){ const g=o.els[0], G=points(g).length+1;
    const f=best(100,m=>fits(p,cutAt([g],Math.round(G*m/100))[0],cutAt(o.rr,Math.round(W*m/100))[0]));
    const [gh,gr]=cutAt([g],Math.round(G*f/100)), [h,r]=cutAt(o.rr,Math.round(W*f/100));
    if(gh.length && gr.length && h.length && (free || f>=30)){ put(p,gh,h); log.push(o.k+':both '+f); o.els=[...gr,...o.els.slice(1)]; o.rr=r; o.cont=1; break; } }
   if(empty) throw new Error('mishnah '+o.k+' does not fit');
   break;
  }
  if(q.length && q[0].cont){ if(q[0].rr.length) tidy(bot.lastElementChild,q[0].rr[0]); const tl=top.lastElementChild; if(tl && tl.classList.contains('guf') && q[0].els.length) tidy(tl,q[0].els[0]); }
  if(!bot.children.length) bot.style.display='none';
  if(q.length){ const s=best(22,m=>{ p.style.setProperty('--s',1+m/100); return !over(p); }); p.style.setProperty('--s',1+s/100);
   const H=p.clientHeight; let h=0; for(const c of p.children) if(!c.classList.contains('sp')) h+=c.getBoundingClientRect().height; log.push('p'+n+' stretch '+s+' gap '+Math.round(100*(H-h)/H)+'pc'); }
 }
 pages.forEach(p=>{ const k=p._ks; if(!k||!k.length) return; const t=' · '+(k.length>1?'PLURALNAME '+k[0]+'–'+k[k.length-1]:'UNITNAME '+k[0]); const e=p.querySelector('.hd .sub')||p.querySelector('.rh span:last-child'); if(e) e.textContent+=t; });
 document.body.dataset.log=log.join(' | ');
 // after the last Rav: the rashei teivos of the whole perek, then the chazara chart; each goes under the Rav if it fits, else on a new page
 pages[pages.length-1].querySelector('.sp').style.display='none';   // the last page of the perek is not stretched: the Rav comes right under the Mishnah
 for(const t of [...document.querySelectorAll('#tails .tail')]){
  let pg=pages[pages.length-1]; pg.appendChild(t); let t0=t;
  if(over(pg,45)){ pg.removeChild(t); pg=newPage(); pg.querySelector('.bot').style.display='none'; pg.querySelector('.sp').style.display='none'; pg.appendChild(t); }
  while(over(pg,0) && t0.querySelectorAll('p.rt').length>1){   // a long masechta: its rashei teivos go on to the next page, perek by perek
   const c=document.createElement('div'); c.className='tail xx';
   while(over(pg,0) && t0.querySelectorAll('p.rt').length>1){ const ps=t0.querySelectorAll('p.rt'); c.insertBefore(ps[ps.length-1],c.firstChild); }
   pg=newPage(); pg.querySelector('.bot').style.display='none'; pg.querySelector('.sp').style.display='none'; pg.appendChild(c); t0=c; }
 }
 const last=pages[pages.length-1]; last.classList.add('last');
 document.getElementById('src').remove(); document.title='ready';
})();
</script></body></html>''' % (fonts, '\n'.join(items) + '<div id="tails">' + ''.join(tails) + '</div>')
if TOS:
    html = re.sub(u'<div class="lg">.*?</div>', u'<div class="lg">למעלה התוספתא עם <b>ביאור משולב</b> מדברי הגמרא והמפרשים; למטה מקורות הפירוש, ותחתיהם, בחלק לעצמו, השינויים מנוסח וילנא. הנוסח: כתב יד וינה, מנוקד בידי הרב דן בארי.</div>', html).replace(u'<div class="sub">מסכת', u'<div class="sub">תוספתא · מסכת').replace(u'<span>MASECHTA ·', u'<span>תוספתא MASECHTA ·').replace('</style>', '.fn{font-size:7pt;vertical-align:super;line-height:0;color:#444;margin:0 .2mm}.mq{font-family:"David Libre",serif;font-size:8pt;font-weight:400;color:#444}.guf b .mq{font-weight:400}</style>', 1)
if TOS: html = html.replace(u'משנה בבהירות', u'תוספתא בבהירות').replace(u'<div class="sub">תוספתא · מסכת', u'<div class="sub">מסכת').replace(u'מדברי הגמרא והמפרשים', u'כפשוטה של התוספתא')
io.open(OUT + ('t-p%d-%s.html' % (P, sys.argv[4]) if len(sys.argv) > 4 else 'print-p%d.html' % P), 'w', encoding='utf8').write(html.replace('PLURALNAME', u'הלכות' if TOS else u'משניות').replace('UNITNAME', UNIT).replace('MASECHTA', TITLE).replace('url("fonts/', 'url("../fonts/').replace('PEREKNAME', PN).replace('ZOOMVAL', ZOOM))
print('ok')
