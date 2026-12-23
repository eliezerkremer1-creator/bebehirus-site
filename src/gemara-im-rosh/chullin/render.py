#!/usr/bin/env python3
"""render.py OUT.pdf [until_amud]  -- builds html from streams.json and prints PDF via Chrome."""
import json, sys, asyncio
from playwright.async_api import async_playwright

out = sys.argv[1]
until = sys.argv[2] if len(sys.argv) > 2 else None
d = json.load(open('/home/claude/build/streams.json', encoding='utf-8'))
G, R, S = d['G'], d['R'], d['S']
if until:
    cut = next(i for i, t in enumerate(G) if t['amud'] == until)
    G = G[:cut]
    R = [t for t in R if t['a'] < cut]
    S = [t for t in S if t['a'] < cut]
PERK = ['הכל שוחטין פרק ראשון','השוחט פרק שני','אלו טרפות פרק שלישי','בהמה המקשה פרק רביעי',
        'אותו ואת בנו פרק חמישי','כסוי הדם פרק שישי','גיד הנשה פרק שביעי','כל הבשר פרק שמיני',
        'העור והרוטב פרק תשיעי','הזרוע והלחיים פרק עשירי','ראשית הגז פרק אחד עשר','שילוח הקן פרק שנים עשר']
opt = {'configs': [[34,40,26],[38,38,24],[42,34,24],[34,34,32],[30,40,30],[38,30,32],
                   [30,46,24],[46,30,24],[32,30,38],[40,42,18],[44,56,0],[50,50,0],[40,60,0]],
       'perek': PERK, 'title': True, 'tail': 30, 'startPage': 1}
tmpl = open('/home/claude/build/page.html.tmpl', encoding='utf-8').read()
html = tmpl.replace('__DATA__', json.dumps({'G': G, 'R': R, 'S': S}, ensure_ascii=False)).replace('__OPT__', json.dumps(opt, ensure_ascii=False))
open('/home/claude/build/book.html', 'w', encoding='utf-8').write(html)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page()
        await pg.goto('file:///home/claude/build/book.html')
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(500)
        log = await pg.evaluate('paginate()')
        print('\n'.join(map(str, log)))
        await pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
