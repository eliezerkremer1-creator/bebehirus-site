#!/usr/bin/env python3
"""flowrender.py OUT.pdf FIRST_AMUD END_AMUD|end"""
import json, sys, asyncio
from playwright.async_api import async_playwright
out, a0, a1 = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open('/home/claude/build/flow.json', encoding='utf-8'))
G, R, S = d['G'], d['R'], d['S']
i0 = next(i for i, t in enumerate(G) if t['amud'] == a0)
i1 = len(G) if a1 == 'end' else next(i for i, t in enumerate(G) if t['amud'] == a1)
G2 = G[i0:i1]
R2 = [dict(t, a=t['a'] - i0) for t in R if i0 <= t['a'] < i1]
S2 = [dict(t, a=t['a'] - i0) for t in S if i0 <= t['a'] < i1]
PERK = ['הכל שוחטין פרק ראשון','השוחט פרק שני','אלו טרפות פרק שלישי','בהמה המקשה פרק רביעי',
        'אותו ואת בנו פרק חמישי','כסוי הדם פרק שישי','גיד הנשה פרק שביעי','כל הבשר פרק שמיני',
        'העור והרוטב פרק תשיעי','הזרוע והלחיים פרק עשירי','ראשית הגז פרק אחד עשר','שילוח הקן פרק שנים עשר']
opt = {'perek': PERK, 'W': 157.8, 'P': 274, 'margW': 17, 'gemPt': 10.4, 'gemLH': 1.3, 'comPt': 7.4, 'comLH': 1.22,
       'topLines': 4, 'gemPerPage': 300, 'minRosh': 45, 'midMax': 160, 'comW': 0.27, 'widths': [[0.27,0.27],[0.22,0.27],[0.27,0.22],[0.32,0.27],[0.27,0.32],[0.22,0.22],[0.32,0.32],[0.2,0.34],[0.34,0.2]]}
t = open('/home/claude/build/flow.html.tmpl', encoding='utf-8').read()
for k, v in {'__W__': opt['W'], '__P__': opt['P'], '__GPT__': opt['gemPt'], '__CPT__': opt['comPt'], '__GLH__': opt['gemLH'], '__CLH__': opt['comLH'], '__MW__': opt['margW']}.items():
    t = t.replace(k, str(v))
t = t.replace('__DATA__', json.dumps({'G': G2, 'R': R2, 'S': S2}, ensure_ascii=False)).replace('__OPT__', json.dumps(opt, ensure_ascii=False))
open('/home/claude/build/flow_full.html', 'w', encoding='utf-8').write(t)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page()
        await pg.goto('file:///home/claude/build/flow_full.html')
        await pg.evaluate('document.fonts.ready')
        await pg.wait_for_timeout(300)
        log = await pg.evaluate('paginate()')
        print('\n'.join(map(str, log)))
        await pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
