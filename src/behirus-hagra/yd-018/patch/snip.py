# render an HTML snippet (RTL) to a tight one-page PDF of given width (pt)
import subprocess, os
F = '/home/claude/fonts/'
CSS = f"""
@font-face{{font-family:David;src:url('file://{F}DavidLibre-Regular.ttf');font-weight:400}}
@font-face{{font-family:David;src:url('file://{F}DavidLibre-Bold.ttf');font-weight:700}}
@font-face{{font-family:Frank;src:url('file://{F}FrankRuhlLibre.ttf');font-weight:300 900;unicode-range:U+0590-05FF,U+FB1D-FB4F}}
html,body{{margin:0;padding:0;background:transparent}}
body{{font-family:David;direction:rtl;color:#1d1a16}}
"""
def render(inner, width_pt, out_pdf, extra_css=''):
    html = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head><body><div id="w" style="width:{width_pt}pt">{inner}</div></body></html>'
    h = out_pdf + '.html'; open(h, 'w', encoding='utf8').write(html)
    code = f'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto("file://{os.path.abspath(h)}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    hpt=pg.evaluate("document.getElementById('w').getBoundingClientRect().height")*0.75
    pg.pdf(path="{out_pdf}", width=str({width_pt}/72)+"in", height=str((hpt+1)/72)+"in", print_background=False, margin={{"top":"0","bottom":"0","left":"0","right":"0"}})
    print(hpt); b.close()'''
    r = subprocess.run(['python3', '-c', code], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return float(r.stdout.strip().split()[-1])
