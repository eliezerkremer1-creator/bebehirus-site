#!/usr/bin/env python3
"""flowrender.py OUT.pdf FIRST_AMUD END_AMUD|end"""
import json, sys, asyncio
from playwright.async_api import async_playwright
out, a0, a1 = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open('/home/claude/build/flow.json', encoding='utf-8'))
G, R, S = d['G'], d['R'], d['S']
i0 = next(i for i, t in enumerate(G) if t['amud'] == a0)
i1 = len(G) if a1 == 'end' else (next(i for i, t in enumerate(G) if t['perek'] == int(a1[6:])) if a1.startswith('perek:') else next(i for i, t in enumerate(G) if t['amud'] == a1))
G2 = G[i0:i1]
R2 = [dict(t, a=t['a'] - i0) for t in R if i0 <= t['a'] < i1]
S2 = [dict(t, a=t['a'] - i0) for t in S if i0 <= t['a'] < i1]
PERK = ['הכל שוחטין פרק ראשון','השוחט פרק שני','אלו טרפות פרק שלישי','בהמה המקשה פרק רביעי',
        'אותו ואת בנו פרק חמישי','כסוי הדם פרק שישי','גיד הנשה פרק שביעי','כל הבשר פרק שמיני',
        'העור והרוטב פרק תשיעי','הזרוע והלחיים פרק עשירי','ראשית הגז פרק אחד עשר','שילוח הקן פרק שנים עשר']
opt = {'perek': PERK, 'W': 157.8, 'P': 272, 'margW': 17, 'gemPt': 10.4, 'gemLH': 1.3, 'comPt': 7.4, 'comLH': 1.22,
       'topLines': 4, 'gemPerPage': 300, 'minRosh': 45, 'midMax': 160, 'comW': 0.27, 'maxRLag': 110, 'widths2': [[0.34,0.27],[0.34,0.3],[0.3,0.22],[0.34,0.24]], 'widths': [[0.27,0.27],[0.3,0.27],[0.3,0.3],[0.27,0.24],[0.3,0.24]]}
t = open('/home/claude/build/flow.html.tmpl', encoding='utf-8').read()
for k, v in {'__W__': opt['W'], '__P__': opt['P'], '__GPT__': opt['gemPt'], '__CPT__': opt['comPt'], '__GLH__': opt['gemLH'], '__CLH__': opt['comLH'], '__MW__': opt['margW']}.items():
    t = t.replace(k, str(v))
t = t.replace('__DATA__', json.dumps({'G': G2, 'R': R2, 'S': S2}, ensure_ascii=False)).replace('__OPT__', json.dumps(opt, ensure_ascii=False))
open('/home/claude/build/flow.html', 'w', encoding='utf-8').write(t)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files', '--font-render-hinting=none', '--enable-font-subpixel-positioning', '--disable-lcd-text'])
        pg = await b.new_page(device_scale_factor=2)
        await pg.emulate_media(media='print')
        await pg.goto('file:///home/claude/build/flow.html')
        await pg.evaluate('document.fonts.ready')
        await pg.evaluate('''async () => { for (const f of ['400 10px FrankX','700 10px FrankX','400 10px RashiX','700 10px RashiX','700 10px DavidX','400 10px DavidX']) { try { await document.fonts.load(f, 'אבגדהוזחטיכלמנסעפצקרשת'); } catch (e) {} } await document.fonts.ready; return [...document.fonts].map(f => f.family + f.weight + f.status).join(' '); }''')
        await pg.wait_for_timeout(300)
        log = await pg.evaluate('paginate()')
        print('\n'.join(map(str, log)), flush=True)
        import os, time
        kf = sys.argv[4] if len(sys.argv) > 4 else '/home/claude/build/kitzur.json'
        while not os.path.exists(kf): time.sleep(5)
        await pg.evaluate(open('/home/claude/build/final.js', encoding='utf-8').read(), json.load(open(kf, encoding='utf-8')))
        await pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        await b.close()
asyncio.run(main())
