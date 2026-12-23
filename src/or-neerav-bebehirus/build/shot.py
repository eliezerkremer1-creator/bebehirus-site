import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':700,'height':1000})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m: m.type=='error' and errs.append(m.text[:200]))
        await pg.goto('file:///home/claude/work/out.html'); await pg.wait_for_timeout(4000)
        n=await pg.evaluate("document.querySelectorAll('section.sheet').length")
        print('sheets',n,'errs',errs[:5])
        for t in sys.argv[1:]:
            idx=await pg.evaluate("(t)=>{const e=document.getElementById(t);const s=e&&e.closest('section.sheet');if(!s)return -1;s.scrollIntoView();return [...document.querySelectorAll('section.sheet')].indexOf(s)}",t)
            await pg.wait_for_timeout(300)
            s=pg.locator('section.sheet').nth(idx); await s.screenshot(path=f'sh_{t}.png')
            s2=pg.locator('section.sheet').nth(idx+1); await s2.screenshot(path=f'sh_{t}_n.png'); print(t,idx)
        await b.close()
asyncio.run(main())
