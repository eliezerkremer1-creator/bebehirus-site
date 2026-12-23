# מודד את גובה כל סעיף ומחליט אילו סעיפים קצרים מצטרפים לעמוד אחד (רק כשכל הקבוצה נכנסת בעמוד)
import json, sys, os, subprocess
sys.path.insert(0,'/home/claude/yd18/flow')
from render18 import build_body, CSS, HEAD
M = json.load(open('model.json')); seifim = json.load(open('seifim.json'))
body = build_body(M, seifim, tuple(range(20)))
h = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS} .seifblk{{break-before:auto!important;margin-top:0!important}} body{{width:182mm}}</style></head><body>{HEAD}{body}</body></html>'
open('measure.html','w').write(h)
code = '''
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(); pg.goto("file://%s"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    r=pg.evaluate("[...document.querySelectorAll('.seifblk')].map(e=>e.getBoundingClientRect().height)")
    hd=pg.evaluate("document.querySelector('.head').getBoundingClientRect().height")
    print(json.dumps([hd]+r)); br.close()''' % os.path.abspath('measure.html')
out = subprocess.run(['python3','-c',code],capture_output=True,text=True).stdout
hs = json.loads(out); head, hs = hs[0], hs[1:]
PAGE = (297-30)/25.4*96; GAP = 8/25.4*96
joins=[]; grp_h = head + hs[0]
for s in range(1,20):
    if grp_h + GAP + hs[s] <= PAGE*0.97: joins.append(s); grp_h += GAP + hs[s]
    else: grp_h = hs[s]
print('joins', joins); json.dump(joins, open('joins.json','w'))
