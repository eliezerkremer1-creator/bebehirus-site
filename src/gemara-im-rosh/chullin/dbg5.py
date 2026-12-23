import asyncio
from playwright.async_api import async_playwright
CNT='''(g)=>{const w=document.createTreeWalker(g,NodeFilter.SHOW_TEXT);let n;const rows={};
  while(n=w.nextNode()){const t=n.textContent;let i=0;for(const word of t.split(' ')){if(word.trim()){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+word.length);const q=r.getBoundingClientRect();const k=Math.round(q.bottom/4);rows[k]=(rows[k]||0)+1}i+=word.length+1}}
  const ks=Object.keys(rows).map(Number).sort((a,b)=>a-b);return ks.slice(-3).map(k=>rows[k])}'''
JS='''()=>{const out=[];for(const i of [0,1]){const page=document.querySelectorAll('.page')[i];const bodyEl=page.querySelector('.body');
 const P=window.__pg[i];const d=window.__dbg;d.setBody(bodyEl);d.setW(P.WR,P.WS);
 const L=d.layout(P.cfg,P.innerSide);
 const g=bodyEl.querySelector('.gem');const em=g.querySelector('.endm');const er=em.getBoundingClientRect();const bx=bodyEl.getBoundingClientRect();const sps=[...g.querySelectorAll('.sp')].map(x=>[x.style.float,Math.round(x.getBoundingClientRect().width),Math.round(x.getBoundingClientRect().height)]);out.push(['endm',Math.round(er.left-bx.left),Math.round(er.right-bx.left),Math.round(er.top-bx.top),Math.round(er.bottom-bx.top),Math.round(bx.width),sps,g.innerHTML.slice(-110), getComputedStyle(g).textAlignLast, getComputedStyle(g).direction, [...em.getClientRects()].map(r=>[Math.round(r.left-bx.left),Math.round(r.right-bx.left),Math.round(r.top-bx.top)])]);
 out.push([i,P.cfg.mR,P.cfg.mS,L.fG,L.fR,L.fS,Math.round(L.gBottom),Math.round(L.hR),Math.round(L.hS),Math.round(L.top)]);}
 return out}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--font-render-hinting=none','--enable-font-subpixel-positioning','--disable-lcd-text'])
        pg=await b.new_page(device_scale_factor=2); await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/build/flow.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate('paginate()')
        for x in await pg.evaluate(JS): print(x)
        await b.close()
asyncio.run(main())
