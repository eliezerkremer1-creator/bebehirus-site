# -*- coding: utf-8 -*-
# דף קריאה להלכות מילה: כל הסימנים כתמונות עמודים, וזוכר איפה הקורא עצר
import subprocess, base64, os, glob, json, tempfile
SIMANIM = [('רס', 'ר"ס'), ('רסא', 'רס"א'), ('רסב', 'רס"ב'), ('רסג', 'רס"ג')]
OUT = '/home/claude/mila/mila_reader.html'
data = []
for s, h in SIMANIM:
    pdf = f'/home/claude/bh/פלט/יורה דעה סימן {s}.pdf'
    d = tempfile.mkdtemp()
    subprocess.run(['pdftoppm', '-r', '130', '-jpeg', '-jpegopt', 'quality=72', pdf, f'{d}/p'], check=True)
    pages = ['data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode() for f in sorted(glob.glob(f'{d}/p-*.jpg'))]
    data.append({'id': s, 'name': h, 'pages': pages})
html = r'''<title>בהירות הגר"א – הלכות מילה</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* layout: a quiet reading desk – a sticky bar with the four simanim, the printed pages stacked below at reading width */
:root{
  --bg:#efe9df; --paper:#ffffff; --ink:#2b2119; --muted:#7a6a58; --accent:#7a2e1d; --line:#d6c7b2; --chip:#f7f1e7;
  --font-he:"Frank Ruhl Libre","David Libre","Times New Roman",serif;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#1d1916; --paper:#2a241f; --ink:#efe6da; --muted:#b3a48f; --accent:#e0957f; --line:#4a4037; --chip:#2f2823; color-scheme:dark}}
:root[data-theme="dark"]{--bg:#1d1916; --paper:#2a241f; --ink:#efe6da; --muted:#b3a48f; --accent:#e0957f; --line:#4a4037; --chip:#2f2823; color-scheme:dark}
html,body{background:var(--bg);color:var(--ink)}
body{font-family:var(--font-he);direction:rtl;margin:0}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.bar{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line);
  padding-block:10px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.row{max-width:900px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px}
h1{font-size:1.25rem;margin:0;color:var(--accent);font-weight:800;text-wrap:balance}
h1 small{display:block;font-size:.78rem;color:var(--muted);font-weight:500}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin-inline-start:auto}
.tabs button{font:inherit;font-size:1rem;padding:5px 12px;border-radius:6px;border:1px solid var(--line);background:var(--chip);color:var(--ink);cursor:pointer}
.tabs button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--paper)}
.tabs button:focus-visible,.nav button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.nav{display:flex;align-items:center;gap:8px;font-size:.95rem;color:var(--muted);font-variant-numeric:tabular-nums}
.nav button{font:inherit;border:1px solid var(--line);background:var(--chip);color:var(--ink);border-radius:6px;padding:3px 10px;cursor:pointer}
main{padding-block:16px 40px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.pages{max-width:900px;margin:0 auto;display:flex;flex-direction:column;gap:14px}
.pages img{display:block;width:100%;max-width:100%;height:auto;background:#fff;border:1px solid var(--line);border-radius:3px;box-shadow:0 1px 6px rgba(0,0,0,.08)}
.note{max-width:900px;margin:0 auto 10px;color:var(--muted);font-size:.9rem}
</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@500;800&display=swap">
<div class="bar"><div class="row">
  <h1>בהירות הגר"א<small>שולחן ערוך יורה דעה · הלכות מילה</small></h1>
  <div class="tabs" id="tabs"></div>
  <div class="nav"><button id="prev" aria-label="עמוד קודם">›</button><span id="pos">עמוד 1</span><button id="next" aria-label="עמוד הבא">‹</button></div>
</div></div>
<main><p class="note" id="note"></p><div class="pages" id="pages"></div></main>
<script>
const DATA = __DATA__;
const KEY='bhg-mila-pos';
let cur = 0, pageIdx = 0, imgs = [];
function load(){ try{ return JSON.parse(localStorage.getItem(KEY)) || {}; }catch(e){ return {}; } }
function save(st){ try{ localStorage.setItem(KEY, JSON.stringify(st)); }catch(e){} }
let st = load();
const tabs = document.getElementById('tabs'), pagesEl = document.getElementById('pages'), pos = document.getElementById('pos'), note = document.getElementById('note');
DATA.forEach((s,i)=>{ const b=document.createElement('button'); b.textContent='סימן '+s.name; b.id='tab-'+s.id; b.onclick=()=>show(i,(st.pages||{})[s.id]||0); tabs.appendChild(b); });
function show(i, p){
  cur=i; const s=DATA[i];
  [...tabs.children].forEach((b,k)=>b.setAttribute('aria-pressed', k===i?'true':'false'));
  pagesEl.innerHTML=''; imgs=s.pages.map((src,k)=>{ const im=document.createElement('img'); im.src=src; im.alt='סימן '+s.name+', עמוד '+(k+1); im.dataset.k=k; im.loading=k<3?'eager':'lazy'; pagesEl.appendChild(im); return im; });
  note.textContent='סימן '+s.name+' · '+s.pages.length+' עמודים';
  st.siman=s.id; save(st);
  requestAnimationFrame(()=>go(p||0,false));
}
function go(p, smooth){ p=Math.max(0,Math.min(imgs.length-1,p)); const im=imgs[p]; if(!im) return;
  const y=im.getBoundingClientRect().top+window.scrollY-document.querySelector('.bar').offsetHeight-8;
  window.scrollTo({top:Math.max(0,y),behavior:smooth?'smooth':'auto'}); setPage(p); }
function setPage(p){ pageIdx=p; pos.textContent='עמוד '+(p+1)+' מתוך '+imgs.length; st.pages=st.pages||{}; st.pages[DATA[cur].id]=p; save(st); }
let t; window.addEventListener('scroll',()=>{ clearTimeout(t); t=setTimeout(()=>{
  const off=document.querySelector('.bar').offsetHeight+20; let best=0;
  imgs.forEach((im,k)=>{ if(im.getBoundingClientRect().top-off<=window.innerHeight*0.35) best=k; });
  setPage(best); },120); },{passive:true});
document.getElementById('prev').onclick=()=>go(pageIdx-1,true);
document.getElementById('next').onclick=()=>go(pageIdx+1,true);
let start=DATA.findIndex(s=>s.id===st.siman); if(start<0) start=0;
window.addEventListener('load',()=>show(start,(st.pages||{})[DATA[start].id]||0));
</script>
'''
open(OUT, 'w', encoding='utf8').write(html.replace('__DATA__', json.dumps(data, ensure_ascii=False)))
print(OUT, round(os.path.getsize(OUT) / 1e6, 2), 'MB', [len(d['pages']) for d in data])
