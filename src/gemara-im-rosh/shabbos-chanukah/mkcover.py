import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page()
        await pg.goto('file:///home/claude/shb/cover.html')
        await pg.wait_for_function('document.body.dataset.ok === "1"')
        await pg.wait_for_timeout(300)
        await pg.pdf(path='/home/claude/shb/cover.pdf', prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
