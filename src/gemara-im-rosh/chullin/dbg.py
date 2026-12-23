import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(); await pg.goto('file:///home/claude/build/book.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate('paginate()')
        n=int(sys.argv[1])
        r=await pg.evaluate('''(n)=>{const p=document.querySelectorAll('.page')[n-1];return [...p.querySelectorAll('.col')].map(c=>[c.className,c.style.width,c.style.display,c.getBoundingClientRect().width,c.innerHTML.slice(0,300)])}''',n)
        for x in r: print(x)
        await b.close()
asyncio.run(main())
