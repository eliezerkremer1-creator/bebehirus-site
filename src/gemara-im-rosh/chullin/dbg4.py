import asyncio
from playwright.async_api import async_playwright
JS='''()=>{const res=[];for(const pi of [0,1]){const page=document.querySelectorAll('.page')[pi];
 for(const sel of ['.gem','.com']){for(const g of page.querySelectorAll(sel)){
  const w=document.createTreeWalker(g,NodeFilter.SHOW_TEXT);let n;const rows={};
  while(n=w.nextNode()){const t=n.textContent;let i=0;for(const word of t.split(' ')){if(word.trim()){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+word.length);const q=r.getBoundingClientRect();const k=Math.round(q.bottom/4);rows[k]=(rows[k]||0)+1}i+=word.length+1}}
  const ks=Object.keys(rows).map(Number).sort((a,b)=>a-b);res.push([pi,sel,ks.slice(-3).map(k=>rows[k])])}}}
 return res}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--font-render-hinting=none','--enable-font-subpixel-positioning','--disable-lcd-text'])
        pg=await b.new_page(device_scale_factor=4); await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/build/flow.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate('paginate()')
        print(await pg.evaluate(JS))
        await b.close()
asyncio.run(main())
