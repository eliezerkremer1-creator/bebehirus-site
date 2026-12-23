#!/usr/bin/env python3
"""dc_build.py OUT.pdf LAST_PEREK  — Divrei Chamudot appendix (perakim 1..LAST)"""
import json, sys, asyncio, html
from playwright.async_api import async_playwright
out, last = sys.argv[1], int(sys.argv[2])
PN = {1: 'פרק ראשון — הכל שוחטין', 2: 'פרק שני — השוחט', 3: 'פרק שלישי — אלו טרפות', 4: 'פרק רביעי — בהמה המקשה', 5: 'פרק חמישי — אותו ואת בנו', 6: 'פרק שישי — כסוי הדם', 7: 'פרק שביעי — גיד הנשה', 8: 'פרק שמיני — כל הבשר', 10: 'פרק עשירי — הזרוע והלחיים', 11: 'פרק אחד עשר — ראשית הגז', 12: 'פרק שנים עשר — שילוח הקן'}
notes = []; perek = 1
import os as _os
def _pk(*ns):
    for n in ns:
        if _os.path.exists('/home/claude/myt/'+n): return '/home/claude/myt/'+n
_files = ['/home/claude/myt/dcfix_%d.json' % n for n in range(300, 381)] + ['/home/claude/myt/dcfix5_%d.json' % n for n in range(380, 384)]
_files += [_pk('dcfix6b_%d.json' % n, 'dcfix6_%d.json' % n) for n in range(383, 389)]
_files += [_pk('dcfix7b_%d.json' % n, 'dcfix7_%d.json' % n) for n in range(388, 418)]
_files += [_pk('dcfix8_%d.json' % n) for n in range(416, 452)]
_files += [_pk('dcfixLb_%d.json' % n, 'dcfixL_%d.json' % n) for n in range(451, 458)]
_files = [f for f in _files if f]
for _fn in _files:
    d = json.load(open(_fn, encoding='utf-8'))
    for x in d['notes']:
        if x.get('heading'):
            notes.append({'h': x['t'].strip(), 'perek': perek}); continue
        if x.get('cont'):
            p = next(q for q in reversed(notes) if 'h' not in q)
            t = x.get('t', '').strip(); dh = x.get('dh', '').strip()
            if dh: p['dh'] = (p['dh'] + ' ' + dh).strip()
            elif not p['t'] and '.' in t[:140]:          # the lemma was cut by the page break
                k = t.index('.') + 1; p['dh'] = (p['dh'] + ' ' + t[:k]).strip(); t = t[k:].strip()
            p['t'] = (p['t'] + ' ' + t).strip(); continue
        perek = x.get('perek') or perek
        notes.append({'l': x['l'].strip(), 'dh': x.get('dh', '').strip(), 't': x.get('t', '').strip(), 'perek': perek})
for _x in notes:
    for _k in ('dh','t','h'):
        if _k in _x: _x[_k] = _x[_k].replace('⟨?⟩', '[…]')
json.dump([{'l': x['l'], 'dh': x['dh'], 'perek': x['perek'], 'pg': 0, 'amud': ''} for x in notes if 'h' not in x], open('/home/claude/build/dc_notes.json', 'w', encoding='utf-8'), ensure_ascii=False)
if _os.environ.get('DUMP_ONLY'): sys.exit(0)
LOC = json.load(open('/home/claude/build/dc_amud3.json', encoding='utf-8')); li = 0; lastkey = None
body = []; cur = 0; cnt = {}
_lastp = [x for x in notes if x['perek'] <= last]
if _lastp and 'h' in _lastp[-1] and len(sys.argv) > 3: notes.remove(_lastp[-1])
for x in notes:
    if x['perek'] > last: break
    if x['perek'] < int(_os.environ.get('FIRST', '1')):
        if 'h' not in x: li += 1
        continue
    if 'h' in x: body.append('<div class="had">%s</div>' % html.escape(x['h'])); continue
    if x['perek'] != cur:
        cur = x['perek']; body.append('<div class="pk">%s</div>' % PN[cur])
    cnt[cur] = cnt.get(cur, 0) + 1
    L = LOC[li]; li += 1
    assert L['l'] == x['l'] and L['perek'] == x['perek'], (L, x['l'])
    key = (cur, L['siman'])
    if key != lastkey:
        lastkey = key
        body.append('<div class="dfh" data-k="דף %s סימן %s">[דף %s – סימן %s]</div>' % (L['amud'], L['siman'], L['amud'], L['siman']))
    body.append('<p><b class="l">(%s)</b> <b class="dh">%s</b> %s</p>' % (html.escape(x['l']), html.escape(x['dh']), html.escape(x['t'])))
print('notes per perek', cnt, 'words', sum(len((x.get('dh','')+' '+x.get('t','')).split()) for x in notes if 'h' not in x and x['perek'] <= last))
T = open('/home/claude/build/flow.html.tmpl', encoding='utf-8').read()
fonts = '\n'.join(l for l in T.split('\n') if l.startswith('@font-face'))
H = '''<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>
%s
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:RashiX;font-size:7.4pt;line-height:1.22;text-align:justify;color:#000}
.pg{width:210mm;height:297mm;padding:12mm 12mm 12mm 12mm;page-break-after:always;overflow:hidden;position:relative}
.rh{font-family:FrankX;font-weight:700;font-size:10pt;height:6mm;border-bottom:.5pt solid #000;margin-bottom:2.5mm;display:flex;justify-content:space-between;align-items:flex-end}
.rh span{flex:1 1 0}.rh .r{text-align:right}.rh .lf{text-align:left}.rh span:nth-child(2){text-align:center;flex:0 0 auto}
.title{font-family:FrankX;font-weight:700;font-size:20pt;text-align:center;margin:0 0 1mm;line-height:1.2}
.sub{font-family:FrankX;font-size:9pt;text-align:center;margin:0 0 3mm;border-bottom:.5pt solid #000;padding-bottom:2mm;line-height:1.2}
.cols{display:flex;gap:5mm}
.col{flex:1 1 0;width:0;overflow:hidden}
p{margin:0 0 .9mm}
p.c{text-align-last:justify;margin:0}
b.l{font-family:FrankX;font-size:.95em}
b.dh{font-family:FrankX;font-weight:700;font-size:.92em}
.pk{font-family:FrankX;font-weight:700;font-size:11pt;text-align:center;margin:2mm 0 1.5mm}
.dfh{font-family:FrankX;font-weight:700;font-size:8pt;margin:1.6mm 0 .6mm}
.had{font-family:FrankX;font-weight:700;font-size:9pt;text-align:center;margin:2mm 0 3mm}
</style></head><body><div id="src" style="display:none">%s</div>
<script>
function build(){
  const src=[...document.getElementById('src').children]; let pgN=0, col=null, cols=[], H=0;
  const newPage=()=>{ const pg=document.createElement('div'); pg.className='pg';
    pg.innerHTML = (pgN===0 && !__NOTITLE__) ? '<div class="title">דברי חמודות</div><div class="sub">על פסקי הרא״ש — מסכת חולין</div><div class="rh"><span class="r"></span><span></span><span class="lf"></span></div><div class="cols"></div>' : '<div class="rh"><span class="r"></span><span>דברי חמודות — חולין</span><span class="lf"></span></div><div class="cols"></div>';
    document.body.appendChild(pg); pgN++; const c=pg.querySelector('.cols');
    H = pg.getBoundingClientRect().bottom - c.getBoundingClientRect().top - 12*96/25.4;
    cols=[]; for(let i=0;i<3;i++){ const d=document.createElement('div'); d.className='col'; d.style.height=H+'px'; c.appendChild(d); cols.push(d);} };
  const next=()=>{ if(!cols.length) newPage(); col=cols.shift(); };
  const fits=()=> col.scrollHeight <= col.clientHeight + 0.5;
  next();
  for(const el of src){
    let node=el.cloneNode(true); col.appendChild(node);
    if(fits()) continue;
    if(node.tagName!=='P'){ node.remove(); next(); col.appendChild(node); continue; }
    // split the paragraph by words
    const headHTML = (node.querySelector('b.l')?node.querySelector('b.l').outerHTML+' ':'') + (node.querySelector('b.dh')?node.querySelector('b.dh').outerHTML+' ':'');
    let last=node.lastChild; let words=(last && last.nodeType===3 ? last.textContent : '').trim().split(/\\s+/); let first=true;
    while(true){
      let lo=0, hi=words.length;
      const set=(k)=>{ node.innerHTML=(first?headHTML:'')+words.slice(0,k).join(' '); };
      set(hi); if(fits()){ break; }
      while(hi-lo>1){ const m=(lo+hi)>>1; set(m); if(fits()) lo=m; else hi=m; }
      if(lo<4){ const pv=node.previousElementSibling; node.remove(); if(first && pv && pv.className==='dfh'){ next(); col.appendChild(pv); node=document.createElement('p'); col.appendChild(node); continue; } } else { set(lo); node.className='c'; words=words.slice(lo); first=false; }
      next(); node=document.createElement('p'); col.appendChild(node);
    }
  }
  let curK='';
  for(const pg of document.querySelectorAll('.pg')){
    const ks=[...pg.querySelectorAll('.dfh')].map(e=>e.dataset.k);
    let first=curK, lastK=curK;
    if(ks.length){ const top=pg.querySelector('.col'); const fe=[...top.children].find(e=>e.tagName==='P'||e.className==='dfh');
      if(!curK || (fe && fe.className==='dfh')) first=ks[0]; lastK=ks[ks.length-1]; }
    curK=lastK;
    pg.querySelector('.rh .r').textContent=first;
    pg.querySelector('.rh .lf').textContent=(lastK!==first)?lastK:'';
  }
  const wc=(t)=>t.trim().split(/\\s+/).filter(x=>x).length;
  return pgN+' pages; words src '+wc(document.getElementById('src').textContent)+' out '+[...document.querySelectorAll('.col')].reduce((a,c)=>a+wc(c.textContent),0);
}
</script></body></html>''' % (fonts, '\n'.join(body))
open('/home/claude/build/dc.html', 'w', encoding='utf-8').write(H.replace('__NOTITLE__', 'true' if _os.environ.get('NOTITLE') else 'false'))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files', '--font-render-hinting=none'])
        pg = await b.new_page(); await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/build/dc.html'); await pg.evaluate('''async () => { for (const ff of [...document.fonts]) { try { await ff.load(); } catch (e) {} } await document.fonts.ready; }'''); await pg.wait_for_timeout(500); print('pages', await pg.evaluate('build()'))
        await pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
