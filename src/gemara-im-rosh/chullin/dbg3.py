import asyncio, subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(); await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/build/flow.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate('paginate()')
        r=await pg.evaluate('''()=>{const P=window.__pg[4];const d=window.__dbg;const bodyEl=document.querySelectorAll('.page')[4].querySelector('.body');
          const saved=bodyEl.innerHTML; d.setBody(bodyEl); d.setW(P.WR,P.WS);
          const out=[];
          const e=P.rEnd; for (const n of [e-30,e-20,e-10,e-5,e-3,e-2,e-1,e,e+1,e+3,e+10,e+25,e+40]) { const c=Object.assign({},P.cfg); c.rHtml=d.H(DATA.R,P.st.ri,n); out.push([n-e, Math.round(d.layout(c,P.innerSide).hR)]); }
          out.push(DATA.R.slice(e-4,e+3).map(t=>t.h));
          return out}''')
        print(r)
        await b.close()
asyncio.run(main())
