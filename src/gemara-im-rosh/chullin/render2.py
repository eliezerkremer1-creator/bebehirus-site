#!/usr/bin/env python3
"""render2.py OUT.pdf FIRST_AMUD LAST_AMUD(exclusive or 'end')"""
import json, sys, asyncio
from playwright.async_api import async_playwright
out, a0, a1 = sys.argv[1], sys.argv[2], sys.argv[3]
pages = json.load(open('/home/claude/build/amudim.json', encoding='utf-8'))
i0 = next(i for i, p in enumerate(pages) if p['amud'] == a0)
i1 = len(pages) if a1 == 'end' else next(i for i, p in enumerate(pages) if p['amud'] == a1)
pages = pages[i0:i1]
PERK = ['הכל שוחטין פרק ראשון','השוחט פרק שני','אלו טרפות פרק שלישי','בהמה המקשה פרק רביעי',
        'אותו ואת בנו פרק חמישי','כסוי הדם פרק שישי','גיד הנשה פרק שביעי','כל הבשר פרק שמיני',
        'העור והרוטב פרק תשיעי','הזרוע והלחיים פרק עשירי','ראשית הגז פרק אחד עשר','שילוח הקן פרק שנים עשר']
opt = {'perek': PERK, 'W': 157.8, 'P': 273,
       'scales': [1.5, 1.4, 1.3, 1.22, 1.15, 1.08, 1.03, 1.0, 0.95, 0.9, 0.86], 'cfs': [0.36, 0.42, 0.48, 0.54, 0.6, 0.66], 'ratios': [0.5, 0.42, 0.58, 0.34, 0.66, 0.26, 0.74], 'topLines': 3,
}
tmpl = open('/home/claude/build/daf.html.tmpl', encoding='utf-8').read().replace('__W__', str(opt['W'])).replace('__P__', str(opt['P']))
html = tmpl.replace('__DATA__', json.dumps(pages, ensure_ascii=False)).replace('__OPT__', json.dumps(opt, ensure_ascii=False))
open('/home/claude/build/daf.html', 'w', encoding='utf-8').write(html)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page()
        await pg.goto('file:///home/claude/build/daf.html')
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(300)
        log = await pg.evaluate('paginate()')
        print('\n'.join(map(str, log)))
        await pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
