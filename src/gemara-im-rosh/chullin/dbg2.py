import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(); await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/build/flow.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate('paginate()')
        r=await pg.evaluate('''()=>{const g=document.querySelectorAll('.page')[4].querySelector('.gem');
          const w=document.createTreeWalker(g,NodeFilter.SHOW_TEXT);const rows={};let n;const out=[];
          while(n=w.nextNode()){const t=n.textContent;let i=0;for(const word of t.split(' ')){if(word){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+word.length);const q=r.getBoundingClientRect();out.push([Math.round(q.bottom),Math.round(q.left),Math.round(q.right),word])}i+=word.length+1}}
          return out.slice(-30)}''')
        print(r)
        await b.close()
asyncio.run(main())
